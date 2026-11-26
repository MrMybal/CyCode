"""Explicit Windows CyInstaller acceptance with real production payloads.

Never runs implicitly. CYI_SANDBOX isolates engine state/registry/shortcuts and
CYI_RELEASES_DIR serves signed releases locally; no GitHub/network is needed.
Version 0.1.8 here is an acceptance-only metadata fixture, not a product release.
No native test executable is generated. Keep the installed fixture for GUI QA.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

SOURCE = Path(__file__).resolve().parents[2]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--engine', type=Path, required=True)
    p.add_argument('--payload', type=Path, required=True)
    p.add_argument('--signing-key', type=Path, required=True)
    p.add_argument('--work', type=Path, required=True, help='New empty, private acceptance directory')
    args = p.parse_args()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=False)
    sandbox = work / 'sandbox'
    releases = work / 'releases'
    env = {**os.environ, 'CYI_SANDBOX': str(sandbox), 'CYI_RELEASES_DIR': str(releases),
           'LOCALAPPDATA': str(sandbox / 'LocalAppData'), 'APPDATA': str(sandbox / 'AppData'),
           'PYTHONDONTWRITEBYTECODE': '1'}
    repo = releases / 'MrMybal/CyCode'
    root = sandbox / 'LocalAppData/Programs/CyCodeCore-CyInstaller'
    engine = args.engine.resolve()
    checks = []

    def check(ok, name):
        checks.append({'case': name, 'passed': bool(ok)})
        (work / 'report.json').write_text(json.dumps({'checks': checks}, indent=2) + '\n', encoding='utf-8')
        if not ok: raise AssertionError(name)
        print('PASS: ' + name, flush=True)

    def run(argv, codes=(0,), binary=None):
        result = subprocess.run([str(binary or engine), '--json', *map(str, argv)],
            env=env, capture_output=True, timeout=240, encoding='utf-8', errors='replace')
        events = []
        for line in result.stdout.splitlines():
            try: row = json.loads(line)
            except ValueError: continue
            if isinstance(row, dict) and row.get('type') == 'result': events.append(row)
        if not events or result.returncode not in codes:
            raise RuntimeError(f'CyInstaller exited {result.returncode}: ' + (result.stdout + result.stderr)[-3000:])
        return events[-1]

    manifest = work / '.cyinstaller/cyinstaller.json'
    shutil.copytree(SOURCE / '.cyinstaller', manifest.parent)
    changelog = work / 'CHANGELOG.md'
    changelog.write_text('# Acceptance fixture only\n\n## [0.1.8] - 2026-11-27\n'
        '<!-- cyinstaller: severity=recommended -->\n\n- Acceptance-only version, same production code.\n\n'
        + (SOURCE / '.cyinstaller/CHANGELOG.md').read_text('utf-8').split('\n', 1)[1], encoding='utf-8')
    previous = None
    for version in ('0.1.7', '0.1.8'):
        payload = work / ('payload-' + version)
        shutil.copytree(args.payload, payload)
        record = json.loads((payload / 'core-distribution.json').read_text('utf-8'))
        record['version'] = version
        record['localSourceChanges'] = True
        (payload / 'core-distribution.json').write_text(json.dumps(record, indent=2) + '\n', encoding='utf-8')
        output = repo / ('v' + version)
        command = ['release', '--manifest', manifest, '--changelog', changelog, '--app-dir', payload,
                   '--version', version, '--out', output, '--key', args.signing_key]
        if previous: command += ['--previous', previous]
        run(command)
        previous = output / 'update.json'
        check(all((output / name).is_file() for name in ('update.json', 'update.json.sig', 'cyinstaller.json',
              'SHA256SUMS.txt', 'cyinstall-win-x64.zip', f'CyCodeCore-{version}-win-x64-setup.exe')),
              'complete signed release ' + version)

    legacy = work / 'occupied-legacy'
    legacy.mkdir()
    sentinel = legacy / 'keep.txt'
    sentinel.write_text('existing installation and data', encoding='utf-8')
    result = subprocess.run([str(engine), '--json', 'install', '--manifest', str(manifest), '--payload',
        str(repo / 'v0.1.7/CyCodeCore-0.1.7-win-x64.zip'), '--version', '0.1.7', '--dir', str(legacy), '--no-launch'],
        env=env, capture_output=True, timeout=180)
    check(result.returncode != 0 and sentinel.read_text() == 'existing installation and data'
          and not (legacy / '_cyinstall').exists(), 'occupied legacy directory refused intact')

    setup = repo / 'v0.1.7/CyCodeCore-0.1.7-win-x64-setup.exe'
    result = subprocess.run([str(setup), '--silent', '--dir', str(root)], env=env, capture_output=True, timeout=240)
    check(result.returncode == 0 and (root / '_cyinstall/app-install.json').is_file(), 'real offline Setup installs Core')
    installed = root / '_cyinstall/cyinstall.exe'
    check(run(['info'], binary=installed)['app']['version'] == '0.1.7', 'installed engine auto-resolves its own receipt')
    check(run(['verify'], binary=installed)['code'] == 0, 'complete installed file inventory verifies')
    actual = subprocess.run([str(root / 'cycode_cli.exe'), '--version'], env=env, capture_output=True, timeout=30)
    check(actual.returncode == 0, 'installed native Core starts')
    # No cached metadata yet: a failed check must not be reported as up to date.
    offline = work / 'offline-releases'
    releases.rename(offline)
    try:
        failure = subprocess.run([str(installed), '--json', 'check'], env=env, capture_output=True, timeout=30)
        check(failure.returncode != 0, 'offline without metadata is an error')
    finally: offline.rename(releases)
    check(run(['check'], codes=(100,), binary=installed)['latest_version'] == '0.1.8', 'signed newer version discovered')
    signed = repo / 'v0.1.8/update.json'
    original = signed.read_bytes()
    signed.write_bytes(original.replace(b'recommended', b'optional'))
    try:
        failure = subprocess.run([str(installed), '--json', 'check'], env=env, capture_output=True, timeout=30)
        check(failure.returncode == 4, 'tampered signed release rejected')
    finally: signed.write_bytes(original)
    releases.rename(offline)
    try:
        result = run(['check'], codes=(100,), binary=installed)
        check(result['offline'] and result['cached'], 'offline cache remains explicitly marked')
    finally: offline.rename(releases)
    check(run(['update', '--download-only'], codes=(102,), binary=installed)['code'] == 102,
          'engine downloads and verifies payload')
    check(run(['check'], codes=(102,), binary=installed)['status'] == 'update_ready', 'downloaded update ready')
    config = sandbox / 'LocalAppData/CyCodeCore/manager/acceptance/settings.json'
    config.parent.mkdir(parents=True, exist_ok=True)
    config.write_text('{"language":"fr","keep":true}', encoding='utf-8')
    run(['update', '--apply'], binary=installed)
    check(run(['info'], binary=installed)['app']['version'] == '0.1.8', 'real signed update applied')
    check(config.read_text() == '{"language":"fr","keep":true}', 'configuration preserved across update')
    for _ in range(3): run(['startup'], binary=installed)
    check(run(['startup'], codes=(103,), binary=installed)['status'] == 'rollback_suggested',
          'unconfirmed repeated startups offer rollback')
    run(['rollback', '--yes'], binary=installed)
    check(run(['info'], binary=installed)['app']['version'] == '0.1.7', 'real previous Core restored')
    run(['update', '--apply'], binary=installed)
    run(['startup'], binary=installed)
    check(run(['confirm'], binary=installed)['status'] == 'confirmed', 'healthy startup confirmation recorded')
    check(run(['startup'], binary=installed)['status'] == 'ok', 'confirmed startup stops rollback prompts')
    # Return to A for visible update/Later/relaunch QA through the real Manager.
    run(['rollback', '--yes'], binary=installed)
    check(config.is_file(), 'configuration preserved across rollback')
    (work / 'gui-environment.json').write_text(json.dumps({'environment': {k: env[k] for k in
        ('CYI_SANDBOX','CYI_RELEASES_DIR','LOCALAPPDATA','APPDATA')}, 'root': str(root)}, indent=2), encoding='utf-8')
    print('GUI fixture retained: ' + str(root), flush=True)


if __name__ == '__main__': main()
