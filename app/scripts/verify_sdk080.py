"""Opt-in SDK acceptance against production Core processes; no generated native executable."""
import argparse
import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextlib import asynccontextmanager
from datetime import timedelta
import itertools
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import urllib.error
import urllib.request

APP = Path(__file__).resolve().parents[1]
GATEWAY = {'cy_tools_search', 'cy_tools_describe', 'cy_tools_call', 'cy_resources_read', 'cy_resources_grep'}
SENTINELS = ('PRIVATE_SCRIPT_SENTINEL_080', 'PRIVATE_RESULT_SENTINEL_080', 'PRIVATE_DOCUMENT_SENTINEL_080')


def prepare(folder):
    folder.mkdir(parents=True, exist_ok=False)
    project = folder / 'project'; project.mkdir()
    (project / 'main.cpp').write_text('// été Σ\nint answer = 7;\n', encoding='utf-8')
    for i in range(43):
        (project / f'ERROR-{i:02d}-été.cpp').write_text(f'int value_{i} = {i};\n', encoding='utf-8')
    (project / 'long.txt').write_text('é' * 1100 + ' ERROR ' + 'Σ' * 1100, encoding='utf-8')
    docs = folder / 'docs'; docs.mkdir()
    (docs / 'ai.md').write_text('# AI\nUse the native guarded document APIs.\n' + SENTINELS[2], encoding='utf-8')
    (docs / 'lazy.md').write_text('Initial lazy reference\n', encoding='utf-8')
    (docs / 'Documentation.html').write_text('<!doctype html><title>Local test manual</title>', encoding='utf-8')
    entries = [
        {'id': 'ai-guide', 'title': 'Core AI guide', 'uri': 'cycode://documentation/ai', 'kind': 'ai',
         'format': 'markdown', 'mimeType': 'text/markdown', 'file': 'ai.md', 'language': 'en'},
        {'id': 'lazy-guide', 'title': 'Lazy guide', 'uri': 'cycode://documentation/lazy', 'kind': 'ai',
         'format': 'markdown', 'mimeType': 'text/markdown', 'file': 'lazy.md'},
        {'id': 'manual', 'title': 'Full CyDoc manual', 'uri': (docs / 'Documentation.html').as_uri() + '#/en/overview',
         'kind': 'app', 'format': 'cydoc', 'language': 'en'},
        {'id': 'pdf-link', 'title': 'Optional PDF', 'uri': 'https://example.invalid/core-reference.pdf',
         'kind': 'app', 'format': 'pdf'}]
    (docs / 'index.json').write_text(json.dumps({'format': 'cycode-documentation-index/1', 'entries': entries}), encoding='utf-8')
    return project


def environment(folder):
    result = dict(os.environ)
    for key in ('CYCODE_MCP_CODE_MODE', 'CYCODE_MCP_DOCUMENTATION', 'CYCODE_MCP_PROFILE', 'CYCODE_TRACE_FILE',
                'CYCODE_PERMISSIONS', 'CYCODE_MCP_ACCESS_PROFILE', 'CYMCP_TOKEN', 'CYTOOLS_TOKEN'):
        result.pop(key, None)
    result.update(CYCODE_CORE_HOME=str(folder / 'home'), CYCODE_INDEX_DIR=str(folder / 'index'),
                  CYCODE_INDEX_AT_START='0', GIT_OPTIONAL_LOCKS='0', GIT_CEILING_DIRECTORIES=str(folder))
    return result


def value(reply, fail=False):
    assert bool(reply.isError) == fail, reply
    return json.loads(reply.content[0].text)


@asynccontextmanager
async def connection(exe, folder, project, *, code=False, docs=True, extra=()):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    args = ['--sdk', '--workspace', str(project), '--data-dir', str(folder / 'state'),
            '--disable-plugins', '--mcp-inline-bytes', '4096']
    if docs is True: args += ['--mcp-documentation', str(folder / 'docs/index.json')]
    elif docs is False: args += ['--no-mcp-documentation']
    if code is True: args += ['--mcp-code-mode', '--mcp-code-mode-workers', '4', '--mcp-code-mode-cpu-ms', '1000']
    elif code is False: args += ['--no-mcp-code-mode']
    with (folder / 'stdio.log').open('w', encoding='utf-8') as log:
        async with stdio_client(StdioServerParameters(command=str(exe), args=[*args, *extra, 'mcp'], env=environment(folder)), errlog=log) as streams:
            async with ClientSession(*streams, read_timeout_seconds=timedelta(seconds=30)) as session:
                await session.initialize()
                yield session


