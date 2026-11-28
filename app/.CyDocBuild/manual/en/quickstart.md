---
id: quickstart
title: Search your first project
description: Run a read-only indexed search and recognize the result.
section: Start here
order: 10
parent: overview
revision: 3
kind: guide
previous: core-installation#distribution
next: core-agents#connect
---

## Search an existing project {#first-work}

**Goal:** find a known name through Core's index. You need a complete Core package
and a small existing project. This walkthrough does not change project source files.
Run the commands from the installation directory; use `./cycode_cli` on Linux
and `.\cycode_cli.exe` in Windows PowerShell.

```steps
{"items":[{"title":"Check the executable","body":"Run `cycode_cli --version` using its full path or the platform spelling above.","result":"The native engine prints its version. Its historical contract version is independent of the package and documentation versions.","troubleshooting":"If the command is missing, restore the full package. See [installation problems](doc:troubleshooting#installation)."},{"title":"Choose a project and query","body":"Select an existing project root and create `query.json` in a separate working directory. Use the JSON example below with a name known to occur in that project.","result":"The query has a literal `query` value and selects `engine: index`.","troubleshooting":"A project root is an existing directory, not the query file or a generated build-output folder."},{"title":"Invoke the search","body":"Run the command below, replacing each angle-bracket path with a real path.","result":"The CLI returns JSON containing the matches and the index status. The first request may warm the index.","troubleshooting":"For an index/backend error, inspect the returned code and use [index troubleshooting](doc:troubleshooting#index). Do not interpret a failed request as zero matches."}]}
```

```json
{"query":"answer","engine":"index","waitMs":20000}
```

```text
cycode_cli --sdk --workspace "<project-root>" --data-dir "<private-state-directory>" invoke search_text --params-file "<working-directory>/query.json"
```

The state directory stores SDK jobs and private state. It is separate from the
query and project sources. clangd is not needed for this text search. A name that
does not occur can legitimately return zero matches; it should still return a
successful index/result status.

Continue with [connecting an AI client](doc:core-agents#connect) or [native CLI/MCP](doc:native-automation#connect).
For a graphical project tree, use [the host application guides](doc:host-workflows#choose).

## End the session {#close}

A one-shot CLI invocation exits after its response. A persistent service remains
owned by its caller; close/reload that client to end it normally. Shared live
buffers, transaction Undo and saving are separate actions. Do not assume that
closing a client saves or discards an editor's unsaved work.
