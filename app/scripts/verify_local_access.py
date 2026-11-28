"""Explicit production Core/CLI/MCP profile acceptance on a new private fixture."""
import argparse
import asyncio
import json
import os
from pathlib import Path
import subprocess
import time
import urllib.error
import urllib.request


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--executable', type=Path, required=True)
    parser.add_argument('--fixture', type=Path, required=True)
    parser.add_argument('--http-timeout', type=float, default=5,
                        help='Bounded discovery timeout on a loaded validation host (seconds)')
    parser.add_argument('--hub-executable', type=Path, help='Optional existing production CyMCPHubMcp, run headlessly with isolated settings')
    args = parser.parse_args()
    if not 0 < args.http_timeout <= 60:
        parser.error('--http-timeout must be between 0 and 60 seconds')
    exe = args.executable.resolve(strict=True)
    root = args.fixture.absolute()
    root.mkdir(parents=True, exist_ok=False)
    workspace = root / 'project'
    workspace.mkdir()
    source = workspace / 'example.txt'
    source.write_bytes('original été\n'.encode())
    env = {k: v for k, v in os.environ.items() if k not in
           ('CYCODE_PERMISSIONS', 'CYCODE_MCP_ACCESS_PROFILE', 'CYMCP_TOKEN', 'CYTOOLS_TOKEN')}
    env.update(CYCODE_CORE_HOME=str(root / 'home'), CYCODE_INDEX_DIR=str(root / 'index'), CYCODE_INDEX_AT_START='0')
    checks = []
    processes, logs = [], []
    lock = json.loads((Path(__file__).resolve().parents[1] / 'cymcp-source.lock.json').read_text('utf-8'))
    hub_result = {'available': False}

    def start(name, profile=None, state=None):
        descriptor = root / (name + '.json')
        log = (root / (name + '.log')).open('wb')
        logs.append(log)
        argv = [str(exe), '--sdk', '--workspace', str(workspace), '--disable-plugins',
                '--data-dir', str(state or root / (name + '-state')), '--service-descriptor', str(descriptor)]
        if profile is not None:
            argv += ['--local-access-profile', profile]
        process = subprocess.Popen(argv + ['serve'], stdin=subprocess.PIPE, stdout=log, stderr=log, env=env)
        processes.append(process)
        deadline = time.monotonic() + 40
        while not descriptor.is_file():
            assert process.poll() is None and time.monotonic() < deadline, name + ' not ready'
            time.sleep(.05)
        settings = json.loads(descriptor.read_text('utf-8'))
        native_before = set((state or root / (name + '-state')).glob('native-*.json'))
        verify_discovery(settings)
        assert native_before == set((state or root / (name + '-state')).glob('native-*.json'))
        return process, settings

    def stop(process):
        process.terminate()
        process.wait(timeout=20)

    def request(d, method, params, role='read', credential=None, principal=None):
        headers = {'Content-Type': 'application/json'}
        if credential is not None:
            headers['Authorization'] = 'Bearer ' + credential
        body = {'protocolVersion': '1.0', 'id': 1, 'method': method, 'params': params}
        if principal:
            body['principal'] = principal
        req = urllib.request.Request(d[role + 'Url'], json.dumps(body).encode(), headers)
        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                return response.status, json.load(response)
        except urllib.error.HTTPError as error:
            return error.code, None

    def domain(d, op, parameters, **kw):
        return request(d, 'Invoke', {'operationId': op, 'parameters': parameters}, **kw)

    def cli(*argv, expected=0):
        result = subprocess.run([str(exe), *argv], env=env, capture_output=True, text=True, encoding='utf-8', timeout=40)
        assert result.returncode == expected, (argv, result.stderr[:1500])
        return json.loads(result.stdout if expected == 0 else result.stderr)

    def verify_discovery(d):
        url = d['readUrl'].removesuffix('/v1') + '/.well-known/cymcp'
        expected = {'protocol': 'mcp', 'path': '/mcp', 'name': 'CyCodeCore',
                    'version': lock['version'], 'requiresToken': d['requireToken']}
        for headers in ({}, {'Authorization': 'Bearer invalid'}):
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=args.http_timeout) as response:
                body = response.read(4096)
                assert response.status == 200 and response.headers['Cache-Control'] == 'no-store'
            assert len(body) < 1024 and json.loads(body) == expected
            assert all(not d[key] or d[key].encode() not in body for key in ('readToken', 'editToken'))
        for headers in ({'Origin': 'https://invalid.example'}, {'Host': 'invalid.example'}):
            try:
                urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=args.http_timeout)
                raise AssertionError('Advertisement accepted an invalid host/origin')
            except urllib.error.HTTPError as error:
                assert error.code == 403
        found = cli('--sdk', '--timeout', str(min(args.http_timeout, 30)), 'probe-local-mcp', d['mcpReadUrl'])
        assert found['name'] == 'CyCodeCore' and found['version'] == lock['version'], found
        assert found['status'] == ('authentication_required' if d['requireToken'] else 'active'), found
        if d['requireToken']:
            assert found['advertised'] is True
        label = 'public-advertisement-and-sdk-probe-' + d['localAccessProfile']
        if label not in checks:
            checks.append(label)

    async def controlled_mcp(d, credential=None, role='read', writable=False):
        from mcp import ClientSession
        from mcp.client.streamable_http import streamablehttp_client
        headers = {'Authorization': 'Bearer ' + credential} if credential else None
        async with streamablehttp_client(d['mcp' + role.title() + 'Url'], headers=headers) as (read, write, _):
            async with ClientSession(read, write) as session:
                initialized = await session.initialize()
                assert initialized.serverInfo.name == 'CyCodeCore' and initialized.serverInfo.version == lock['version']
                reply = await session.call_tool('cy_tools_call', {'name': 'documents_read', 'arguments': {'path': 'example.txt'}})
                assert not reply.isError
                document = json.loads(reply.content[0].text)
                reply = await session.call_tool('cy_tools_call', {'name': 'documents_replace', 'arguments':
                    {'path': 'example.txt', 'expectedRevision': document['revision'], 'text': 'profile MCP edit\n'}})
                assert bool(reply.isError) != writable, reply

    def verify_hub(free, protected):
        if not args.hub_executable:
            return {'available': False}
        hub = args.hub_executable.resolve(strict=True)
        isolated = root / 'hub-user'
        isolated.mkdir()
        hub_env = {**env, 'USERPROFILE': str(isolated), 'HOME': str(isolated),
            'APPDATA': str(isolated / 'roaming'), 'LOCALAPPDATA': str(isolated / 'local'),
            'CODEX_HOME': str(isolated / '.codex'), 'CYMCP_HUB_DATA': str(root / 'hub-state'),
            'CYMCP_HUB_WORKSPACE': str(isolated), 'CYMCP_HUB_CONFIG': ''}
        result = subprocess.run([str(hub), '--workspace', str(isolated), '--list'], env=hub_env,
            capture_output=True, text=True, encoding='utf-8', timeout=45,
            creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        # Full inventory is private fixture evidence, never copied to app documentation.
        (root / 'hub-inventory.json').write_text(result.stdout, encoding='utf-8')
        if result.returncode:
            return {'available': True, 'exitCode': result.returncode, 'detected': False}
        rows = json.loads(result.stdout)['servers']
        matched = {}
        for label, d in [('free', free), ('protected', protected)]:
            candidates = [row for row in rows if row.get('connection', {}).get('url') == d['mcpReadUrl']]
            matched[label] = [{key: row.get(key) for key in ('name', 'serverName', 'serverVersion', 'status')} for row in candidates]
        return {'available': True, 'exitCode': 0, 'matches': matched}

    async def real_mcp(d):
        from mcp import ClientSession
        from mcp.client.streamable_http import streamablehttp_client
        # Same URL-only transport used by chat clients; no headers or token.
        async with streamablehttp_client(d['mcpReadUrl']) as (read, write, _):
            async with ClientSession(read, write) as session:
                initialized = await session.initialize()
                assert initialized.serverInfo.name == 'CyCodeCore' and initialized.serverInfo.version == lock['version']
                assert len((await session.list_tools()).tools) == 5

                async def call(name, arguments, error=False):
                    reply = await session.call_tool('cy_tools_call', {'name': name, 'arguments': arguments})
                    assert bool(reply.isError) == error, reply
                    return json.loads(reply.content[0].text)

                live = await call('documents_read', {'path': 'example.txt'})
                edited = await call('documents_replace', {'path': 'example.txt', 'expectedRevision': live['revision'],
                                                          'text': 'MCP sans jeton été\n'})
                await call('documents_save', {'path': 'example.txt', 'expectedRevision': edited['revision']})
                assert source.read_bytes() == 'MCP sans jeton été\n'.encode()
                await call('documents_read', {'path': 42}, True)
                await call('documents_replace', {'path': 'example.txt', 'expectedRevision': live['revision'], 'text': 'stale'}, True)
                await call('documents_read', {'path': '../outside.txt'}, True)

    try:
        free, d = start('default')
        assert d['localAccessProfile'] == 'free' and not d['requireToken'] and not d['controlOperations']
        assert d['readToken'] == d['editToken'] == '' and d['url'].startswith('http://127.0.0.1:')
        manifest = request(d, 'DescribeTool', {})[1]['result']
        assert manifest['sdk']['revision'] == lock['revision']
        assert manifest['sdk']['version'] == lock['version']
        assert len(manifest['operations']) == 257
        asyncio.run(real_mcp(d))
        checks.append('free-url-only-official-mcp-read-replace-save-with-real-engine')
        checks.append('free-keeps-schema-revision-and-workspace-validation')
        base = ['--sdk', '--connect', d['mcpReadUrl'], '--data-dir', str(root / 'cli-proxy')]
        read = cli(*base, 'invoke', 'documents_read', '--params', '{"path":"example.txt"}')
        replaced = cli(*base, 'invoke', 'documents_replace', '--params', json.dumps(
            {'path': 'example.txt', 'expectedRevision': read['revision'], 'text': 'CLI URL only\n'}))
        assert replaced['text'] == 'CLI URL only\n'
        checks.append('cli-connect-mcp-address-only-read-and-modification')
        # Legacy native command shape is still independent of SDK presentation.
        assert 'text' in cli('--disable-plugins', str(workspace), 'documents.read', '{"path":"example.txt"}')
        checks.append('legacy-native-cli')
        protected, p = start('protected', 'protected')
        assert p['requireToken'] and p['controlOperations'] and p['readToken']
        assert request(p, 'DescribeTool', {})[0] == 401
        assert request(p, 'DescribeTool', {}, credential='invalid')[0] == 401
        live = domain(p, 'documents_read', {'path': 'example.txt'}, credential=p['readToken'])[1]['result']
        update = {'path': 'example.txt', 'expectedRevision': live['revision'], 'text': 'controlled\n'}
        denied = domain(p, 'documents_replace', update, credential=p['readToken'], principal='local-owner')[1]
        assert denied['error']['code'] == 'AccessDenied'
        assert domain(p, 'documents_replace', update, role='edit', credential=p['editToken'])[1]['result']['text'] == update['text']
        denied_cli = cli('--sdk', '--connect', p['url'], '--data-dir', str(root / 'protected-proxy'),
                         'invoke', 'documents_read', '--params', '{"path":"example.txt"}', expected=1)
        assert denied_cli['error']['code'] == 'AuthenticationRequired'
        asyncio.run(controlled_mcp(p, p['readToken']))
        asyncio.run(controlled_mcp(p, p['editToken'], role='edit', writable=True))
        hub_result = verify_hub(d, p)
        checks.append('protected-token-required-and-controlled-roles-preserved')
        stop(protected)
        resumed, saved = start('protected-resumed', state=root / 'protected-state')
        assert saved['localAccessProfile'] == 'protected' and saved['requireToken']
        stop(resumed)
        checks.append('explicit-saved-profile-preserved-on-restart')
        controlled, c = start('controlled', 'local-controlled')
        assert not c['requireToken'] and c['controlOperations']
        live = domain(c, 'documents_read', {'path': 'example.txt'})[1]['result']
        assert domain(c, 'documents_replace', {'path': 'example.txt', 'text': 'denied',
                       'expectedRevision': live['revision']})[1]['error']['code'] == 'AccessDenied'
        asyncio.run(controlled_mcp(c))
        stop(controlled)
        checks.append('local-controlled-url-only-reads-and-refuses-ungranted-writes')
        token_only, t = start('token-only', 'token-only')
        assert t['requireToken'] and not t['controlOperations']
        assert request(t, 'DescribeTool', {})[0] == 401
        live = domain(t, 'documents_read', {'path': 'example.txt'}, credential=t['readToken'])[1]['result']
        assert 'result' in domain(t, 'documents_replace', {'path': 'example.txt', 'text': 'token write\n',
                                 'expectedRevision': live['revision']}, credential=t['readToken'])[1]
        asyncio.run(controlled_mcp(t, t['readToken'], writable=True))
        stop(token_only)
        checks.append('token-only-requires-token-and-permits-mutations-with-read-token')
        # A persisted file without a selected profile migrates to Free.
        unset_state = root / 'unset-state'
        unset_state.mkdir()
        (unset_state / 'local-access.json').write_text('{"format":"cycode-local-access/1"}', encoding='utf-8')
        unset, u = start('unset', state=unset_state)
        assert u['localAccessProfile'] == 'free' and not u['requireToken']
        stop(unset)
        checks.append('unset-settings-migrate-to-free')
        invalid = cli('--sdk', 'probe-local-mcp', d['mcpReadUrl'], '--timeout', 'nan', expected=1)
        assert invalid['error']['code'] == 'InvalidArguments'
        assert cli('--sdk', 'probe-local-mcp', 'https://invalid.example/mcp')['status'] == 'unverified'
        checks.append('single-endpoint-probe-validation-no-external-scan')
        result = {'sdkRevision': manifest['sdk']['revision'], 'platform': os.name, 'checks': checks,
                  'actionsUsed': False, 'fixtureExecutablesBuilt': False, 'nativeChatInCore': False,
                  'hub': hub_result}
        (root / 'report.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
        print(json.dumps(result, indent=2))
    finally:
        for process in processes:
            if process.poll() is None:
                stop(process)
        for log in logs:
            log.close()


if __name__ == '__main__':
    main()
