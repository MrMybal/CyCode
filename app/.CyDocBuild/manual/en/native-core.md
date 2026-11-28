---
id: native-core
title: Integrate the native Core
description: Choose native components and keep a single owner for documents and services.
section: Core workflows
order: 1
revision: 21
kind: guide
previous: native-automation#connect
next: analysis-progress#scope
---

## Choose a delivery {#current-status}

The native engine contract is 0.2.3; standalone package versions are separate.
Use [installation](doc:core-installation#distribution) for a full package and
[CLI/MCP](doc:native-automation#connect) for a headless client. An installed process
does not change version until its client reconnects after an update.

## Optional paged storage {#paged-text}

`CyCode::PagedText` provides immutable pieces, sparse line/UTF-16 addressing and
streamed publication. Include `cycode/paged/LargeText.h`. It builds with Files,
JSON and the digest implementation, without Engine, language workers or UI.
It supplies storage, not a graphical editor or an LSP overlay. Reader/IDE adapters
remain responsible for their view, revisions, Undo and save interactions.
See [large text ownership](doc:large-projects#storage).

## Keep one service owner {#ownership}

Core owns native documents, revisions, project index, validation, transactions and
Undo/Redo. CyCodeIDE owns its UI; CyCodeReader uses TextSession/TextBridge without
starting project analysis. The project and text plugin profiles are distinct.

An embedded project host can read `cycode::Bridge::serviceStatus()` from
`cycode/Bridge.h` (`CyCode::Core`). A text host can read
`cycode::text::SessionBridge::serviceStatus()` from `cycode/text/SessionBridge.h`
(`CyCode::TextBridge`). Keep that bridge alive during calls. These accessors read
the existing service; they do not create a second Engine, socket or worker.

```diagram
{"type":"flow","title":"One native owner","description":"Applications and automation share native document and project services rather than maintaining independent editor models.","nodes":[{"id":"host","label":"Application or MCP client","x":0,"y":0},{"id":"core","label":"Native Core owner","x":300,"y":0},{"id":"tools","label":"Configured tools and project files","x":600,"y":0}],"edges":[{"from":"host","to":"core","label":"Validated calls"},{"from":"core","to":"tools","label":"Actual context"}]}
```

## Build without graphics {#build}

```sh
python app/scripts/fetch_dependencies.py --core-only
cmake -S . -B runtime/core -DBUILD_TESTING=OFF
cmake --build runtime/core --config Release --target cycode_cli
```

Core requires C++20 and its pinned dependencies, without Reader, SDL, ImGui,
CyUI, OpenGL or Tree-sitter. Use `CyCode::Core` for a project Engine. Smaller hosts
select components such as Documents, TextSession, TextBridge, Process, Transport,
Protocol, Files or Snippets through `CYCODE_COMPONENTS`; dependencies resolve
automatically. Source API 1 is a source contract, not a stable C++ binary ABI.
Ordinary production builds do not run applications or native tests.

## Persistent service contract {#contract}

```text
cycode_cli --disable-plugins "<project>" --stdio
```

The native `cycode-core/1` transport accepts one request object per line with an
`id`, `method` and object `params`. Responses preserve the ID and return a result
or structured error. For example, with a file that exists in that workspace:

```json
{"id":"read-1","method":"documents.read","params":{"path":"Source/main.cpp"}}
```

Keep one Engine alive across requests and join callers before destruction.
The installed native SDK adapter exposes the same owner through
[CyMCPSDK CLI/MCP](doc:native-automation#connect). Its jobs, resources, policy and
identities are not another document model. Private native endpoint descriptors
are credentials: preserve their ownership and do not publish them.

## Interpret service status {#validation}

Service readiness, installed backend, compiler initialization, current-file
observations and whole-project semantic coverage are different states. Read the
reported capabilities/errors; a file inventory is not a compiler certificate.
Check an actual read and the feature you intend to use in the selected context.
See [troubleshooting](doc:troubleshooting#start).

## Continue on large projects {#large-projects}

Use indexed search early, then prepare only the necessary compiler context.
Compilation-database traversal is batched and can save metadata for restart.
The UI/agent can work before a full source pass finishes. Keep unknown/error and
historical rows explicit; see [persistent progress](doc:analysis-progress#persistence).

## Missing executable or antivirus alert {#antivirus}

A removed executable leaves an incomplete package. Retain the package version,
exact detection and affected path, stop using the damaged copy and obtain a
reviewed complete package through its normal distribution. A signed update
manifest verifies its publisher/content; it is not Windows Authenticode or an
antivirus guarantee. See [installation troubleshooting](doc:troubleshooting#installation).

## Integration limits {#limits}

Backend-dependent language/debug/VCS features require real tools and project
configuration. The standalone text profile does not acquire project semantics
from linking. UI acceptance, every Unreal configuration and platform compatibility
outside the documented delivery scope remain separate concerns. See [limits](doc:limits#limits).
