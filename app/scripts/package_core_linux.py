"""Prepare native Linux CyInstaller assets without copying a private signing key.

Run on Linux. Sign update.json afterwards on the publisher's trusted host with
CyInstaller release-manifest/sign. Nothing is uploaded or built by this script.
"""
import argparse
import json
from pathlib import Path
import platform
import shutil
import struct
import subprocess
import zipfile
from package_core import ROOT, VERSION, runtime_entries, read_file, manifest, sha


LAUNCHER = b'''#!/usr/bin/env python3
from pathlib import Path
import sys
home = Path(__file__).resolve().parent
sys.path.insert(0, str(home / 'app'))
from core_entry import main
try:
    raise SystemExit(main(home))
except Exception as error:
    print(str(error), file=sys.stderr)
    raise SystemExit(1)
'''


def elf_x64(path):
    data = read_file(path)
    if data[:6] != b'\x7fELF\x02\x01' or len(data) < 64 or struct.unpack_from('<H', data, 18)[0] != 62:
        raise ValueError('An actual Linux x86-64 ELF is required: ' + str(path))
    return data


def archive(path, entries, executable=()):
    if path.exists(): raise ValueError('Existing archive preserved')
    seen = set()
    for name in entries:
        if (not name or name.startswith('/') or ':' in name or '\\' in name or name.casefold() in seen
                or any(part in ('', '.', '..', '.git', '_cyinstall', 'data', 'runtime', '__pycache__') for part in name.split('/'))):
            raise ValueError('Unsafe payload path')
        seen.add(name.casefold())
    if len(entries) > 4096 or sum(map(len, entries.values())) > 240 * 1024 * 1024:
        raise ValueError('Core package budget exceeded')
    with zipfile.ZipFile(path, 'x', zipfile.ZIP_DEFLATED, compresslevel=9) as output:
        for name, data in sorted(entries.items()):
            entry = zipfile.ZipInfo(name, (2026, 11, 27, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = (0o100755 if name in executable else 0o100644) << 16
            entry.compress_type = zipfile.ZIP_DEFLATED
            output.writestr(entry, data)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--version', default=VERSION)
    p.add_argument('--revision', required=True)
    p.add_argument('--executable', type=Path, required=True)
    p.add_argument('--ripgrep', type=Path, required=True)
    p.add_argument('--ripgrep-archive', type=Path, required=True, help='Original pinned archive, never an arbitrary executable')
    p.add_argument('--ripgrep-license-dir', type=Path, required=True)
    p.add_argument('--documentation', type=Path, required=True)
    p.add_argument('--cyinstaller', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    if platform.system() != 'Linux' or platform.machine() not in ('x86_64', 'amd64'):
        p.error('Author Linux x64 assets on Linux x64')
    git = ['git', '-c', 'safe.directory=' + ROOT.as_posix(), '-C', str(ROOT)]
    head = subprocess.check_output([*git, 'rev-parse', 'HEAD'], text=True).strip()
    dirty = subprocess.check_output([*git, 'status', '--porcelain', '--untracked-files=normal'], text=True)
    if head != a.revision or dirty.strip():
        raise ValueError('Package a clean checkout at the exact supplied source revision')
    entries = runtime_entries(ROOT)
    entries['cycode_cli'] = elf_x64(a.executable)
    entries['CyCodeCore'] = LAUNCHER
    rg_lock = json.loads(read_file(ROOT / 'app/runtime-tools.lock.json'))['ripgrep']['platforms']['linux-x64']
    if sha(read_file(a.ripgrep_archive)) != rg_lock['sha256']:
        raise ValueError('Ripgrep archive does not match its source lock')
    import tarfile
    with tarfile.open(a.ripgrep_archive) as source:
        matches = [item for item in source.getmembers() if item.isfile() and item.name.endswith('/rg')]
        if len(matches) != 1 or source.extractfile(matches[0]).read() != read_file(a.ripgrep):
            raise ValueError('Ripgrep binary is not from the verified archive')
    entries['tools/rg'] = elf_x64(a.ripgrep)
    for name in ('COPYING', 'LICENSE-MIT', 'UNLICENSE'):
        entries['tools/licenses/ripgrep/' + name] = read_file(a.ripgrep_license_dir / name)
    from verify_documentation import verify
    verify(a.documentation)
    for file in sorted(a.documentation.rglob('*')):
        if file.is_file(): entries['app/Documentation/' + file.relative_to(a.documentation).as_posix()] = read_file(file)
    record = manifest(entries, a.version, a.revision, agents_only=False)
    record.update(platform='linux-x64', pythonRuntime='system >=3.11 for lifecycle/agent helpers; native CLI/MCP is independent')
    entries['core-distribution.json'] = (json.dumps(record, indent=2) + '\n').encode()
    entries['INSTALL.md'] = entries['app/Docs/CyInstaller.md']
    a.output.mkdir(parents=True, exist_ok=False)
    payload = a.output / ('CyCodeCore-' + a.version + '-linux-x64.zip')
    archive(payload, entries, ('CyCodeCore', 'cycode_cli', 'tools/rg'))
    engine = a.cyinstaller.resolve(strict=True)
    archive(a.output / 'cyinstall-linux-x64.zip',
        {'cyinstall': elf_x64(engine), 'cyinstall-ui': elf_x64(engine.with_name('cyinstall-ui'))}, ('cyinstall', 'cyinstall-ui'))
    shutil.copyfile(ROOT / '.cyinstaller/cyinstaller.json', a.output / 'cyinstaller.json')
    for online in (False, True):
        name = ('CyCodeCore-linux-x64-websetup.run' if online else 'CyCodeCore-' + a.version + '-linux-x64-setup.run')
        command = [str(engine), '--json', 'pack', '--manifest', str(ROOT / '.cyinstaller/cyinstaller.json'),
                   '--version', a.version, '--out', str(a.output / name)]
        command += ['--online'] if online else ['--payload', str(payload)]
        subprocess.run(command, check=True)
    print(json.dumps({'state': 'unsigned-release-metadata', 'version': a.version, 'platform': 'linux-x64',
        'sourceRevision': a.revision, 'output': str(a.output), 'files': len(entries),
        'next': 'CyInstaller release-manifest then sign on the publisher host; keep publisher.key out of the VM.'}))


if __name__ == '__main__': main()
