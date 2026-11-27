---
id: cyinstaller
title: CyInstaller installation and updates
section: API and extensions
parent: core-installation
order: 264
revision: 3
---

## Contract {#contract}

Core package **0.1.7** adopts CyInstaller **0.1.0**, revision
`a74e1b751e895cb60b6755e21f2bd387b040e91e`. The native engine contract stays 0.2.3.
The public 0.1.6 assets remain the old Inno/portable release until a new publication.
Permanent ID: `mrmybal.cycodecore`. Initial distribution: Windows x64, per-user.
Core stays headless; Manager is the graphical entry point. Core/SDK, Manager's
Python stdlib, app-local runtimes, ripgrep, licences and offline EN/FR help remain
bundled. Private clangd installation still requires review; no global PATH change.

CyInstaller owns release/channel selection, download/cache, signatures/checksums,
normal process closure, replacement, relaunch and rollback. The single process
adapter is `app/cyinstaller.py`, used by Manager, startup checks and CLI/compatibility
entries. Errors retain engine codes/details; there is no old updater fallback.

## First migration {#migration}

Run the **offline Setup** received through a trusted publisher channel. The default
is `%LOCALAPPDATA%/Programs/CyCodeCore-CyInstaller`, separate from the previous root.
An occupied legacy folder is refused before legacy actions. Extracting the ZIP
stays portable. Missing/corrupt `_cyinstall` registration needs Setup/repair;
never fabricate receipts or copy a global engine into a portable copy.

In **Agents and skills > Previous installation**, choose the previous installation
root and **Review migration**, then review paths/skipped entries before applying.
Only unchanged owned MCP entries are rebound. Explicit access profiles and disabled
state are retained. Destination entries/preferences win; modified/unowned client
entries and personal skills are preserved. Private backups precede reviewed writes. Missing destination JSON settings under
`data/settings` are copied after review; existing destination settings win.

Previous binaries, jobs/recovery, private clangd and backups remain in place.
Projects and `.cycode` caches are outside installer payloads. Reinstall clangd in
the new root from Dependencies if needed. No large dependency is moved implicitly.
Keep the old installation until its clients/jobs are closed and new connections
work. Disable the old optional sign-in checker through its Setup/Windows Startup
before enabling the new shortcut. No legacy uninstaller/registry cleanup runs.

Manager state stays under `%LOCALAPPDATA%/CyCodeCore/manager/<root-hash>`, other
Core data under `%LOCALAPPDATA%/CyCodeCore` or explicit connection/project paths.
Normal uninstall retains configuration/data. `--keep config,data` is only valid
with `--clean`; omit both for normal removal. Deliberate cache/log cleanup can use
`--clean --keep config,data`. Never use bare `--clean` to preserve Core data.

## Update lifecycle {#updates}

Manager runs `startup` before loading data and `confirm` after its UI/first snapshot
initialize. Code 103 opens rollback UI and exits normally. Then a worker runs
`check --auto`, respecting engine preferences/interval. Manual checks omit `--auto`.
The final `type: result` and exit code are interpreted: 100 available, 102 ready.
Cached/offline and errors remain distinct from up to date.

**Open CyInstaller** passes the actual Manager PID, `--wait-pid` and `--relaunch`
to the installed matching UI. The worker prepares a validated argv handoff;
the native Manager launches it outside its short-lived worker job. Opening it or
**Later** keeps Manager running.
Acceptance asks normal closure. Save/checkpoint and close Core/MCP clients first:
strategy `ask`, never forced termination. A refusing client produces a failure.
CyInstaller applies and relaunches with `--cy-updated-from`; initialization confirms
the new version. Repeated failed startups offer rollback.

```text
tools/python/python.exe -B app/cyinstaller.py --home . check
tools/python/python.exe -B app/cyinstaller.py --home . --auto check
tools/python/python.exe -B app/cyinstaller.py --home . update-ui
_cyinstall/cyinstall.exe --json config --app mrmybal.cycodecore set auto_check false
_cyinstall/cyinstall.exe --json config --app mrmybal.cycodecore set channel beta
_cyinstall/cyinstall.exe uninstall --app mrmybal.cycodecore
```

A launched window is not proof of installation. Unmanaged development/portable
copies return `setup_required` instead of using unsigned historical releases.

## Local signed packaging {#build}

Build the revision in `app/cyinstaller-source.lock.json` with `CYI_BUILD_TESTS=OFF`
and `CYI_BUILD_UI=ON`; keep matching CLI/UI together. No GitHub Actions is used.
Generate a publisher key once outside all repositories (`cyinstall keygen --out
<private-directory>`). Keep `publisher.key` outside checkout, payload and output.
The public manifest key is permanent trust. Bundle signing does not add Windows
Authenticode or certify antivirus acceptance.

