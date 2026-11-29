# CyInstaller installation and updates

## Contract {#contract}

Distribution 0.1.9 uses CyInstaller 0.1.0 at
`410d520f2f7298f61f8046b27d1e7ce0f338a37a`, downloaded release binaries verified
against GitHub asset digests and SHA256SUMS before execution. Their exact hashes
are locked in app/cyinstaller-source.lock.json. Native API contract stays 0.2.3;
app/distribution-version.json owns the delivery version printed by the CLI.

Permanent ID: mrmybal.cycodecore. Existing installed default roots and AppData/XDG
paths are preserved. Explicit signing.mode=github trusts configured MrMybal/CyCode,
HTTPS and SHA-256. No publisher key, --key, signature file or token is used.
This is not Authenticode or a cryptographic publisher signature.

## First migration {#migration}

Old Inno/unmanaged copies and local Ed25519/root installs must migrate manually:
keep the old installation/trust/data, install offline into a new empty folder,
preview Manager's owned connection/settings migration, reconnect clients and test.
Ed25519/root refuses ordinary GitHub-mode updates. Do not replace old trust state,
delete receipts or pass a signed previous manifest to downgrade it.
Public core-v0.1.1 through core-v0.1.6 predate CyInstaller. Their Git tags remain
historical after the owner-requested removal of obsolete release downloads.

## Update lifecycle {#updates}

app/cyinstaller.py is the only application process adapter. Manager, compatibility
CLI and Linux lifecycle launcher invoke their own _cyinstall engines, never PATH.
startup precedes data initialization, confirm follows healthy snapshot/native
initialization. Code 103 offers recovery. Automatic checks honor engine settings;
manual checks are explicit. Downloaded is distinct from installed; cache/offline
and failures are never reported as up to date. Update UI receives actual caller
PID, --wait-pid and --relaunch. Later keeps the caller running. Save work and
close clients normally; strategy ask never forcibly kills a refusing client.
Relaunch consumes --cy-updated-from, then confirms or offers rollback on failures.

Managed portables use official release-generated portable.json and relative
app-install.json. No application receipt fabrication. The adapter passes
--portable-dir explicitly, validates paths/identity and resolves storage relative
to its actual root, independent of cwd. Config/cache/logs use UserData/, data uses
data/, dependencies and agent-state are preserved. Moving a copy preserves its
own state; external client executable paths need reviewed rebinding. Two copies
and installed roots remain independent.

## Local GitHub-mode packaging {#build}

Build current production Core/Manager with BUILD_TESTING=OFF. Generate docs, commit
reviewed sources, then package the exact clean SHA. Never pass --key.

```text
python -B app/scripts/build_documentation.py
python -B app/scripts/package_core.py --revision <SHA> --build <Core-build> --executable <Core-build>/Release/cycode_cli.exe --manager-executable <Manager-build>/Release/CyCodeManager.exe --manager-bundle <verified-bundle> --cyui-source <pinned-CyUI> --tools-root <verified-tools> --documentation app/Documentation --output <new-output> --installer --cyinstaller <verified-engine>/cyinstall.exe
python3 -B app/scripts/package_core_linux.py --revision <SHA> --executable <Linux-build>/cycode_cli --ripgrep <verified>/rg --ripgrep-archive <original-pinned.tar.gz> --ripgrep-license-dir <licences> --documentation app/Documentation --cyinstaller <verified-Linux-engine>/cyinstall --output <new-output>
cyinstall release-manifest --manifest .cyinstaller/cyinstaller.json --changelog .cyinstaller/CHANGELOG.md --version 0.1.9 --assets <merged-Windows-Linux-output> --out <merged-output>/update.json
```

Merge matching platform outputs, compare shared manifest, retain manifest assets,
regenerate SHA256SUMS over every release file except itself, and publish all files
under v0.1.9. User archives are -portable.zip; updater archives
-portable-payload.zip are also required. Windows .exe, Linux .run/.deb, installed
payloads, engines, manifest/assets, update.json and sums must be available together.
No benchmark/control reports, private fixtures, caches or signing keys are shipped.
Use --previous only with a compatible GitHub-mode predecessor. The first public
CyInstaller release has no managed predecessor.

## Verification and remaining scope {#validation}

Source/data suites validate reviewed client settings and portable path isolation.
Release acceptance is opt-in with production binaries in isolated CYI_SANDBOX
fixtures, never implicit CTest. Private reports remain outside the payload.
No GitHub Actions or antivirus changes are used. Read release notes for checks
actually completed; no claim of Authenticode reputation or exhaustive GUI QA.

## Linux x64 delivery {#linux}

Machine installations keep native mutable state in the invoking user's
`XDG_DATA_HOME/CyCodeCore/native/` (default `~/.local/share/CyCodeCore/native/`)
or `%LOCALAPPDATA%/CyCodeCore/native/`. Native jobs/settings use `data/`, legacy
agent receipts use `agent-state/`, private tools use `dependencies/` there.
The executable/resource root stays immutable and explicit job-state overrides win.
Existing per-user and portable layouts remain unchanged. Manager preferences
retain their original per-installation location. No user needs to run Core as
administrator merely to create its default SDK state after a machine install.

Ubuntu 24.04 x64 build: Python >=3.11 for lifecycle/agent helpers, libcurl,
libstdc++ >=13 and glibc >=2.38. Native CLI/MCP is independent of Python and GUI.
Windows Manager is not ported. .run defaults per-user; .deb installs machine-wide
and updates through the verified local package via APT elevation, without an APT
publisher repository. User configuration remains XDG-based.
Optional system clangd is an explicit package-manager choice. Portables retain
executable modes and use local UserData/data paths.

### Linux acceptance {#linux-validation}

Current release compilation/acceptance uses existing Ubuntu 24.04 WSL. Previous
0.1.8 source validation used two isolated Ubuntu 24.04 VMs (same distribution).
macOS, ARM64, other distributions and older glibc/libstdc++ remain unvalidated.
Headless recovery returns 103 with rollback instructions instead of claiming
to open a GUI. Native clients launch cycode_cli directly.