async def tool(session, name, arguments, fail=False):
    return value(await session.call_tool(name, arguments), fail)


async def domain(session, name, arguments=None, fail=False):
    return await tool(session, 'cy_tools_call', {'name': name, 'arguments': arguments or {}}, fail)


async def retained(session, uri):
    result = await tool(session, 'cy_resources_read', {'uri': uri})
    text = result['contents'][0]['text']
    try: manifest = json.loads(text)
    except json.JSONDecodeError: manifest = None
    if isinstance(manifest, dict) and manifest.get('type') == 'cymcp.resource.v1':
        chunks = []; uri = manifest['firstUri']
        while uri:
            page = await tool(session, 'cy_resources_read', {'uri': uri})
            chunks.append(page['contents'][0]['text'])
            uri = page.get('_meta', {}).get('com.cymcp/chunk', {}).get('nextUri')
        text = ''.join(chunks)
    return text


async def paged(session, options, field):
    rows = []; page = None
    for _ in range(1000):
        page = await tool(session, 'cy_tools_search', options)
        rows.extend(page[field])
        if not page.get('nextCursor'): return rows, page
        options = dict(options, cursor=page['nextCursor'])
    raise AssertionError('Unbounded discovery continuation')


async def stdio_suite(exe, root, name, *, code=False, trace=False):
    folder = root / name; project = prepare(folder); checks = []
    baseline = (project / 'main.cpp').read_bytes()
    extra = ['--mcp-trace', str(folder / 'session.cytrace')] if trace else []
    async with connection(exe, folder, project, code=code, extra=extra) as session:
        bootstrap = await session.list_tools()
        assert {t.name for t in bootstrap.tools} == GATEWAY | ({'cy_tools_execute'} if code else set())
        definitions = json.dumps([t.model_dump() for t in bootstrap.tools])
        assert len(definitions.encode()) < 24000 and str(folder) not in definitions
        assert SENTINELS[2] not in definitions and 'example.invalid' not in definitions
        checks.append('five-or-six-tools-no-catalogue-or-document-bootstrap')

        categories, totals = await paged(session, {'view': 'categories'}, 'categories')
        assert sum(c['functions'] for c in categories) == totals['total_functions']
        assert len(categories) == totals['total_categories']
        assert {'documents', 'analysis', 'workspace', 'runtime', 'jobs'} <= {c['name'] for c in categories}
        all_tools, _ = await paged(session, {}, 'tools')
        names = {t['name'] for t in all_tools}
        catalogue = json.loads((APP / 'MCPMethods.json').read_text('utf-8'))
        expected = {o['id'].replace('_', '.', 1) for o in catalogue['operations']}
        assert expected <= names and len(names) == totals['total_functions']
        for category in categories:
            assert sum(t['category'] == category['name'] for t in all_tools) == category['functions']
        selected, _ = await paged(session, {'category': 'documents', 'query': 'read'}, 'tools')
        assert selected and all(t['category'] == 'documents' for t in selected)
        old_query = await tool(session, 'cy_tools_search', {'query': 'index_symbols'})
        assert any(t['name'] == 'index.symbols' for t in old_query['tools'])
        checks.append('all-native-functions-categories-counts-search-and-pagination')

        schema = await tool(session, 'cy_tools_describe', {'name': 'documents.read'})
        assert schema['name'] == 'documents.read' and 'path' in schema['inputSchema']['properties']
        compatible = await tool(session, 'cy_tools_describe', {'name': 'documents_read'})
        assert compatible == schema
        status = await domain(session, 'service.status')
        assert Path(status['engine']['workspace']).resolve() == project.resolve()
        assert (await domain(session, 'service_status'))['protocol'] == status['protocol']
        await domain(session, 'documents.read', {'path': 3}, fail=True)
        checks.append('one-schema-direct-call-underscore-compatibility-and-validation')

        # Engine readiness is not file-index completeness. Prepare the real small
        # fixture before taking the one retained result used by the grep test.
        deadline = time.monotonic() + 30
        inventory = await domain(session, 'workspace.files', {'refresh': True})
        while True:
            if inventory.get('complete') and len(inventory['files']) >= 45: break
            assert time.monotonic() < deadline, inventory
            await asyncio.sleep(.05)
            inventory = await domain(session, 'workspace.files')
        grep = {'text': 'error-', 'ignore_case': True, 'limit': 3, 'context_lines': 1}
        page = await tool(session, 'cy_tools_call', {'name': 'workspace.files', 'arguments': {}, 'grep': grep})
        uri = page['resource']['uri']; matches = []
        for _ in range(100):
            matches.extend(page['matches'])
            if page['complete']: break
            page = await tool(session, 'cy_resources_grep', {**grep, 'uri': uri, 'cursor': page['nextCursor']})
        else: raise AssertionError('Unbounded grep')
        assert len(matches) == 43 and len({m['line'] for m in matches}) == 43, {'matches': len(matches), 'last': matches[-1:]}
        assert any(m.get('before') or m.get('after') for m in matches)
        await tool(session, 'cy_resources_grep', {**grep, 'uri': uri, 'cursor': 'invalid'}, fail=True)
        long_page = await tool(session, 'cy_tools_call', {'name': 'documents.read', 'arguments': {'path': 'long.txt'},
                               'grep': {'text': 'ERROR', 'limit': 1, 'context_lines': 1}})
        hit = long_page['matches'][0]
        assert hit['truncated'] and len(hit['text'].encode('utf-8')) <= 512 and hit['readUri']
        checks.append('native-grep-context-continuations-cursors-and-utf8-excerpts')

        doc = await domain(session, 'documents.read', {'path': 'main.cpp'})
        changed = '// ' + SENTINELS[1] + '\nint answer = 19;\n'
        grep = {'text': '"', 'limit': 1, 'context_lines': 0}
        edited = await tool(session, 'cy_tools_call', {'name': 'documents.replace', 'arguments': {
            'path': 'main.cpp', 'expectedRevision': doc['revision'], 'text': changed}, 'grep': grep})
        before_paging = await domain(session, 'documents.read', {'path': 'main.cpp'})
        uri = edited['resource']['uri']; page = edited
        for _ in range(100):
            if page['complete']: break
            page = await tool(session, 'cy_resources_grep', {**grep, 'uri': uri, 'cursor': page['nextCursor']})
        else: raise AssertionError('Unbounded mutation-result grep')
        full = json.loads(await retained(session, uri))
        after_paging = await domain(session, 'documents.read', {'path': 'main.cpp'})
        assert full['revision'] == before_paging['revision'] == after_paging['revision']
        assert after_paging['text'] == changed
        await tool(session, 'cy_tools_call', {'name': 'documents.replace', 'arguments': {
            'path': 'main.cpp', 'expectedRevision': after_paging['revision'], 'text': 'must not run'},
            'grep': {'text': ''}}, fail=True)
        assert (await domain(session, 'documents.read', {'path': 'main.cpp'}))['revision'] == after_paging['revision']
        assert (project / 'main.cpp').read_bytes() == baseline
        checks.append('mutation-exactly-once-invalid-filter-before-call-and-no-implicit-save')

        links, count = await paged(session, {'view': 'documentation'}, 'documentation')
        assert count['total_documents'] == 4
        links = {x['id']: x for x in links}
        assert links['ai-guide']['readable'] and not links['manual']['readable'] and not links['pdf-link']['readable']
        ai, _ = await paged(session, {'view': 'documentation', 'kind': 'ai'}, 'documentation')
        assert len(ai) == 2
        assert (await retained(session, links['ai-guide']['uri'])).endswith(SENTINELS[2])
        (folder / 'docs/lazy.md').write_text('Changed after metadata discovery; no eager document load.\n', encoding='utf-8')
        failure = await tool(session, 'cy_resources_read', {'uri': links['lazy-guide']['uri']}, fail=True)
        assert 'DocumentationChanged' in json.dumps(failure)
        checks.append('documentation-links-formats-explicit-resources-and-lazy-snapshots')

        replies = await asyncio.gather(*(domain(session, 'service.status') for _ in range(24)))
        assert len(replies) == 24 and all(r['protocol'] == 'cycode-core/1' for r in replies)
        checks.append('24-concurrent-mcp-requests')

        if code:
            current = await domain(session, 'documents.read', {'path': 'main.cpp'})
            code_text = r'''// PRIVATE_SCRIPT_SENTINEL_080
const schema = tools.describe('documents.read');
const doc = await tools.call('documents.read', {path: input.path});
await tools.call('documents.replace', {path: input.path, expectedRevision: doc.revision, text: doc.text + '// chain\n'});
const updated = await tools.call('documents.read', {path: input.path});
return {revision: updated.revision, length: updated.text.length, marker: 'PRIVATE_RESULT_SENTINEL_080'};
'''
            result = await tool(session, 'cy_tools_execute', {'code': code_text, 'input': {'path': 'main.cpp'}})
            assert result['calls'] == 3 and result['result']['revision'] > current['revision']
            assert 'text' not in result['result'] and result['result']['marker'] == SENTINELS[1]
            filtered = await tool(session, 'cy_tools_execute', {'code': "const rows = await tools.call('workspace.files', {}, {grep:{text:'ERROR',limit:2,context_lines:1}}); return rows.matches;"})
            assert filtered['calls'] == 1 and len(filtered['result']) == 2
            parallel = await tool(session, 'cy_tools_execute', {'code': "return await Promise.all(Array.from({length:8},async()=> (await tools.call('service.status',{})).protocol));"})
            assert parallel['calls'] == 8 and parallel['result'] == ['cycode-core/1'] * 8
            globals_ = await tool(session, 'cy_tools_execute', {'code': 'return [typeof process, typeof require, typeof fetch, typeof std, typeof os];'})
            assert globals_['result'] == ['undefined'] * 5
            current = await domain(session, 'documents.read', {'path': 'main.cpp'})
            await tool(session, 'cy_tools_execute', {'code': r"const d=await tools.call('documents.read',{path:input.path}); await tools.call('documents.replace',{path:input.path,expectedRevision:d.revision,text:d.text+'// once\n'}); throw new Error('PRIVATE_SCRIPT_SENTINEL_080');", 'input': {'path': 'main.cpp'}}, fail=True)
            once = await domain(session, 'documents.read', {'path': 'main.cpp'})
            assert once['revision'] == current['revision'] + 1 and once['text'].endswith('// once\n')
            start = time.monotonic()
            await tool(session, 'cy_tools_execute', {'code': 'while (true) {}'}, fail=True)
            assert time.monotonic() - start < 8
            assert (await tool(session, 'cy_tools_execute', {'code': 'return 42;'}))['result'] == 42
            checks.append('embedded-chain-native-grep-parallel-tools-no-node-no-replay-cpu-budget-fresh-vm')
        assert (project / 'main.cpp').read_bytes() == baseline
    if trace:
        capture = (folder / 'session.cytrace').read_bytes()
        assert len(capture) > 256 and all(s.encode() not in capture for s in SENTINELS)
        assert b'example.invalid' not in capture and str(folder).encode() not in capture
        checks.append('shared-application-capture-excludes-scripts-results-links-and-documents')
    return {'suite': name, 'codeMode': code, 'checks': checks}


