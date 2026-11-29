"""Regenerate Core packaging and offline help from a verified release; never compile."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import stat
import subprocess
import sys
import zipfile

from package_core import ROOT, VERSION, installer, manifest, read_file, sha
from verify_documentation import verify


def load_payload(release, platform):
    sums = {}
    for line in read_file(release / 'SHA256SUMS.txt', 65536).decode('utf-8').splitlines():
        digest, name = line.split('  ', 1)
        if (len(digest) != 64 or any(c not in '0123456789abcdef' for c in digest)
                or Path(name).name != name or '/' in name or '\\' in name or name in sums):
            raise ValueError('Invalid release checksum inventory')
        sums[name] = digest
    for name, digest in sums.items():
        # Setup files can exceed the normal single-payload-file budget.
        if sha(read_file(release / name, 128 * 1024 * 1024)) != digest:
            raise ValueError('Previous release checksum mismatch: ' + name)
    update = json.loads(read_file(release / 'update.json'))
    previous_manifest = json.loads(read_file(release / 'cyinstaller.json'))
    current_manifest = json.loads(read_file(ROOT / '.cyinstaller/cyinstaller.json'))
    if (update['version'] != VERSION or update['app_id'] != current_manifest['app']['id']
            or update['signing'] != current_manifest['signing']
            or previous_manifest['app']['id'] != current_manifest['app']['id']
            or previous_manifest['source'] != current_manifest['source']
            or previous_manifest['signing'] != current_manifest['signing']
            or previous_manifest['paths'] != current_manifest['paths']
            or previous_manifest['portable'] != current_manifest['portable']):
        raise ValueError('Repackaging cannot change version, identity, trust or storage policy')
    archive = release / update['assets'][platform]['payload']['file']
    expected = update['assets'][platform]['payload']['sha256']
    if archive.name not in sums or sha(read_file(archive)) != expected:
        raise ValueError('Payload is not in the verified release')
    entries, executables = {}, []
    with zipfile.ZipFile(archive) as source:
        if len(source.infolist()) > 4096 or sum(e.file_size for e in source.infolist()) > 240 * 1024 * 1024:
            raise ValueError('Payload budget exceeded')
        for entry in source.infolist():
            name = entry.filename
            path = PurePosixPath(name)
            if (not name or path.is_absolute() or '\\' in name or ':' in name
                    or any(part in ('', '.', '..', '_cyinstall', '.git') for part in name.rstrip('/').split('/'))
                    or stat.S_ISLNK(entry.external_attr >> 16)):
                raise ValueError('Unsafe payload entry: ' + name)
            if entry.is_dir(): continue
            if name in entries: raise ValueError('Duplicate payload entry')
            entries[name] = source.read(entry)
            if entry.external_attr >> 16 & 0o111: executables.append(name)
    record = json.loads(entries['core-distribution.json'])
    declared = {row['path']: row for row in record['files']}
    if len(declared) != len(record['files']) or set(entries) != set(declared) | {'core-distribution.json', 'INSTALL.md'}:
        raise ValueError('Unexpected application payload files')
    for name, row in declared.items():
        if sha(entries[name]) != row['sha256'] or len(entries[name]) != row['size']:
            raise ValueError('Application inventory differs: ' + name)
    return entries, executables, record, expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--previous-release', type=Path, required=True)
    parser.add_argument('--revision', required=True, help='Exact clean packaging source commit')
    parser.add_argument('--cyinstaller', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if os.name != 'nt' and sys.platform != 'linux':
        parser.error('Repackage Windows on Windows or Linux in an existing Linux environment')
    platform = 'win-x64' if os.name == 'nt' else 'linux-x64'
    git = ['git', '-c', 'safe.directory=' + ROOT.as_posix(), '-C', str(ROOT)]
    if (subprocess.check_output([*git, 'rev-parse', 'HEAD'], text=True).strip() != args.revision
            or subprocess.check_output([*git, 'status', '--porcelain'], text=True).strip()):
        raise ValueError('Package only a clean checkout at the supplied commit')
    entries, executables, previous, payload_hash = load_payload(args.previous_release, platform)
    original = dict(entries)
    # Only the human guide and its generated reader change. All application,
    # runtime, library and external-tool bytes come from the validated release.
    entries['app/Docs/CyInstaller.md'] = read_file(ROOT / 'app/Docs/CyInstaller.md')
    entries['INSTALL.md'] = entries['app/Docs/CyInstaller.md']
    docs = ROOT / 'app/Documentation'
    verify(docs)
    entries = {name: data for name, data in entries.items() if not name.startswith('app/Documentation/')}
    for file in sorted(docs.rglob('*')):
        if file.is_file(): entries['app/Documentation/' + file.relative_to(docs).as_posix()] = read_file(file)
    entries.pop('core-distribution.json')
    # INSTALL.md is a derived convenience file, as in the initial packager.
    install_guide = entries.pop('INSTALL.md')
    record = manifest(entries, VERSION, args.revision, agents_only=False)
    for key in ('platform', 'pythonRuntime'):
        if key in previous: record[key] = previous[key]
    record.update(binarySourceRevision=previous.get('binarySourceRevision', previous['sourceRevision']),
                  repackagedFromPayloadSha256=payload_hash, packagingOnly=True)
    entries['core-distribution.json'] = (json.dumps(record, indent=2) + '\n').encode()
    entries['INSTALL.md'] = install_guide
    changed = [name for name in set(original) | set(entries) if original.get(name) != entries.get(name)]
    if any(not (name in ('core-distribution.json', 'INSTALL.md', 'app/Docs/CyInstaller.md')
                or name.startswith('app/Documentation/')) for name in changed):
        raise ValueError('Repackaging modified executable application content')
    args.output.mkdir(parents=True, exist_ok=False)
    destination = installer(entries, VERSION, args.output, args.cyinstaller,
                            platform=platform, executable=executables)
    print(json.dumps({'version': VERSION, 'platform': platform, 'output': str(destination),
        'packagingRevision': args.revision, 'binarySourceRevision': record['binarySourceRevision'],
        'applicationBinariesRebuilt': False, 'changedPayloadFiles': sorted(changed)}))


if __name__ == '__main__': main()
