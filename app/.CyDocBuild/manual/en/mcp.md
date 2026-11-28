---
id: mcp
title: Choose an MCP connection
description: Select stdio, local HTTP or an existing native service.
section: Core workflows
order: 260
parent: core-agents
revision: 9
kind: guide
previous: core-agents#connect
next: native-automation#connect
---

## Connect {#connection}

A stdio client launches the installed `cycode_cli --sdk … mcp` for an existing
project. An HTTP client connects to the real local `/mcp` URL of a running service.
Free is the default; Protected/Token only require the matching token. The public
`/.well-known/cymcp` announcement reports the path and token requirement without
exposing credentials or tools. See [native connection and discovery](doc:native-automation#connect).

Use [Manager](doc:core-manager#agents) for reviewed Windows configurations or the
[agent configuration guide](doc:core-agents#configuration) for native alternatives.
Client trust/loading is separate from writing its configuration.

## Operations and results {#operations}

The compact gateway exposes five discovery/resource tools. Discover and describe
one canonical operation, then call it with `cy_tools_call`. Parameters are validated;
large results may be chunked and mutations may need job tracking. Read the actual
job/result, not only transport success. [The public reference](doc:api-links#contract)
contains all schemas. Legacy catalogue/envelope modes remain documented in
[native automation](doc:native-automation#operations).

## Shared headless Core {#headless}

An attached native/HTTP connection shares the existing Engine's live documents,
revisions and Undo/Redo. A separate process is a different owner. Ending an MCP
task does not save/discard a host editor's buffers. Core adds no chat or language
model; the client owns its assistant. See [native ownership](doc:native-core#ownership).