def http_json(url, payload=None, token='', *, headers=None, response_headers=None):
    selected = {'Content-Type': 'application/json', 'Accept': 'application/json', **(headers or {})}
    if token: selected['Authorization'] = 'Bearer ' + token
    request = urllib.request.Request(url, data=json.dumps(payload).encode() if payload is not None else None, headers=selected)
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            if response_headers is not None: response_headers.update(dict(response.headers.items()))
            raw = response.read(); return response.status, json.loads(raw) if raw else None
    except urllib.error.HTTPError as error:
        return error.code, error.read().decode('utf-8', errors='replace')


def http_value(response, fail=False):
    status, message = response
    assert status == 200 and 'error' not in message, (status, message)
    reply = message['result']; assert bool(reply.get('isError', False)) == fail, reply
    return json.loads(reply['content'][0]['text'])


def http_suite(exe, root, profile, *, code=False):
    folder = root / ('http-' + profile); project = prepare(folder); env = environment(folder)
    native_descriptor = folder / 'native.json'; descriptor = folder / 'sdk.json'; ids = itertools.count(1)
    checks = []; processes = []; logs = []; channels = {}
    def launch(args, name):
        log = (folder / (name + '.log')).open('wb'); logs.append(log)
        process = subprocess.Popen([str(exe), *args], stdin=subprocess.PIPE, stdout=log, stderr=log, env=env)
        processes.append(process); return process
    def ready(file, process):
        deadline = time.monotonic() + 30
        while not file.exists():
            assert process.poll() is None and time.monotonic() < deadline, 'Core service did not become ready'
            time.sleep(.04)
        return json.loads(file.read_text('utf-8'))
    def rpc(url, token, name, arguments=None, fail=False):
        body = {'jsonrpc': '2.0', 'id': next(ids), 'method': 'tools/call', 'params': {'name': name, 'arguments': arguments or {}}}
        return http_value(http_json(url, body, token, headers=channels[url]), fail)
    try:
        native = launch(['--disable-plugins', str(project), '--serve', str(native_descriptor)], 'native')
        ready(native_descriptor, native)
        args = ['--sdk', '--data-dir', str(folder / 'state'), '--native-descriptor', str(native_descriptor),
                '--local-access-profile', profile, '--service-descriptor', str(descriptor), '--mcp-inline-bytes', '4096']
        if code: args += ['--mcp-code-mode', '--mcp-code-mode-workers', '4']
        server = launch([*args, 'serve'], 'sdk'); config = ready(descriptor, server)
        read = config['mcpReadUrl']; edit = config['mcpEditUrl']; token = config['readToken']; edit_token = config['editToken']
        protected = profile in {'token-only', 'protected'}
        controlled = profile in {'local-controlled', 'protected'}
        announcement = read.rsplit('/mcp', 1)[0] + '/.well-known/cymcp'
        status, identity = http_json(announcement)
        assert status == 200 and identity['name'] == 'CyCodeCore' and identity['version'] == '0.8.0'
        assert identity['requiresToken'] == protected and 'operations' not in identity and 'tools' not in identity
        initialize = {'jsonrpc': '2.0', 'id': next(ids), 'method': 'initialize', 'params': {
            'protocolVersion': '2025-11-25', 'capabilities': {},
            'clientInfo': {'name': 'CyCodeCore-sdk080-validation', 'version': '1'}}}
        assert http_json(read, initialize)[0] == (401 if protected else 200)
        for endpoint, credential in [(read, token), (edit, edit_token)]:
            received = {}
            assert http_json(endpoint, initialize, credential, response_headers=received)[0] == 200
            session = {key.lower(): val for key, val in received.items()}['mcp-session-id']
            channels[endpoint] = {'Mcp-Session-Id': session, 'MCP-Protocol-Version': '2025-11-25'}
        v1 = {'protocolVersion': '1.0', 'id': next(ids), 'method': 'GetRuntimeStatus', 'params': {}}
        assert http_json(config['readUrl'], v1)[0] == (401 if protected else 200)
        assert http_json(config['readUrl'], v1, token)[0] == 200
        probe = subprocess.run([str(exe), '--sdk', 'probe-local-mcp', read, '--timeout', '3'], capture_output=True, encoding='utf-8', env=env, timeout=15, check=True)
        assert json.loads(probe.stdout)['status'] == ('authentication_required' if protected else 'active')
        checks.append('public-discovery-probe-and-separate-mcp-v1-access-profile')

        def call(name, arguments=None, *, write=False, fail=False):
            return rpc(edit if write else read, edit_token if write else token, 'cy_tools_call', {'name': name, 'arguments': arguments or {}}, fail)
        document = call('documents.read', {'path': 'main.cpp'})
        replacement = {'path': 'main.cpp', 'expectedRevision': document['revision'], 'text': '// unsaved HTTP\n'}
        if controlled:
            call('documents.replace', replacement, fail=True)
            if code:
                denied = rpc(read, token, 'cy_tools_execute', {'code': "try { await tools.call('documents.replace',input); return 'unexpected'; } catch (e) { return e.code; }", 'input': replacement})
                assert denied['result'] == 'AccessDenied'
            changed = call('documents.replace', replacement, write=True)
        else: changed = call('documents.replace', replacement)
        assert changed['dirty'] and (project / 'main.cpp').read_text('utf-8').startswith('// été')
        checks.append('real-guarded-write-and-controlled-policy-including-code-mode')

        page = rpc(edit, edit_token, 'cy_tools_call', {'name': 'workspace.files', 'arguments': {}, 'grep': {'text': 'ERROR', 'limit': 2}})
        rpc(read, token, 'cy_resources_read', {'uri': page['resource']['uri']}, fail=True)
        checks.append('retained-results-remain-private-between-http-role-identities')
        with ThreadPoolExecutor(max_workers=8) as pool:
            replies = list(pool.map(lambda _: call('service.status'), range(40)))
        assert all(r['protocol'] == 'cycode-core/1' for r in replies)
        checks.append('40-parallel-http-calls-no-idle-timeout-or-lost-response')
        if profile == 'free':
            # The SDK's modern transport is stateless and uses matching header/body metadata.
            modern = '2026-07-28'
            modern_body = {'jsonrpc': '2.0', 'id': 99, 'method': 'tools/call', 'params': {
                'name': 'cy_tools_call', 'arguments': {'name': 'service.status', 'arguments': {}},
                '_meta': {'io.modelcontextprotocol/protocolVersion': modern,
                          'io.modelcontextprotocol/clientCapabilities': {}}}}
            modern_headers = {'MCP-Protocol-Version': modern, 'Mcp-Method': 'tools/call', 'Mcp-Name': 'cy_tools_call'}
            with ThreadPoolExecutor(max_workers=8) as pool:
                replies = list(pool.map(lambda _: http_value(http_json(read, modern_body, token, headers=modern_headers)), range(8)))
            assert all(r['protocol'] == 'cycode-core/1' for r in replies)
            checks.append('modern-stateless-mcp-headers-and-parallel-channel-id-isolation')
        if code and profile == 'free':
            request_id = 'cancel-code-mode'
            body = {'jsonrpc': '2.0', 'id': request_id, 'method': 'tools/call',
                    'params': {'name': 'cy_tools_execute', 'arguments': {'code': 'while (true) {}'}}}
            with ThreadPoolExecutor(max_workers=1) as pool:
                future = pool.submit(http_json, read, body, token, headers=channels[read])
                time.sleep(.2); start = time.monotonic()
                http_json(read, {'jsonrpc': '2.0', 'method': 'notifications/cancelled', 'params': {'requestId': request_id}}, token,
                          headers=channels[read])
                response = future.result(timeout=3)
                assert time.monotonic() - start < 3
                assert 'Cancel' in json.dumps(response) or 'cancel' in json.dumps(response)
            assert rpc(read, token, 'cy_tools_execute', {'code': 'return 42;'})['result'] == 42
            checks.append('mcp-cancellation-interrupts-vm-and-next-execution-still-works')
        return {'suite': 'http-' + profile, 'codeMode': code, 'checks': checks}
    finally:
        # Removing only our issued native descriptor asks the SDK server to drain normally.
        if native_descriptor.exists(): native_descriptor.unlink()
        if len(processes) > 1:
            try: processes[1].wait(timeout=20)
            except subprocess.TimeoutExpired: processes[1].terminate(); processes[1].wait(timeout=10)
        if processes:
            if processes[0].poll() is None: processes[0].stdin.close()
            try: processes[0].wait(timeout=20)
            except subprocess.TimeoutExpired: processes[0].terminate(); processes[0].wait(timeout=10)
        for log in logs: log.close()