After a clean source commit and production Core/Manager builds:

```text
python -B app/scripts/build_documentation.py
python -B app/scripts/package_core.py --revision <source-SHA> --version 0.1.7 --build <Core-build> --executable <Core-build>/Release/cycode_cli.exe --manager-executable <Manager-build>/Release/CyCodeManager.exe --manager-bundle <verified-bundle> --cyui-source <pinned-CyUI> --tools-root <verified-tools> --output <empty-output> --installer --cyinstaller <engine>/cyinstall.exe --signing-key <private-directory>/publisher.key
```

The portable ZIP is unmanaged. `cyinstaller-0.1.7/` contains the complete signed
release: offline/online Setups, payload, engine, app manifest/assets, `update.json`,
signature and sums. Publish **all** generated files together under **`v0.1.7`** in
public `MrMybal/CyCode`, after separate authorization. CyInstaller reads `v<SemVer>`
without GitHub auth; old `core-v` tags remain historical. Online Setup/updates need
this publication. Next release: update `.cyinstaller/CHANGELOG.md`, retain ID/key,
pass `--previous <previous-signed-release>/update.json`. Distribution version,
changelog and tag must agree. The old unsigned release is not a valid predecessor.

The old Core-specific Inno recipe/selector/downloader/apply path are retired.
The shared native update library remains for IDE/Reader consumers; their
repositories/install protocols are outside this migration.

## Verification and remaining scope {#validation}

Windows, 2026-11-27: production CyInstaller CLI/UI and CyCodeManager compiled
locally with native test targets disabled. The installed real Core starts; actual
Manager snapshot/check/confirm worker calls succeed. **23 engine acceptance
checks** cover full signed releases, offline Setup, occupied-folder refusal,
installed inventory, offline errors/cache, signature tampering, download/apply,
configuration preservation, failed-start rollback, healthy confirmation and normal
Manager closure/uninstall with data retained. Releases are served locally inside
`CYI_SANDBOX`; 0.1.8 is acceptance-only metadata using the same production binaries.
No legacy user installation or project was changed. No GitHub workflow was used.

The adapter/agent/configuration data suites cover review conflicts, profiles,
existing destination settings and ownership guards. The complete EN/FR CyDoc reader
is generated and checked locally. Signed offline Setup/portable output stays local.

Per the owner's choice, visual Manager/CyInstaller checks were not performed after
Computer Use denied access to CyCodeManager. **Later**, visual release notes, and
graphical relaunch/rollback presentation remain unverified. There is no claim of
Linux/macOS packages, online updates against a published 0.1.7, or Windows signature
reputation. The public online channel only becomes usable after the full signed
release is separately published. The isolated engine campaign can be rerun with:

```text
python -B app/scripts/verify_cyinstaller.py --engine <engine>/cyinstall.exe --payload <complete-flat-payload> --signing-key <private-directory>/publisher.key --work <new-private-test-directory>
```

This command deliberately installs/updates the production binaries in a sandbox;
it is opt-in, not part of the routine source verifier. The fixture remains for
optional GUI QA; uninstall it through its own installed engine when finished.

## Linux x64 delivery {#linux}

Source package **0.1.8** adds Linux x64 delivery. The native Core and CyMCPSDK
server use no Python host. The `CyCodeCore` lifecycle launcher, agent registration
and one-time legacy SQLite migration require system Python **3.11 or newer**.
The CyUI Manager remains Windows-only. Linux has an offline graphical CyInstaller
`.run` and terminal controls; this does not port Manager to Linux.

On Ubuntu 24.04 x64, install required `python3`, `libcurl4t64` and `libstdc++6`.
The installer checks those prerequisites. Its optional **system clangd** choice
uses the distribution package manager, with an explicit privilege prompt when
necessary. clangd is needed for compiler-backed C++ services, not native document
or indexed text operations. No clangd download is disguised as a private install.
The default choice is off; use `sudo apt install clangd` when desired.

```sh
chmod +x CyCodeCore-0.1.8-linux-x64-setup.run
./CyCodeCore-0.1.8-linux-x64-setup.run
# Headless, per-user installation in a new empty directory:
./CyCodeCore-0.1.8-linux-x64-setup.run --silent --dir "$HOME/.local/opt/CyCodeCore-CyInstaller"
"$HOME/.local/opt/CyCodeCore-CyInstaller/CyCodeCore" --version
```

