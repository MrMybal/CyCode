---
id: cyinstaller
title: Install and update with CyInstaller
section: Installation and updates
parent: core-installation
order: 10
revision: 7
description: Migrate safely, check verified updates and recover a managed installation.
kind: guide
previous: core-installation#distribution
next: troubleshooting#updates
---


## Managed installation {#contract}

CyCodeCore **0.1.9** uses CyInstaller **0.1.0** at revision
`410d520f2f7298f61f8046b27d1e7ce0f338a37a`. Permanent ID:
`mrmybal.cycodecore`. The native API contract remains 0.2.3. The engine owns
release selection, verified downloads, replacement, relaunch and rollback.

The explicit **GitHub mode** trusts the configured repository over HTTPS and
checks SHA-256. It uses no publisher signing key and provides no Authenticode
signature. No GitHub token is embedded. Private releases would require public
assets for unauthenticated online updates; offline packages remain usable.

## Migrate an older copy {#migration}

1. Keep the previous installation and its data.
2. Run the complete offline Setup in a **new empty directory**. Occupied legacy directories are refused.
3. On Windows, open Manager → Agents and skills → Previous installation, preview migration, then apply reviewed owned settings. Destination settings and locally edited entries are preserved.
4. Reconnect clients and verify a real query before retiring the old copy.

An installation that already adopted **Ed25519 or root authority refuses a
GitHub-mode update**. Keep its trust state intact: use the separate manual
installation above, then review/rebind connections and settings. Do not replace
its receipt, delete its trust information or force an ordinary update.

New installed roots are `%LOCALAPPDATA%/Programs/CyCodeCore`
and `~/.local/opt/CyCodeCore`. Installed Manager state retains its
existing AppData/XDG location. Normal uninstall keeps data and configuration.

## Choose an installation directory {#install-directory}

The final folder is **CyCodeCore**. Its usual parent stays unchanged, and Setup
lets you choose another permitted location: Program Files is not mandatory.
Machine Windows installs propose `%PROGRAMFILES%/CyCodeCore`; the Debian package
retains its package-owned `/opt/mrmybal.cycodecore` location.

Already-managed copies keep their actual directory, including an older suffixed
one. This correction does not move them, change their data or reset their trust.
Continue updating with their own engine. Never rename an installed folder or
edit receipts/registry paths to simulate relocation.

If the normal destination is occupied, close clients, back up configuration and
data outside both program folders, verify the backup, then run the old
installation's verified uninstaller before Setup. Preserve remaining user files
outside the target and confirm it is available; do not delete unidentified files
or invent a suffixed destination. Install in the normal folder or an explicitly
chosen empty location, restore only application data/settings, and re-register
clients through the Manager's reviewed controls. Do not restore old `_cyinstall`
metadata or stale executable paths. Keep the backup until real operations and
settings have been checked. Existing managed copies do not need relocation.

## Check, download and apply {#updates}

Windows: **Manager → Updates**. Linux: `CyCodeCore --check-updates` or
`CyCodeCore --update` in a graphical session. Startup checks do not install
automatically. **Later** keeps the application open. Read release notes, download,
save work, and close clients normally before applying. A refusing process is
not forcibly killed. Relaunch handles `--cy-updated-from`; healthy initialization
confirms startup, while repeated failures offer rollback. Offline cached results
remain marked as such; a network error is never “up to date”.

Every new **-portable.zip** is autonomous: extract the entire archive and use
Manager, the Linux launcher or `CyInstallerUpdate(.exe)`. Keep `_cyinstall/`.
Settings/logs/cache stay in `UserData/`, user data in `data/`, dependencies in
`dependencies/`; these survive updates and moves. Another portable or installed
copy is not selected. External agent configurations contain executable paths:
after moving a portable, review/rebind those clients before reconnecting.

## Release files and trust {#build}

Download **-setup.exe**, **-setup.run**, **.deb** or **-portable.zip** for your
platform. **-portable-payload.zip** is updater content, not the user archive.
Keep the full reader and licences. Published releases also contain installed
payloads, matching engines, `cyinstaller.json`, `update.json` and
`SHA256SUMS.txt`. GitHub-mode verification is not a cryptographic publisher
signature or an antivirus guarantee.

## Check the result {#validation}

Run the installed version, verify the inventory through its own engine, then try
the required real operation. A download or open window does not prove installation.
See [update troubleshooting](doc:troubleshooting#updates).

## Machine installation data {#machine-data}

A `.deb` or machine-wide Windows installation keeps native jobs, language settings
and agent registration state in the invoking user's data area, rather than writing
inside the program directory. On Linux, this is
`$XDG_DATA_HOME/CyCodeCore/native/` (default `~/.local/share/CyCodeCore/native/`);
on Windows, `%LOCALAPPDATA%/CyCodeCore/native/`. Private dependencies use its
`dependencies/` folder. Manager preferences keep their existing per-installation
location. Explicit job-state paths remain unchanged.

Per-user installations and official portables keep their existing local `data/`,
`agent-state/` and `dependencies/` directories. Normal uninstall preserves user data.

## Linux x64 {#linux}

The supported local build target is **Ubuntu 24.04 x64** (glibc ≥2.38,
libstdc++ ≥13), with Python ≥3.11 for lifecycle/agent helpers and libcurl.
The CLI/MCP server is native; Manager remains Windows-only. Optional system
clangd is installed explicitly through the distribution package manager, not
silently or into PATH by Core.

```sh
chmod +x CyCodeCore-0.1.9-linux-x64-setup.run
./CyCodeCore-0.1.9-linux-x64-setup.run
# Or install the verified local Debian package; no publisher APT repository:
sudo apt install ./CyCodeCore-0.1.9-linux-x64.deb
```

The .deb installs machine-wide; .run defaults to per-user. Debian package updates
download and verify the local .deb before APT installs it with elevation.
Extract portable archives preserving Unix executable permissions.

```sh
./CyCodeCore --version
./_cyinstall/cyinstall check
./_cyinstall/cyinstall update --download-only
# Save work and close clients before applying:
./_cyinstall/cyinstall update --apply
./CyCodeCore --version
./_cyinstall/cyinstall rollback --yes
```

### Linux scope and headless recovery {#linux-validation}

Linux release validation uses existing Ubuntu 24.04 WSL. Other distributions,
older runtimes, ARM64 and macOS are not claimed. Headless recovery returns code
103 with rollback instructions; it does not claim a graphical window opened.
The direct native MCP executable never requires a Python MCP host.