def cli_checks(exe, folder, *, compiled):
    project = prepare(folder); env = environment(folder)
    base = [str(exe), '--sdk', '--data-dir', str(folder / 'state'), '--workspace', str(project), '--disable-plugins']
    def run(args): return subprocess.run(args, env=env, capture_output=True, encoding='utf-8', timeout=30)
    described = run([*base, 'describe']); assert described.returncode == 0, described.stderr
    sdk = json.loads(described.stdout)['sdk']; assert sdk['version'] == '0.8.0' and sdk['codeModeCompiled'] == compiled
    assert sdk['codeModeEnabled'] == compiled
    for name in ['service_status', 'service.status']:
        result = run([*base, 'invoke', name, '{}']); assert result.returncode == 0, result.stderr
        assert json.loads(result.stdout)['protocol'] == 'cycode-core/1'
    result = run([str(exe), '--disable-plugins', str(project), 'workspace.files', '{}'])
    assert result.returncode == 0 and 'files' in json.loads(result.stdout)
    if not compiled:
        result = run([*base, '--mcp-code-mode', 'describe'])
        assert result.returncode != 0 and 'Unsupported' in result.stderr
    return {'suite': 'cli-' + ('compiled-on' if compiled else 'compiled-off'), 'checks': ['version-original-and-dotted-ids-legacy-cli', 'compile-time-capability-explicit']}