The portable ZIP is unmanaged: preserve Unix executable modes when extracting.
It contains `cycode_cli`, `CyCodeCore`, pinned ripgrep, licences, helpers and the
complete offline EN/FR reader. It contains no Windows Python runtime or Manager.
`CyCodeCore` verifies its inventory/native initialization before confirming update
health. With no arguments it checks updates automatically; `--check-updates`
checks manually and `--update` opens CyInstaller in a graphical session.
Headless recovery returns code 103 and explains how to roll back instead of
claiming a window opened. Configurations follow `XDG_CONFIG_HOME`, management data
`XDG_DATA_HOME`; defaults are `~/.config` and `~/.local/share`.

```sh
cd "$HOME/.local/opt/CyCodeCore-CyInstaller"
./_cyinstall/cyinstall check
./_cyinstall/cyinstall update --download-only
# Close Core clients before applying or rolling back:
./_cyinstall/cyinstall update --apply
./CyCodeCore --version
./_cyinstall/cyinstall rollback --yes
./_cyinstall/cyinstall uninstall --yes
```

Normal uninstall preserves configuration/data. Do not use `--clean` without
reviewing its deletion categories. Agent clients launch `cycode_cli` directly;
register with `python3 -B app/scripts/install_core_agents.py --home . --workspace
<project> --skill-home <client-skills> --enable`. Configuration writes retain their
ownership/conflict guards. System/venv Python symlinks are allowed only as the
read-only compatibility interpreter argument.

Generate the offline reader first, then author Linux assets from a clean exact
source checkout on Linux x64. The production private signing key stays on the
publisher host, outside the VM and all payloads:

```text
python3 -B app/scripts/build_documentation.py
python3 -B app/scripts/package_core_linux.py --revision <source-SHA> --version 0.1.8 --executable <build>/cycode_cli --ripgrep <verified>/rg --ripgrep-archive <pinned-ripgrep.tar.gz> --ripgrep-license-dir <verified-licences> --documentation app/Documentation --cyinstaller <Linux-engine>/cyinstall --output <new-output>
cyinstall release-manifest --manifest .cyinstaller/cyinstaller.json --changelog .cyinstaller/CHANGELOG.md --version 0.1.8 --assets <output> --out <output>/update.json
cyinstall sign <output>/update.json --key <private-directory>/publisher.key
```

Authoring produces unsigned release metadata, never uploads anything and never
builds/runs Core. Complete signing and SHA256SUMS before distribution. A combined
public release must include all intended Windows/Linux assets and use the same
manifest/key; do not publish an incomplete platform update. Local signed-release
fixtures validate updates without GitHub Actions or a public release.

Native CLI/MCP and compiler acceptance passed in two isolated Ubuntu **24.04.5
x86_64** VMs. Both images are the same Ubuntu version, not two distributions.
Installer acceptance is recorded separately in the Linux validation report.
macOS, ARM64 and other Linux distribution versions remain untested. A build on
Ubuntu 24.04 does not promise compatibility with older glibc/libstdc++ releases.

### Linux acceptance, 2026-11-27 {#linux-validation}

Both isolated Ubuntu 24.04.5 x64 VMs pass **17 CLI/MCP checks**, **14 access-profile
checks**, **5 transport/migration checks**, **8 compiler Apply/Undo workflows**,
and **56 data tests**. Each also passes **31 installer checks**: real silent `.run`,
full French graphical wizard, maintenance/update windows, installed native MCP,
signed update/download, tamper rejection, offline cache/error handling, startup
confirmation, failed-start rollback, XDG/data/dependency preservation, online
bootstrap through local signed release fixtures, and normal uninstall.
The fixture 0.1.9 is metadata-only and must never be published as a product release.
The original VMs/projects are preserved; validation uses linked private clones.

The detailed source record is `app/Docs/Benchmarks/linux-delivery-20261127.json`.
UI capture uses the real Linux CyInstaller under Xvfb/X11; physical desktop,
Wayland, manual keyboard QA and missing-package elevation prompts remain untested.
clangd 18.1.3 was installed explicitly in the test VMs. Inline variable and swap-if
were not offered for this fixture; the other eight required compiler actions pass.
No public GitHub release or GitHub Actions workflow was used.

To repeat this explicitly inside an isolated Linux VM with the signed 0.1.8 files
and the private metadata-only 0.1.9 fixture available as sibling release folders:

```text
python3 -B app/scripts/verify_cyinstaller_linux.py --releases <signed-release-folders> --work <new-private-directory> --gui
```
