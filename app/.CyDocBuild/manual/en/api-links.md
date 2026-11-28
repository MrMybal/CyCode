---
id: api-links
title: Public SDK and MCP reference
description: Find operation signatures, schemas and shared editing rules.
section: Public API reference
order: 60
parent: native-core
revision: 5
---




## Operation contract {#contract}

The following service subpages list the actual operations declared by CyCode. Each operation documents its identifier, parameters and input/output schemas. These identifiers are not direct C++ function names. Invoke the canonical name through CyMCPSDK `cy_tools_call`, or use `op_<id>` in legacy code/full; native plugins use their advertised host methods.

Optional parameters are marked `?`. `expectedRevision` must come from a fresh document read; issued preview/session/plan IDs must come from the corresponding native request. Do not manufacture these values or reuse them after changing their source context.

For a file that exists in your workspace, pass this argument object to `cy_tools_call`:

```json
{"name":"documents_read","arguments":{"path":"Source/main.cpp"}}
```

Read its actual returned revision before a later `documents_replace` call. The [document operation](doc:operation-documents-read-documents-read#signature) shows the complete result schema. Tables and schemas describe canonical arguments. Legacy code/full uses `op_<id>` with a `parameters` wrapper; see [native automation](doc:native-automation#operations). This is not a complete transport envelope.

## Review, apply and save {#transactions}

1. Inspect the current document, repository or process state.
2. Request a preview/plan when the operation provides one.
3. Apply with the returned identity and guards, after any required confirmations.
4. Inspect the actual result. Save live document changes explicitly.

```diagram
{"type":"flow","title":"Document transaction","description":"Reading and review precede a live-buffer transaction. Saving is a separate explicit action.","nodes":[{"id":"read","label":"Read + revision","x":0,"y":0},{"id":"preview","label":"Review preview","x":220,"y":0},{"id":"apply","label":"Apply in memory","x":440,"y":0},{"id":"save","label":"Save to disk","x":660,"y":0}],"edges":[{"from":"read","to":"preview"},{"from":"preview","to":"apply"},{"from":"apply","to":"save"}]}
```

`changes_undo` concerns supported native editor transactions; Git commits, process execution and debugger memory changes are different operations. A successful transport/job status does not guarantee a zero process exit code. See [MCP connection](doc:mcp#operations) and [plugin ABI](doc:plugin-api#contract).