async def defaults_suite(exe, root):
    folder = root / 'published-defaults'; project = prepare(folder)
    async with connection(exe, folder, project, code=None, docs=None) as session:
        assert {t.name for t in (await session.list_tools()).tools} == GATEWAY | {'cy_tools_execute'}
        links, count = await paged(session, {'view': 'documentation'}, 'documentation')
        assert count['total_documents'] == 3
        links = {item['id']: item for item in links}
        assert links['ai-guide']['readable'] and not links['manual-en']['readable'] and not links['manual-fr']['readable']
        assert (await retained(session, links['ai-guide']['uri'])).startswith('#')
        result = await tool(session, 'cy_tools_execute', {'code': "const docs=tools.search({view:'documentation',kind:'ai'}); const s=await tools.call('service.status',{}); return {guides:docs.total_documents,protocol:s.protocol};"})
        assert result['result'] == {'guides': 1, 'protocol': 'cycode-core/1'}
    async with connection(exe, folder, project, code=False, docs=False) as session:
        bootstrap = await session.list_tools()
        assert {t.name for t in bootstrap.tools} == GATEWAY
        search = next(t for t in bootstrap.tools if t.name == 'cy_tools_search')
        assert 'documentation' not in search.inputSchema['properties']['view']['enum']
        await tool(session, 'cy_tools_search', {'view': 'documentation'}, fail=True)
    return {'suite': 'published-defaults', 'checks': ['six-tools-and-installed-documentation-without-activation-flags', 'default-ai-resource-and-js-discovery-chain', 'independent-explicit-opt-outs']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--executable', type=Path, required=True)
    parser.add_argument('--without-code-mode', type=Path)
    parser.add_argument('--fixture', type=Path, required=True)
    parser.add_argument('--trace', action='store_true', help='The primary executable must have CYMCP_ENABLE_INSIGHT=ON')
    parser.add_argument('--stdio-only', action='store_true')
    args = parser.parse_args(); exe = args.executable.resolve(strict=True); root = args.fixture.absolute()
    root.mkdir(parents=True, exist_ok=False); started = time.monotonic(); reports = []
    reports.append(cli_checks(exe, root / 'cli-on', compiled=True))
    if args.without_code_mode: reports.append(cli_checks(args.without_code_mode.resolve(strict=True), root / 'cli-off', compiled=False))
    async def stdio():
        cases = [defaults_suite(exe, root), stdio_suite(exe, root, 'code-mode-enabled', code=True, trace=args.trace),
                 stdio_suite(exe, root, 'code-mode-runtime-disabled')]
        if args.without_code_mode: cases.append(stdio_suite(args.without_code_mode.resolve(), root, 'code-mode-compiled-off'))
        return await asyncio.gather(*cases)
    reports.extend(asyncio.run(stdio()))
    if not args.stdio_only:
        with ThreadPoolExecutor(max_workers=4) as pool:
            reports.extend(pool.map(lambda p: http_suite(exe, root, p, code=True), ['free', 'local-controlled', 'token-only', 'protected']))
    result = {'platform': sys.platform, 'sdkRevision': json.loads((APP / 'cymcp-source.lock.json').read_text('utf-8'))['revision'],
              'seconds': round(time.monotonic() - started, 2), 'nativeTestExecutablesCompiled': False,
              'githubActions': False, 'suites': reports}
    (root / 'report.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__': main()
