---
id: core-installation
title: Install CyCodeCore
description: Choose a complete package, install prerequisites and connect an existing project.
section: Start here
parent: overview
order: 5
revision: 14
kind: guide
previous: overview#getting-started
next: quickstart#first-work
---

## Choose a complete distribution {#distribution}

Use the package supplied for your platform. Package versions, the native engine
contract (`cycode_cli --version`) and the CyDoc reader version are independent.
This release supplies distribution 0.1.9; the native API contract remains 0.2.3.
README download links identify the publicly supplied version.

| Platform | Entry point | Dependencies |
| --- | --- | --- |
| Windows x64 | Per-user Setup, then CyCodeCore Manager | Package includes its MSVC runtime, ripgrep and Python stdlib for management. Native MCP does not use Python. |
| Linux x64 | Offline `.run` or local `.deb`, then `CyCodeCore` or `cycode_cli` | Python 3.11+ for management helpers, libcurl and libstdc++; see [Ubuntu installation](doc:cyinstaller#linux). |
| Portable ZIP | Extract the whole archive | Keep executables, `app/`, tools, notices and offline help together. Preserve Unix executable bits on Linux. |

Current Linux evidence covers Ubuntu 24.04 x64. Manager remains Windows-only.
Compilers, clangd, debugger adapters and VCS clients are separate tools. A missing
clangd does not prevent indexed text search, but prevents its C++ semantic services.

```steps
{"items":[{"title":"Install into a new directory","body":"Use the offline Setup or `.run`. When migrating an older installation, select a new empty folder.","result":"The native executable, helper files and complete offline Documentation folder are present.","troubleshooting":"Do not ignore a file-replacement error. Close clients using the target installation, or use an empty sibling folder. See [installation troubleshooting](doc:troubleshooting#installation)."},{"title":"Check Core","body":"Run `cycode_cli --version` using its installed path. On Linux, `CyCodeCore --version` also validates the lifecycle wrapper.","result":"The native version is printed without an IDE window.","troubleshooting":"Restore the complete package if a runtime or tool is missing."},{"title":"Try a read-only query","body":"Follow [the first indexed search](doc:quickstart#first-work) before enabling compiler-backed workflows.","result":"A real project query returns its result and index state.","troubleshooting":"Use the returned error code instead of treating missing tools as no matches."}]}
```

### Older packages {#history}

Old CyCode 0.2.x desktop packages predate the Core/IDE separation. Older Core
Inno/portable installations also predate CyInstaller. They are not interchangeable
with the new managed release format. Keep their data and use [the migration guide](doc:cyinstaller#migration).

## Register an existing project {#connect}

On Windows, open **Manager → Agents and skills**, choose the client, project/user
scope, existing project and access profile, then preview the changes. Reload that
client after applying them. Core Setup does not register a personal project for you.
See [client connections](doc:core-agents#connect) for native CLI alternatives.

## Reconnect after an update {#versioned-installation}

Let the installer finish and close clients using the old payload normally. Review
**Update managed connections** in Manager, or update your manually maintained
executable path. An open MCP process remains the old process until its client
reconnects. Preserve locally edited/unowned configuration entries rather than
forcing a replacement.

## Check and install updates {#updates}

Managed copies use CyInstaller. Read the release notes, download and choose when
to apply. New -portable.zip archives include an autonomous CyInstaller engine. Their
settings stay in UserData/ and updates target only that copy. See [the update lifecycle](doc:cyinstaller#updates).

## Distribute an integration {#package}

Keep the entire `Documentation/` export with its `DocData/` and separate `DocAI.md`.
Node and the authoring workspace are generation tools, not reader dependencies.
An integrator supplies installed toolchains and a compatible runtime, preserves
third-party notices and documents its actual platform scope. Use [native embedding](doc:native-core#build)
for C++ components; package maintenance instructions remain outside this user manual.
