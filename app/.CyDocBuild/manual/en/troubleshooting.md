---
id: troubleshooting
title: Troubleshoot a Core session
description: Start from the symptom, check its owner and recognize recovery.
section: Start here
order: 40
kind: guide
parent: overview
previous: quickstart#first-work
next:
revision: 1
---

## Choose the symptom {#start}

| Symptom | Start here |
| --- | --- |
| Executable missing, runtime error or Setup cannot replace a file | [Installation](doc:troubleshooting#installation) |
| MCP unavailable or access denied | [Client connection](doc:troubleshooting#connection) |
| Search fails or the index is not ready | [Project index](doc:troubleshooting#index) |
| Text search works, but definition/rename does not | [Compiler tools](doc:troubleshooting#compiler) |
| Revision conflict or interrupted job | [Live state](doc:troubleshooting#state) |
| Update cannot be found or applied | [Managed updates](doc:troubleshooting#updates) |
| Local manual is blank or a media is missing | [Offline reader](doc:troubleshooting#reader) |

## Installation fails {#installation}

Check the complete package and its platform first. Close clients using the target
installation normally. For migration, choose a new empty directory; do not skip a
failed file replacement. A Linux ZIP must be fully extracted with executable modes.
If a protection product removed a file, retain the exact detection and package
version and restore a reviewed complete package through its normal distribution.
**Success:** the installed `cycode_cli --version` exits normally.

## MCP cannot connect or an operation is denied {#connection}

Check the configured executable/project path, then reload the client. Five compact
gateway tools are expected; the full business catalogue is discovered on demand.
For HTTP, use the actual loopback `/mcp` address and the active [access profile](doc:native-automation#access-profiles).
Free/Local controlled need no token; Protected/Token only do. Protected may also
deny an operation outside its assigned permissions. Client-side trust rules are
separate from Core's profile. **Success:** a real `documents_read` returns a file
from the selected project. Do not share tokens or private descriptors in a report.

## Search or index is not ready {#index}

Inspect `index_status`, the query's index details and its error. Check that the
project exists and packaged ripgrep is present. Let initial preparation finish or
request `index_prepare`; follow its actual progress. Retain pagination cursors only
while their generation/revision remains current. **Success:** an indexed query
returns a successful result for a known name. `ready` does not mean every C++
symbol is compiler-indexed. See [analysis progress](doc:analysis-progress#scope).

## Compiler navigation is unavailable {#compiler}

Check `language_status` for clangd's executable and server state. Install/select
clangd in Windows Manager, or install the system package on Linux. Configure the
project's actual `compile_commands.json` and generated headers. Text indexing,
colouring, server initialization and diagnostics are distinct states.
**Success:** a prepared source returns actual compiler symbols/diagnostics and
navigation for the selected configuration. A missing backend is not an empty result.

## Live state changed or a job stopped {#state}

`RevisionConflict` requires reading the current document/state and preparing a new
plan. Inspect an issued mutation job with `core_job_get` before retrying after a
lost reply. Interrupted mutations are not automatically replayed. `changes_apply`
and Undo concern live buffers; saving is explicit. **Success:** a reviewed plan
matches the current revision and reports its actual commit/result. See [transaction rules](doc:api-links#transactions).

## Updates are unavailable {#updates}

Check whether the copy is managed by CyInstaller and whether the release is
accessible for its product/platform. A portable ZIP is not a managed installation.
An offline error is not “up to date”; cached metadata remains marked offline.
Save work and close clients before applying or rolling back. **Success:** installed
version/inventory and healthy startup match the selected update. See [CyInstaller](doc:cyinstaller#updates).

## The offline reader is blank {#reader}

Open `Documentation.html` from the extracted installed folder. Keep its complete
`DocData/` beside it, including scripts, styles, media and module resources.
No server, CDN or Node is needed to read. Reopen the entry file after restoring the
complete folder. **Success:** navigation, English/French and a local image open.
For notes/bookmarks, use the same browser/manual; export a personal copy from
**My space** when storage is unavailable.

## Ask for help {#support}

Keep the package/engine version, selected platform, operation, exact error code
and small reproduction. Redact tokens, project contents and personal paths from
shared logs/screenshots. Page feedback is local reader data, not a support ticket.
