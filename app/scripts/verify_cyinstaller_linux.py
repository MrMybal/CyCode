"""Opt-in Linux acceptance of real signed Core releases; never runs implicitly.

Run inside an isolated Linux VM. --releases contains v0.1.8 and the unpublished
v0.1.9 metadata-only acceptance fixture. No signing key is required in the VM.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--releases', type=Path, required=True)
    p.add_argument('--work', type=Path, required=True)
    p.add_argument('--gui', action='store_true', help='Requires xvfb-run; captures the real installer')
    a = p.parse_args()
    if sys.platform != 'linux': p.error('Run on Linux')
    work = a.work.resolve(); work.mkdir(parents=True, exist_ok=False)
    repo = work / 'releases/MrMybal/CyCode'
    shutil.copytree(a.releases, repo)
    for file in repo.rglob('*.run'): file.chmod(0o755)
    sandbox = work / 'sandbox'; home = sandbox / 'home'
    root = home / '.local/opt/CyCodeCore-CyInstaller'
    env = {**os.environ, 'CYI_SANDBOX':str(sandbox), 'CYI_RELEASES_DIR':str(work / 'releases'),
           'XDG_DATA_HOME':str(home / '.local/share'), 'XDG_CONFIG_HOME':str(home / '.config'),
           'PYTHONDONTWRITEBYTECODE':'1', 'LANG':'C.UTF-8'}
    env.pop('DISPLAY', None); env.pop('WAYLAND_DISPLAY', None)
    checks = []

    def check(ok, name):
        checks.append({'case':name, 'passed':bool(ok)})
        (work / 'report.json').write_text(json.dumps({'platform':sys.platform, 'checks':checks}, indent=2)+'\n')
        print(('PASS ' if ok else 'FAIL ') + name, flush=True)
        if not ok: raise AssertionError(name)

    def process(argv, codes=(0,), timeout=240):
        result = subprocess.run(list(map(str, argv)), env=env, capture_output=True,
                                text=True, errors='replace', timeout=timeout)
        if result.returncode not in codes:
            raise RuntimeError(f'{argv[0]} exit {result.returncode}: '+(result.stdout+result.stderr)[-3000:])
        return result

    engine = root / '_cyinstall/cyinstall'

    def run(*args, codes=(0,)):
        result = process([engine, '--json', *args], codes)
        events = [json.loads(line) for line in result.stdout.splitlines() if line.startswith('{')]
        return next(row for row in reversed(events) if row.get('type') == 'result')

    setup = repo / 'v0.1.8/CyCodeCore-0.1.8-linux-x64-setup.run'
    process([setup, '--silent', '--dir', root])
    check((root / '_cyinstall/app-install.json').is_file(), 'real offline .run installs complete Core')
    check(run('info')['app']['version']=='0.1.8', 'installed engine resolves its receipt')
    check(run('verify')['code']==0, 'installed inventory and executable modes verify')
    check(all(os.access(root / name, os.X_OK) for name in ('CyCodeCore','cycode_cli','tools/rg','_cyinstall/cyinstall-ui')),
          'all Linux entry points retain executable permissions')
    check(process([root / 'CyCodeCore', '--version']).stdout.startswith('CyCode '), 'lifecycle launcher verifies and confirms native health')
    check(run('startup')['status']=='ok', 'healthy launcher clears pending startup')
    project = work / 'project'; project.mkdir(); (project / 'main.cpp').write_text('int indexed_answer = 42;\n')
    registered = process([sys.executable, '-B', root / 'app/scripts/install_core_agents.py', '--home', root,
        '--workspace', project, '--skill-home', work / 'skills', '--enable'])
    record = json.loads(registered.stdout)
    check(record['enabled'] and record['nativePresent'] and not record['executed'], 'installed agent registration enables native MCP without a Python host')
    process([sys.executable, '-B', Path(__file__).with_name('verify_native_automation.py'),
             '--executable',root / 'cycode_cli', '--fixture',work / 'installed-native'], timeout=180)
    check(json.loads((work / 'installed-native/report.json').read_text())['workspaceUnchangedOnDisk'],
          'installed native CLI/MCP search edit undo jobs permissions pass')
    check((root / 'app/Documentation/Documentation.html').is_file(), 'offline EN/FR reader is included')
    offline = work / 'offline'; releases = work / 'releases'
    releases.rename(offline)
    try:
        failed = subprocess.run([engine,'--json','check'], env=env, capture_output=True, timeout=30)
        check(failed.returncode != 0, 'offline without cached metadata is an error')
    finally: offline.rename(releases)
    check(run('check', codes=(100,))['latest_version']=='0.1.9', 'signed metadata-only newer fixture discovered')
    signed = repo / 'v0.1.9/update.json'; original = signed.read_bytes()
    signed.write_bytes(original.replace(b'recommended', b'optional'))
    try:
        rejected = subprocess.run([engine,'--json','check'], env=env, capture_output=True, timeout=30)
        check(rejected.returncode==4, 'tampered signed release rejected')
    finally: signed.write_bytes(original)
    releases.rename(offline)
    try:
        result=run('check',codes=(100,))
        check(result['offline'] and result['cached'], 'offline cached update explicitly labelled')
    finally: offline.rename(releases)
    check(run('update','--download-only',codes=(102,))['code']==102, 'signed payload download and verification succeed')
    check(run('check',codes=(102,))['status']=='update_ready', 'downloaded fixture is ready')
    config=home / '.local/share/CyCodeCore/manager/acceptance/preferences.json'
    config.parent.mkdir(parents=True,exist_ok=True); config.write_text('{"keep":true,"language":"fr"}')
    local_data=root / 'data/keep.txt';local_data.parent.mkdir();local_data.write_text('user data')
    dependency=root / 'dependencies/keep.txt';dependency.parent.mkdir();dependency.write_text('private tool')
    run('update','--apply')
    check(run('info')['app']['version']=='0.1.9', 'real signed update replaces installed Core')
    check(config.is_file() and local_data.read_text()=='user data' and dependency.read_text()=='private tool',
          'XDG settings project data and private dependencies survive update')
    for _ in range(3): run('startup')
    check(run('startup',codes=(103,))['status']=='rollback_suggested', 'unconfirmed repeated startup offers rollback')
    headless=process([root / 'CyCodeCore','--version'],codes=(103,))
    check('recovery required' in headless.stderr, 'headless launcher reports recovery without opening a hidden GUI')
    run('rollback','--yes')
    check(run('info')['app']['version']=='0.1.8', 'previous complete Core restored')
    run('update','--apply')
    process([root / 'CyCodeCore','--version'])
    check(run('startup')['status']=='ok', 'successful updated launcher confirms health')
    run('rollback','--yes')
    if a.gui:
        shots=work / 'shots'
        def gui(argv, name):
            process(['xvfb-run','-a',*argv,'--lang','fr','--capture-dir',shots/name], timeout=180)
            images=list((shots/name).glob('*.png'))
            check(bool(images) and all(f.read_bytes()[:8]==b'\x89PNG\r\n\x1a\n' and
                min(struct.unpack('>II',f.read_bytes()[16:24]))>=400 for f in images), 'real graphical '+name+' captured')
        gui([setup,'--choice','modify'], 'modify')
        gui([root / '_cyinstall/cyinstall-ui','update','ui','--app','mrmybal.cycodecore'], 'update')
        check(run('info')['app']['version']=='0.1.9', 'graphical update installs the signed fixture')
        process([root / 'CyCodeCore','--version'])
    run('uninstall','--yes')
    check(not engine.exists() and config.is_file() and local_data.is_file() and dependency.is_file(),
          'normal uninstall removes program and preserves settings data dependencies')
    # Separate fresh homes exercise full wizard/online bootstrap, with no old
    # receipt/data or cached update from the first installation.
    for kind in (('wizard', 'online') if a.gui else ('online',)):
        fresh = work / (kind+'-sandbox'); fresh_home = fresh / 'home'
        fresh_root = fresh_home / '.local/opt/CyCodeCore-CyInstaller'
        fresh_env = {**env, 'CYI_SANDBOX':str(fresh),
            'XDG_DATA_HOME':str(fresh_home / '.local/share'), 'XDG_CONFIG_HOME':str(fresh_home / '.config')}
        command = ([str(setup), '--dir',str(fresh_root)] if kind == 'wizard' else
            [str(repo / 'v0.1.8/CyCodeCore-linux-x64-websetup.run'), '--silent', '--dir',str(fresh_root)])
        if kind == 'wizard': command = ['xvfb-run','-a',*command,'--lang','fr','--capture-dir',str(work/'shots/install')]
        result = subprocess.run(command, env=fresh_env, capture_output=True, text=True, timeout=240)
        check(result.returncode==0 and (fresh_root/'cycode_cli').is_file(), 'fresh '+kind+' installation succeeds')
        receipt=json.loads((fresh_root/'_cyinstall/app-install.json').read_text())
        check(receipt['version']==('0.1.8' if kind=='wizard' else '0.1.9'), kind+' installs the expected signed/local version')
        result=subprocess.run([str(fresh_root/'_cyinstall/cyinstall'),'--json','uninstall','--yes'],
                              env=fresh_env,capture_output=True,text=True,timeout=90)
        check(result.returncode==0, kind+' installation uninstalls normally')
    print(json.dumps({'checks':len(checks),'passed':True,'work':str(work)}), flush=True)


if __name__ == '__main__': main()
