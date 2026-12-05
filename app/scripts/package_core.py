"""Author a standalone Core package from an existing build, never build/run Core."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import zipfile

from manager_bundle import load_bundle, lock_digest
from release_package import pe_machine, version_tuple
from windows_installer import system_runtime

ROOT = Path(__file__).resolve().parents[2]
VERSION = json.loads((ROOT / 'app/distribution-version.json').read_text('utf-8'))['version']


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_file(path, limit=64 * 1024 * 1024):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > limit:
        raise ValueError('Missing, redirected or oversized package input: ' + str(path))
    return path.read_bytes()


def runtime_entries(root):
    entries = {}
    names = ['app/distribution-version.json', 'LICENSE', 'COPYRIGHT', 'icons/CyCode.ico', 'icons/CyCode.png',
             'app/core_entry.py', 'app/tool.py', 'app/core_host.py', 'app/core_updates.py', 'app/cyinstaller.py', 'app/cyinstaller-source.lock.json', 'app/contracts.py', 'app/CyTool.json',
             'app/MCPMethods.json', 'app/requirements.txt', 'app/cymcp-source.lock.json',
             'app/examples/mcp-documentation.json', 'app/examples/mcp-code-mode.js',
             'app/native_sdk.py', 'app/native_client.py', 'app/sdk_cli.py', 'app/scripts/migrate_legacy_jobs.py',
             'app/agent_config.py', 'app/agent_host.py', 'app/core_agents.py',
             'app/core_installation.py', 'app/manager_window.py', 'app/manager_backend.py',
             'app/core_dependencies.py', 'app/clangd.lock.json', 'apps/CyCodeManager/main.py',
             'apps/CyCodeManager/cyui-source.lock.json',
             'app/THIRD_PARTY_NOTICES.md', 'app/manager-runtime.lock.json',
             'app/scripts/install_core_agents.py', 'apps/CyCodeUpdater/main.py', 'app/Docs/Agents.md',
             'app/Docs/CoreInstallation.md', 'app/Docs/CyInstaller.md', 'app/Docs/NativeAutomation.md', 'app/Docs/CoreManager.md', 'app/Docs/WindowsSecurity.md',
             'app/Docs/LargeProjects.md', 'app/Docs/AnalysisProgress.md',
             'app/Docs/CoreExtraction.md', 'app/Docs/AdvancedDebugging.md', 'app/Docs/CoreQuality.md',
]
    for name in names:
        entries[name] = read_file(root / name)
    skills = root / 'app/skills/cycode-core'
    for source in sorted(skills.rglob('*')):
        if source.is_file():
            entries['app/skills/cycode-core/' + source.relative_to(skills).as_posix()] = read_file(source)
    for name in ('CyInstaller.txt', 'CyMCPSDK.txt', 'curl.txt', 'cpp-httplib.txt', 'PicoSHA2.txt', 'Monocypher.txt', 'nlohmann-json.txt',
                 'PCRE2.txt', 'utf8proc.txt', 'libvterm.txt', 'TinyXML2.txt', 'QuickJS-NG.txt', 'CyInsightLib.txt'):
        entries['app/licenses/' + name] = read_file(root / 'app/licenses' / name)
    for notice in sorted((root / 'app/licenses/cyinstaller').glob('*.txt')):
        entries['app/licenses/cyinstaller/' + notice.name] = read_file(notice)
    return entries


def collect(root, bundle, *, agents_only=False, executable=None, build=None, output=None, tools_root=None, documentation=None, manager_executable=None, cyui_source=None):
    if not agents_only and (executable is None or not executable.is_file()):
        raise ValueError('The existing production Core is missing. Packaging never rebuilds or substitutes a binary.')
    entries = runtime_entries(root)
    entries['CyCodeManager.cmd'] = (b'@echo off\r\nstart "" "%~dp0tools\\python\\pythonw.exe" -B '
                                  b'"%~dp0apps\\CyCodeManager\\main.py"\r\n')
    lock = json.loads(entries['app/manager-runtime.lock.json'])
    entries.update(load_bundle(bundle, lock))
    if not agents_only:
        if executable is None or not executable.is_file():
            raise ValueError('The existing production Core is missing. Packaging never rebuilds or substitutes a binary.')
        with executable.open('rb') as stream:
            if pe_machine(stream) != 0x8664:
                raise ValueError('A Windows x64 production Core is required')
        entries['cycode_cli.exe'] = read_file(executable)
        if manager_executable is None or cyui_source is None:
            raise ValueError('Build the CyUI Manager and supply --manager-executable and --cyui-source')
        ui_lock = json.loads(read_file(root / 'apps/CyCodeManager/cyui-source.lock.json'))
        actual = subprocess.check_output(['git', '-c', 'safe.directory=' + cyui_source.resolve().as_posix(),
            '-C', str(cyui_source), 'rev-parse', 'HEAD'], text=True).strip()
        if actual != ui_lock['revision']:
            raise ValueError('Manager notices require the exact pinned CyUI source')
        with manager_executable.open('rb') as stream:
            if pe_machine(stream) != 0x8664: raise ValueError('A Windows x64 Manager is required')
        entries['CyCodeManager.exe'] = read_file(manager_executable)
        for source, target in [('LICENSE', 'CyUI.txt'), ('third_party/imgui/LICENSE.txt', 'Dear-ImGui.txt'),
                               ('third_party/jetbrains-mono/OFL.txt', 'JetBrains-Mono.txt')]:
            entries['apps/CyCodeManager/licenses/' + target] = read_file(cyui_source / source)
        if build is None:
            raise ValueError('The production build directory is required for its MSVC runtime')
        entries.update(system_runtime(build, 'Release', output))
        cache = read_file(build / 'CMakeCache.txt').decode('utf-8-sig')
        if any(line.startswith('CYMCP_ENABLE_INSIGHT:') and line.rsplit('=', 1)[-1] in {'ON', 'TRUE', '1'}
               for line in cache.splitlines()):
            runtime = executable.with_name('CyInsightLib.dll')
            with runtime.open('rb') as stream:
                if pe_machine(stream, dll=True) != 0x8664:
                    raise ValueError('The instrumented Core requires its matching x64 shared CyInsightLib runtime')
            entries['CyInsightLib.dll'] = read_file(runtime)
        tools = tools_root or root / 'runtime/tools'
        stamp = json.loads(read_file(tools / 'ripgrep.json'))
        locked = json.loads(read_file(root / 'app/runtime-tools.lock.json'))['ripgrep']['platforms']['windows-x64']
        binary = read_file(tools / 'rg.exe')
        if stamp['archiveSha256'] != locked['sha256'] or stamp['binarySha256'] != sha(binary):
            raise ValueError('The installed ripgrep does not match its pinned inventory')
        entries['tools/rg.exe'] = binary
        for name in ('COPYING', 'LICENSE-MIT', 'UNLICENSE'):
            entries['tools/licenses/ripgrep/' + name] = read_file(tools / 'licenses/ripgrep' / name)
        from verify_documentation import verify
        help_root = documentation or root / 'app/Documentation'
        verify(help_root)
        for source in sorted(help_root.rglob('*')):
            if source.is_file():
                entries['app/Documentation/' + source.relative_to(help_root).as_posix()] = read_file(source)
    return entries


def manifest(entries, version, revision, *, agents_only):
    version_tuple(version)
    if not revision or len(revision) != 40 or any(c not in '0123456789abcdef' for c in revision):
        raise ValueError('An exact source commit is required')
    return {'format': 'cycode-core-distribution/1', 'product': 'CyCodeCore',
            'version': version, 'channel': 'preview', 'engineVersion': json.loads(entries['app/CyTool.json'])['version'],
            'sourceRevision': revision, 'platform': 'windows-x64',
            'state': 'agents-only' if agents_only else 'complete', 'nativeExecutedByPackager': False,
            'files': [{'path': n, 'size': len(b), 'sha256': sha(b)} for n, b in sorted(entries.items())]}


def write_archive(path, entries, version):
    # The archive has one product root and only explicitly collected files.
    seen = set()
    for name in entries:
        if (name.startswith('/') or '\\' in name or ':' in name or
                any(p in {'', '.', '..', '.git', '__pycache__', 'data', 'runtime'} for p in name.split('/')) or
                name.lower() in seen):
            raise ValueError('Unsafe archive entry')
        seen.add(name.lower())
    if any(any(n[:i] in seen for i, c in enumerate(n) if c == '/') for n in seen):
        raise ValueError('File/directory archive collision')
    if len(entries) > 4096 or sum(map(len, entries.values())) > 240 * 1024 * 1024:
        raise ValueError('Core package budget exceeded')
    if path.exists():
        raise ValueError('An existing archive is preserved')
    with zipfile.ZipFile(path, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in sorted(entries.items()):
            info = zipfile.ZipInfo('CyCodeCore-' + version + '/' + name, (2026, 11, 9, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)


def verify_engine(engine, platform):
    engine = engine.resolve(strict=True)
    locked = json.loads(read_file(ROOT / 'app/cyinstaller-source.lock.json'))['releaseAssets'][platform]
    for name, digest in locked['binaries'].items():
        if sha(read_file(engine.with_name(name))) != digest:
            raise ValueError('CyInstaller differs from the verified release: ' + name)
    return engine


def installer(entries, version, output, engine=None, previous=None, *, platform='win-x64', executable=()):
    if json.loads(entries['core-distribution.json'])['state'] != 'complete':
        raise ValueError('A complete native payload is required')
    if json.loads(read_file(ROOT / '.cyinstaller/cyinstaller.json'))['signing'] != {'mode': 'github'}:
        raise ValueError('This distribution requires explicit GitHub trust without a signing key')
    engine = verify_engine(engine, platform)
    with tempfile.TemporaryDirectory(prefix='core-setup-', dir=output) as temporary:
        stage = Path(temporary) / 'files'
        for name, data in entries.items():
            target = stage / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            if name in executable: target.chmod(0o755)
        destination = output / ('cyinstaller-' + version)
        command = [str(engine), '--json', 'release', '--manifest', str(ROOT / '.cyinstaller/cyinstaller.json'),
            '--changelog', str(ROOT / '.cyinstaller/CHANGELOG.md'), '--app-dir', str(stage), '--version', version,
            '--out', str(destination), '--platform', platform]
        if previous: command += ['--previous', str(previous)]
        subprocess.run(command, check=True)
        # GitHub assets are flat. Keep the manifest's relative icon/licence
        # resources together for downstream offline release authoring.
        with zipfile.ZipFile(destination / 'cyinstaller-assets.zip', 'x', zipfile.ZIP_DEFLATED) as assets:
            for name in ('CyCode.ico', 'LICENSE.txt'):
                entry = zipfile.ZipInfo('assets/' + name, (2026, 11, 28, 0, 0, 0))
                entry.compress_type = zipfile.ZIP_DEFLATED
                entry.external_attr = 0o100644 << 16
                assets.writestr(entry, read_file(ROOT / '.cyinstaller/assets' / name))
        (destination / 'SHA256SUMS.txt').write_text(''.join(
            sha(path.read_bytes()) + '  ' + path.name + '\n' for path in sorted(destination.iterdir())
            if path.is_file() and path.name != 'SHA256SUMS.txt'), encoding='utf-8')
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--version', default=VERSION)
    parser.add_argument('--revision', required=True, help='Exact clean source commit being packaged')
    parser.add_argument('--manager-bundle', '--mcp-bundle', dest='manager_bundle', type=Path, help='Verified stdlib-only Manager bundle (old flag retained)')
    parser.add_argument('--build', type=Path)
    parser.add_argument('--executable', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--agents-only', action='store_true', help='Explicitly omit the native Core; not an active installation')
    parser.add_argument('--installer', action='store_true')
    parser.add_argument('--cyinstaller', type=Path, help='Production CyInstaller CLI with its matching UI')
    parser.add_argument('--previous', type=Path, help='Previous compatible GitHub-mode update.json')
    parser.add_argument('--tools-root', type=Path, help='Existing verified ripgrep installation; never downloaded by this command')
    parser.add_argument('--documentation', type=Path, help='Verified complete local CyDoc export')
    parser.add_argument('--manager-executable', type=Path, help='Built production CyUI Manager')
    parser.add_argument('--cyui-source', type=Path, help='Pinned Manager CyUI source, for license notices')
    args = parser.parse_args()
    if args.version != VERSION:
        parser.error('Version must match app/distribution-version.json')
    if args.agents_only and args.installer:
        parser.error('--installer requires the real native Core')
    if args.installer and args.cyinstaller is None:
        parser.error('--installer requires --cyinstaller')
    git = ['git', '-c', 'safe.directory=' + ROOT.as_posix(), '-C', str(ROOT)]
    head = subprocess.check_output([*git, 'rev-parse', 'HEAD'], text=True).strip()
    dirty = subprocess.check_output([*git, 'status', '--porcelain', '--untracked-files=normal'], text=True)
    if head != args.revision or dirty.strip():
        raise ValueError('Commit the reviewed sources first; revision must match the clean checkout being packaged')
    args.output.mkdir(parents=True, exist_ok=True)
    lock = json.loads(read_file(ROOT / 'app/manager-runtime.lock.json'))
    bundle = args.manager_bundle or ROOT / 'runtime/manager-bundles' / lock_digest(lock)
    entries = collect(ROOT, bundle, agents_only=args.agents_only, executable=args.executable,
                      build=args.build, output=args.output, tools_root=args.tools_root, documentation=args.documentation,
                      manager_executable=args.manager_executable, cyui_source=args.cyui_source)
    record = manifest(entries, args.version, args.revision, agents_only=args.agents_only)
    entries['core-distribution.json'] = (json.dumps(record, indent=2) + '\n').encode('utf-8')
    entries['INSTALL.md'] = entries['app/Docs/CoreInstallation.md']
    if args.installer:
        destination = installer(entries, args.version, args.output, args.cyinstaller, args.previous)
        results = sorted(p for p in destination.iterdir() if p.is_file())
    else:
        suffix = 'agents-only.zip' if args.agents_only else 'unmanaged-windows-x64.zip'
        archive = args.output / ('CyCodeCore-' + args.version + '-' + suffix)
        write_archive(archive, entries, args.version)
        results = [archive]
    print(json.dumps({'state': record['state'], 'assets': [str(p) for p in results],
                      'files': len(entries), 'nativeExecuted': False}, indent=2))


if __name__ == '__main__':
    main()
