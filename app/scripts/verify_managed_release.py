"""Explicit production installer/update acceptance; never part of routine checks.

Uses an isolated CYI_SANDBOX and local release provider. The newer version is
metadata-only, containing the same production binaries, and must not be published.
No key, antivirus change, native test binary or GitHub workflow is used.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile


def extract(archive, target):
    target.mkdir(parents=True, exist_ok=False)
    with zipfile.ZipFile(archive) as z:
        for entry in z.infolist():
            path = target / entry.filename
            if not path.resolve().is_relative_to(target.resolve()):
                raise ValueError('Archive escape')
            if entry.is_dir(): path.mkdir(parents=True, exist_ok=True); continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(z.read(entry))
            if os.name != 'nt': path.chmod((entry.external_attr >> 16) & 0o777 or 0o644)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--release', type=Path, required=True)
    p.add_argument('--work', type=Path, required=True)
    p.add_argument('--legacy-release', type=Path)
    p.add_argument('--gui', action='store_true', help='Linux only, real CyInstaller capture under Xvfb')
    a = p.parse_args()
    work = a.work.resolve(); work.mkdir(parents=True, exist_ok=False)
    windows = os.name == 'nt'
    platform = 'win-x64' if windows else 'linux-x64'
    suffix = '.exe' if windows else ''
    version = json.loads((a.release / 'update.json').read_text('utf-8'))['version']
    newer = '.'.join([*version.split('.')[:2], str(int(version.split('.')[2]) + 1)])
    releases = work / 'releases'; repo = releases / 'MrMybal/CyCode'
    first = repo / ('v' + version); shutil.copytree(a.release, first)
    # Setup embeds these resources, whereas release authoring resolves them
    # relative to the source manifest. They are not application user data.
    shutil.copytree(Path(__file__).resolve().parents[2] / '.cyinstaller/assets', first / 'assets')
    home = work / 'sandbox/home'
    env = {**os.environ, 'CYI_SANDBOX': str(work / 'sandbox'), 'CYI_RELEASES_DIR': str(releases),
           'LOCALAPPDATA': str(home / 'LocalAppData'), 'APPDATA': str(home / 'AppData'),
           'XDG_DATA_HOME': str(home / '.local/share'), 'XDG_CONFIG_HOME': str(home / '.config'),
           'PYTHONDONTWRITEBYTECODE': '1'}
    env.pop('DISPLAY', None); env.pop('WAYLAND_DISPLAY', None)
    checks = []

    def check(value, name):
        checks.append({'case': name, 'passed': bool(value)})
        (work / 'report.json').write_text(json.dumps({'platform': platform, 'version': version,
            'fixtureVersion': newer, 'checks': checks}, indent=2), encoding='utf-8')
        print(('PASS ' if value else 'FAIL ') + name, flush=True)
        if not value: raise AssertionError(name)

    def process(argv, codes=(0,), *, environment=None, timeout=300):
        result = subprocess.run(list(map(str, argv)), env=environment or env,
            capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)
        if result.returncode not in codes:
            raise RuntimeError(f'{argv[0]} exited {result.returncode}: ' + (result.stdout + result.stderr)[-3500:])
        return result

    def engine(root, *args, codes=(0,), environment=None):
        result = process([root / ('_cyinstall/cyinstall' + suffix), '--json', *args], codes, environment=environment)
        events = []
        for line in result.stdout.splitlines():
            try: row = json.loads(line)
            except ValueError: continue
            if isinstance(row, dict) and row.get('type') == 'result': events.append(row)
        if not events: raise ValueError('Missing engine result: ' + result.stdout[-2000:])
        return events[-1]

    first_portable = work / 'portable-original'
    extract(first / f'CyCodeCore-{version}-{platform}-portable.zip', first_portable)
    standalone_engine = work / 'author-engine'
    extract(first / f'cyinstall-{platform}.zip', standalone_engine)
    author = standalone_engine / ('cyinstall' + suffix)
    payload = work / 'newer-payload'
    extract(first / f'CyCodeCore-{version}-{platform}.zip', payload)
    record = json.loads((payload / 'core-distribution.json').read_text('utf-8'))
    record['version'] = newer
    (payload / 'core-distribution.json').write_text(json.dumps(record, indent=2), encoding='utf-8')
    changelog = work / 'CHANGELOG.md'
    changelog.write_text(f'# Private acceptance only\n\n## [{newer}] - 2026-11-28\n'
        '<!-- cyinstaller: severity=recommended -->\n\n- Same production binaries, metadata-only fixture.\n\n'
        f'## [{version}] - 2026-11-28\n\n- Actual release.\n', encoding='utf-8')
    second = repo / ('v' + newer)
    process([author, '--json', 'release', '--manifest', first / 'cyinstaller.json', '--changelog', changelog,
             '--app-dir', payload, '--version', newer, '--platform', platform, '--out', second, '--no-websetup'], timeout=600)
    check(not (second / 'update.json.sig').exists(), 'GitHub mode produces no publisher signature or key')
    root = work / 'installed'
    setup = first / f'CyCodeCore-{version}-{platform}-setup{suffix if windows else ".run"}'
    if not windows: setup.chmod(0o755)
    process([setup, '--silent', '--dir', root])
    check(engine(root, 'info')['app']['version'] == version, 'real offline installer and receipt')
    check(engine(root, 'verify')['code'] == 0, 'installed inventory')
    actual = process([root / ('cycode_cli' + suffix), '--version'])
    check(actual.stdout.startswith('CyCode ' + version), 'installed production binary reports delivery version')
    if not windows:
        check(process([root / 'CyCodeCore', '--version']).stdout.startswith('CyCode ' + version), 'Linux lifecycle health and confirm')
    check((root / 'app/Documentation/Documentation.html').is_file(), 'complete offline reader bundled')
    occupied = work / 'occupied'; occupied.mkdir(); (occupied / 'keep').write_text('keep')
    refusal = subprocess.run([str(setup), '--silent', '--dir', str(occupied)], env=env, capture_output=True, timeout=180)
    check(refusal.returncode != 0 and (occupied / 'keep').read_text() == 'keep' and not (occupied / '_cyinstall').exists(),
          'occupied legacy folder refused without changes')
    check(engine(root, 'check', codes=(100,))['latest_version'] == newer, 'newer compatible GitHub-mode release discovered')
    normal = second / f'CyCodeCore-{newer}-{platform}.zip'
    original = normal.read_bytes(); normal.write_bytes(original + b'tampered')
    try:
        process([root / ('_cyinstall/cyinstall' + suffix), '--json', 'update', '--download-only'], codes=(4,))
        check(engine(root, 'info')['app']['version'] == version, 'tampered payload rejected without activation')
    finally: normal.write_bytes(original)
    engine(root, 'update', '--download-only', codes=(102,))
    check(engine(root, 'check', codes=(102,))['status'] == 'update_ready', 'verified download ready')
    sentinels = [root / 'data/keep.txt', root / 'dependencies/keep.txt', home / '.local/share/CyCodeCore/manager/keep.txt']
    for path in sentinels: path.parent.mkdir(parents=True, exist_ok=True); path.write_text('private user data')
    engine(root, 'update', '--apply')
    check(engine(root, 'info')['app']['version'] == newer and all(x.read_text() == 'private user data' for x in sentinels),
          'installed update preserves user data and dependencies')
    for _ in range(3): engine(root, 'startup')
    check(engine(root, 'startup', codes=(103,))['status'] == 'rollback_suggested', 'failed initialization offers rollback')
    engine(root, 'rollback', '--yes')
    check(engine(root, 'info')['app']['version'] == version, 'rollback restores previous complete installation')
    engine(root, 'update', '--apply'); engine(root, 'startup'); engine(root, 'confirm')
    check(engine(root, 'startup')['status'] == 'ok', 'confirmed healthy startup')
    # Two independent official portable receipts, then move one before updating.
    other = work / 'portable-other'; shutil.copytree(first_portable, other)
    portable = work / 'portable-moved'; shutil.move(first_portable, portable)
    local = [portable / 'UserData/config/preferences.json', portable / 'data/keep', portable / 'dependencies/keep']
    for path in local: path.parent.mkdir(parents=True, exist_ok=True); path.write_text('{}' if path.suffix == '.json' else 'keep')
    check(engine(portable, 'info')['app']['portable'] and engine(portable, 'verify')['code'] == 0,
          'moved portable owns its receipt and executable inventory')
    interpreter = portable / 'tools/python/python.exe' if windows else Path(sys.executable)
    adapter = [interpreter, '-B', portable / 'app/cyinstaller.py', '--home', portable]
    check(json.loads(process([*adapter, 'check'], codes=(100,)).stdout)['release']['version'] == newer,
          'real application adapter discovers update from moved portable')
    portable_payload = second / f'CyCodeCore-{newer}-{platform}-portable-payload.zip'
    original = portable_payload.read_bytes(); portable_payload.write_bytes(original + b'tampered')
    try:
        process([portable / ('_cyinstall/cyinstall' + suffix), '--json', 'update', '--download-only'], codes=(4,))
        check(engine(portable, 'info')['app']['version'] == version, 'tampered portable payload refused')
    finally: portable_payload.write_bytes(original)
    engine(portable, 'update', '--download-only', codes=(102,)); engine(portable, 'update', '--apply')
    check(engine(portable, 'info')['app']['version'] == newer and all(p.is_file() for p in local), 'moved portable updates and preserves local data')
    check(engine(other, 'info')['app']['version'] == version and engine(root, 'info')['app']['version'] == newer,
          'portable update leaves other portable and installed copy independent')
    engine(portable, 'startup'); engine(portable, 'confirm'); engine(portable, 'rollback', '--yes')
    check(engine(portable, 'info')['app']['version'] == version and all(p.is_file() for p in local), 'portable rollback retains data')
    process([*adapter, 'startup']); process([*adapter, 'confirm'])
    check(engine(portable, 'startup')['status'] == 'ok', 'real portable adapter confirms startup')
    if windows:
        backend = [interpreter, '-B', portable / 'app/manager_backend.py', '--home', portable]
        snapshot = process([*backend, '--request', json.dumps({'action': 'snapshot'})])
        state = json.loads(snapshot.stdout.splitlines()[-1])['value']
        check(state['version'] == version and Path(state['root']) == portable,
              'real portable Manager worker loads its own snapshot')
        handoff = process([*backend, '--request', json.dumps({'action': 'updates.install', 'ownerPid': os.getpid()})])
        argv = json.loads(handoff.stdout.splitlines()[-1])['value']['argv']
        check('--portable-dir' in argv and str(portable) in argv and '--wait-pid' in argv,
              'Manager prepares its own portable updater with normal-close handoff')
    if a.gui and not windows:
        shots = work / 'shots'
        process(['xvfb-run', '-a', portable / '_cyinstall/cyinstall-ui', 'update', 'ui',
                 '--portable-dir', portable, '--lang', 'fr', '--capture-dir', shots], timeout=300)
        check(bool(list(shots.glob('*.png'))) and engine(portable, 'info')['app']['version'] == newer,
              'real French graphical portable update captured and applied under Xvfb')
    if a.legacy_release:
        old = a.legacy_release.resolve(); old_version = json.loads((old / 'update.json').read_text('utf-8'))['version']
        legacy = work / 'legacy-ed25519'
        old_setup = old / f'CyCodeCore-{old_version}-{platform}-setup{suffix if windows else ".run"}'
        if not windows: old_setup.chmod(0o755)
        old_env = {**env, 'CYI_SANDBOX': str(work / 'legacy-sandbox')}
        process([old_setup, '--silent', '--dir', legacy], environment=old_env)
        before = (legacy / '_cyinstall/app-install.json').read_bytes()
        # Use the new production engine against the old receipt; do not rewrite trust.
        rejected = process([author, '--json', 'check', '--app', 'mrmybal.cycodecore'], codes=(4,), environment=old_env)
        check((legacy / '_cyinstall/app-install.json').read_bytes() == before and bool(rejected.stdout),
              'Ed25519 installation refuses ordinary GitHub trust downgrade intact')
        engine(legacy, 'uninstall', '--yes', environment=old_env)
    online = work / 'online-installed'
    online_env = {**env, 'CYI_SANDBOX': str(work / 'online-sandbox')}
    web = first / f'CyCodeCore-{platform}-websetup{suffix if windows else ".run"}'
    if not windows: web.chmod(0o755)
    process([web, '--silent', '--dir', online], environment=online_env)
    check(engine(online, 'info', environment=online_env)['app']['version'] == newer,
          'real web Setup bootstraps verified latest local release')
    engine(online, 'uninstall', '--yes', environment=online_env)
    engine(root, 'uninstall', '--yes')
    check(not (root / ('cycode_cli' + suffix)).exists() and all(p.is_file() for p in sentinels), 'normal uninstall retains private data')
    print(json.dumps({'passed': True, 'checks': len(checks), 'work': str(work)}), flush=True)


if __name__ == '__main__': main()
