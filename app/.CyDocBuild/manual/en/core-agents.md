---
id: core-agents
title: Connect and use an AI client
description: Configure a project, choose access and understand indexed/semantic results.
section: Core workflows
parent: overview
order: 15
revision: 10
kind: guide
previous: quickstart#first-work
next: native-automation#connect
---

## Connect a client {#connect}

The client supplies its assistant; Core supplies native tools. Core has no chat or
model provider. A **skill** gives the client guidance; an **MCP connection** starts
or attaches to real tools. Installing one does not prove the other is active.

On Windows, use [Manager → Agents and skills](doc:core-manager#agents): select a
supported client, scope and existing project, review the access profile, preview
changes and apply. Reload the client and inspect its loaded MCP connection.
The project directory defines the workspace; it is not access to every disk folder.

### Native configuration {#configuration}

A client that supports local stdio MCP can start the installed native executable:

```text
cycode_cli --sdk --workspace "<existing-project>" --connection-state "<private-state-root>" --disable-plugins mcp
```

Use the actual executable path and a private writable state root. Native MCP needs
no Python server. Linux can register a Codex project with
`python3 -B app/scripts/install_core_agents.py --home <Core-directory> --workspace
<project> --skill-home <client-skills> --enable`; use the installed helper, not a
second copy of the editor model. Manager's reviewed multi-client profiles remain
Windows-only. Keep client trust policies and pre-existing configurations.

**Free** is the default local profile and allows registered operations without a
token or another SDK confirmation. **Local controlled**, **Token only** and
**Protected** remain selectable. Explicit stored choices survive updates. Review
[access profiles](doc:native-automation#access-profiles) before granting a connection.

## Find an operation {#methods}

Compact mode announces five gateway tools, not hundreds of full descriptions:

| Tool | Purpose |
| --- | --- |
| `cy_tools_search` | Find an operation by its task/name. |
| `cy_tools_describe` | Obtain the selected operation's schema. |
| `cy_tools_call` | Invoke its canonical name with validated arguments. |
| `cy_resources_read` | Read a returned resource or chunk. |
| `cy_resources_grep` | Search registered resource snapshots, not workspace files. |

All 257 canonical operations remain discoverable. The selected backend, project
and profile determine whether a call can execute. Full/legacy catalogue modes
remain compatibility choices; [native automation](doc:native-automation#operations)
explains their different envelopes. The [public reference](doc:api-links#contract)
contains complete parameters, results and related operations.

## Search with the project index {#index}

Use `search_text` with `engine: index` for project text search. The Core owns the
persistent index; this is distinct from an SDK-wide directory scan. For example,
the argument object passed to `cy_tools_call` is:

```json
{"name":"search_text","arguments":{"query":"answer","engine":"index","waitMs":20000}}
```

Check index state and errors, then use `index_read` or document operations for the
needed content. `workspace_files` is paginated: keep the issued generation/revision
and follow `nextOffset`; restart if that snapshot changes. Do not treat truncation,
initial indexing or zero rows after a failure as complete coverage. See [the CLI tutorial](doc:quickstart#first-work).

## Understand job results {#jobs}

A submitted mutation may return an issued job rather than its final domain result.
Use `core_job_get/list/cancel` for the job owned by that connection. Check terminal
state, errors and external process exit codes. Restarted queued/running actions are
marked interrupted, not silently replayed. After a lost reply, inspect the issued
job before resubmitting a mutation.

Large results can use private expiring chunk/resource handles. Read every required
chunk; an expired handle does not rerun its action. Workspace files are persistent
project references, not disposable imported task files. Ending an SDK task does not
save/discard shared editor buffers. [Result handling](doc:native-automation#results)
describes the durable and resource contracts.

## Prepare compiler navigation {#analysis}

Text indexing, server readiness and semantic preparation are different. Inspect
`service_status` and `language_status`; configure an installed clangd with actual
compiler commands/generated headers before interpreting C++ results. Read a live
document and its revision before requesting definitions, references or actions.
Positions use the operation's documented coordinates, usually zero-based UTF-16
for LSP navigation.

For large projects, inventory the active compilation database, prepare batches
and page through `analysis_results`. A resumed checkpoint preserves traversal
metadata, not fresh compiler proof. Historical/unknown/error observations stay
explicit. See [persistent progress](doc:analysis-progress#persistence) and
[paged text](doc:large-projects#agents). No completed traversal certifies every
Unreal configuration, macro-generated name or Blueprint asset.

## Review a refactor {#refactor}

1. Read current live text and revision; request the compiler-backed rename/action.
2. Review all files, annotations and reported coverage in the issued plan.
3. Apply that plan with required annotation confirmations; a changed source scope rejects it.
4. Inspect the transaction result. Apply changes live buffers, not saved source files.
5. Use Undo while its revisions/baselines still match; save explicitly when intended.

No partial semantic coverage is a complete rename guarantee. Unsupported file
operations and ambiguous compiler identities are refused. See [C++ transformations](doc:core-quality#refactoring).

## Resolve an error {#errors}

A `RevisionConflict` needs a fresh read and plan. A `BackendUnavailable` needs its
real tool/configuration repaired. `Cancelled` is an owner's cancellation;
`DeadlineExceeded` describes a timed attempt. A capacity failure requires an
appropriate supported scope, not accepting incomplete data as success.
[Symptom-based troubleshooting](doc:troubleshooting#start) connects these cases
to checks and expected results.

## Shared native history {#history}

`changes_history_status` and `changes_history_prepare` expose guarded process-local
multi-step Undo/Redo on the same Engine. Review and apply the issued replay with
its live identities/revisions and current history head. Commit receipts help
reconcile a lost reply; they are not durable recovery or VCS history. See
[history ownership](doc:large-projects#history).
