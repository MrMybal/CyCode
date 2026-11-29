"""Opt-in real Core setup acceptance in isolated default/custom/existing directories.

Uses production release binaries and a private metadata-only next-version fixture.
No compilation, key generation, visible desktop or GitHub workflow is performed.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from verify_managed_release import extract


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--release', type=Path, required=True)
    parser.add_argument('--previous-release', type=Path, required=True)
    parser.add_argument('--work', type=Path, required=True)
    args = parser.parse_args()
    work = args.work.resolve(); work.mkdir(parents=True, exist_ok=False)
    windows = os.name == 'nt'; suffix = '.exe' if windows else ''
    platform = 'win-x64' if windows else 'linux-x64'
    version = json.loads((args.release / 'update.json').read_text('utf-8'))['version']
    newer = '.'.join([*version.split('.')[:2], str(int(version.split('.')[2]) + 1)])
    releases = work / 'releases'; repo = releases / 'MrMybal/CyCode'
    first = repo / ('v' + version); shutil.copytree(args.release, first)
    assets = Path(__file__).resolve().parents[2] / '.cyinstaller/assets'
    shutil.copytree(assets, first / 'assets')
    author_root = work / 'author'; extract(first / f'cyinstall-{platform}.zip', author_root)
    author = author_root / ('cyinstall' + suffix)
    payload = work / 'fixture-payload'; extract(first / f'CyCodeCore-{version}-{platform}.zip', payload)
    record = json.loads((payload / 'core-distribution.json').read_text('utf-8'))
    record['version'] = newer
    (payload / 'core-distribution.json').write_text(json.dumps(record, indent=2), encoding='utf-8')
    changelog = work / 'fixture-changelog.md'
    changelog.write_text(f'# Private fixture only\n\n## [{newer}] - 2026-11-29\n\n- Same production binaries.\n', encoding='utf-8')
    checks = []

    def check(ok, name):
        checks.append({'case': name, 'passed': bool(ok)})
        (work / 'report.json').write_text(json.dumps({'platform': platform, 'version': version,
            'fixtureVersion': newer, 'checks': checks, 'applicationBinariesRebuilt': False}, indent=2), encoding='utf-8')
        print(('PASS ' if ok else 'FAIL ') + name, flush=True)
        if not ok: raise AssertionError(name)

    def environment(case):
        sandbox = work / case / 'sandbox'; home = sandbox / 'home'
        return {**os.environ, 'CYI_SANDBOX': str(sandbox), 'CYI_RELEASES_DIR': str(releases),
            'HOME': str(home), 'LOCALAPPDATA': str(sandbox / 'LocalAppData'),
            'APPDATA': str(sandbox / 'AppData'), 'XDG_DATA_HOME': str(home / '.local/share'),
            'XDG_CONFIG_HOME': str(home / '.config'), 'PYTHONDONTWRITEBYTECODE': '1'}

    def run(argv, env, codes=(0,), timeout=600):
        result = subprocess.run(list(map(str, argv)), env=env, capture_output=True,
            text=True, encoding='utf-8', errors='replace', timeout=timeout)
        if result.returncode not in codes:
            raise RuntimeError(f'{argv[0]} exited {result.returncode}: ' + (result.stdout + result.stderr)[-4000:])
        return result

    def engine(root, env, *argv, codes=(0,)):
        result = run([root / ('_cyinstall/cyinstall' + suffix), '--json', *argv], env, codes)
        rows = [json.loads(line) for line in result.stdout.splitlines() if line.startswith('{')]
        return next(row for row in reversed(rows) if row.get('type') == 'result')

    def health(root, env):
        engine(root, env, 'startup')
        assert run([root / ('cycode_cli' + suffix), '--version'], env).stdout.startswith('CyCode ' + version)
        if windows:
            result = run([root / 'tools/python/python.exe', '-B', '-X', 'utf8', root / 'app/manager_backend.py',
                          '--home', root, '--request', json.dumps({'action': 'snapshot'})], env)
            assert Path(json.loads(result.stdout.splitlines()[-1])['value']['root']) == root
        else:
            assert run([root / 'CyCodeCore', '--version'], env).stdout.startswith('CyCode ' + version)
        engine(root, env, 'confirm')

    run([author, '--json', 'release', '--manifest', first / 'cyinstaller.json', '--changelog', changelog,
         '--app-dir', payload, '--version', newer, '--platform', platform,
         '--out', repo / ('v' + newer), '--no-websetup'], environment('author'))
    setup = first / f'CyCodeCore-{version}-{platform}-setup{suffix if windows else ".run"}'
    if not windows: setup.chmod(0o755)
    for case in ('default', 'custom', 'existing'):
        env = environment(case); sandbox = Path(env['CYI_SANDBOX'])
        programs = sandbox / ('LocalAppData/Programs' if windows else 'home/.local/opt')
        root = programs / 'CyCodeCore' if case == 'default' else work / case / 'Custom été Σ' / 'CyCodeCore'
        selected_setup = setup
        if case == 'existing':
            # Intentionally reproduce a previously published bad default;
            # this is never a proposed destination for new installations.
            root = programs / ('CyCodeCore' + '-CyInstaller')
            selected_setup = args.previous_release / setup.name
        argv = [selected_setup, '--silent']
        if case != 'default': argv += ['--dir', root]
        run(argv, env)
        receipt = json.loads((root / '_cyinstall/app-install.json').read_text('utf-8'))
        check(Path(receipt['install_dir']) == root and receipt['app_id'] == 'mrmybal.cycodecore', case + ': real setup destination and identity')
        registered = root / '_cyinstall/cyinstaller.json'
        current = json.loads(registered.read_text('utf-8'))
        check(current['app']['name'] == 'CyCodeCore' and current['signing'] == {'mode': 'github'}, case + ': product display name and trust preserved')
        engine(root, env, 'verify'); health(root, env)
        check(True, case + ': installed inventory, native startup and real application adapter')
        keep = [root / 'data/keep.json', root / 'dependencies/keep', Path(env['XDG_DATA_HOME']) / 'CyCodeCore/manager/keep']
        for path in keep: path.parent.mkdir(parents=True, exist_ok=True); path.write_text('preserved user data', encoding='utf-8')
        engine(root, env, 'check', codes=(100,))
        engine(root, env, 'update', '--download-only', codes=(102,)); engine(root, env, 'update', '--apply')
        updated = json.loads((root / '_cyinstall/app-install.json').read_text('utf-8'))
        check(updated['version'] == newer and Path(updated['install_dir']) == root
              and all(path.read_text('utf-8') == 'preserved user data' for path in keep), case + ': update keeps actual directory, data and settings')
        if case == 'existing': check(not (programs / 'CyCodeCore').exists(), 'existing: no automatic relocation or new canonical installation')
        health(root, env); engine(root, env, 'uninstall', '--yes')
        check(not (root / ('cycode_cli' + suffix)).exists() and all(path.is_file() for path in keep), case + ': normal uninstall preserves user data')
    portable = work / 'portable-original'; extract(first / f'CyCodeCore-{version}-{platform}-portable.zip', portable)
    moved = work / 'portable moved'; shutil.move(portable, moved)
    env = environment('portable')
    engine(moved, env, 'verify'); health(moved, env)
    keep = moved / 'data/keep'; keep.parent.mkdir(exist_ok=True); keep.write_text('portable data')
    engine(moved, env, 'update', '--download-only', codes=(102,)); engine(moved, env, 'update', '--apply')
    check(engine(moved, env, 'info')['app']['version'] == newer and keep.read_text() == 'portable data', 'portable: moved copy updates through own engine and preserves data')
    health(moved, env)
    check(json.loads((moved / '_cyinstall/app-install.json').read_text())['install_dir'] == '.', 'portable: official relative receipt retained')
    print(json.dumps({'passed': True, 'checks': len(checks), 'platform': platform}), flush=True)


if __name__ == '__main__': main()
