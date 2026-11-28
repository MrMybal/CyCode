---
id: core-quality
title: C++ inspections and guarded actions
description: Use real compiler diagnostics and review native edit plans.
section: Core workflows
parent: native-core
order: 40
revision: 4
kind: guide
---

## Shared atomic publication {#atomic}

`CyCode::Files` owns `AtomicFile.h` and one native byte writer. Text documents,
CMake metadata, MSBuild metadata and private endpoint descriptors call this owner.
Temporary names are independent siblings, created exclusively. Writes are flushed
before publication and an owned temporary is cleaned on ordinary failure. Windows
partial ReplaceFile failures retain the remaining replacement bytes.

Callers choose exclusive creation, replacement preserving metadata, or replacement
of the newly protected file. Endpoint permissions are supplied and verified before
credential bytes are written: a protected user/LocalSystem DACL on Windows, owner
0600 on POSIX. Text retains read-only and disk-baseline checks. Generated metadata
has a 32 MiB bound and an unchanged-content fast path; MSBuild retains its bounded
retry for transient Windows sharing failures. Validation is repeated immediately
before publication; it is not an OS-level compare-and-swap. Source API 1 and both
existing plugin ABIs remain compatible. No UI dependency is introduced.

## MSBuild ownership {#msbuild}

Project selection, artifact metadata and compilation-index preparation have
separate helpers. Control flow is formatted for review instead of chained across
hundreds of characters. Cyclic or excessively nested solution folders are refused.
Evaluation continues to use actual Visual Studio MSBuild metadata, including
includes, definitions, language mode and exception handling. Existing explicit
project-selection and size bounds remain; preparing one profile does not certify
every configuration or every project in a solution.

## C++ inspections {#inspections}

`analysis_inspect` / native `analysis.inspect` uses an installed clang-tidy and one
saved translation unit with exactly one entry in an actual workspace
`compile_commands.json`. Read the current document first:

```json
{"path":"Source/Example.cpp","expectedRevision":7,"compilationDatabase":"build/compile_commands.json","profile":"recommended","timeoutSeconds":180}
```

The official CyMCPSDK runtime owns jobs and permissions. controlled profiles require `process.execute`; no workspace write permission is needed. A missing tool reports
BackendUnavailable. `recommended` enables Clang Static Analyzer, bugprone,
performance and portability checks. `security`, `modernize`, `performance` and
`portability` are also available. No guessed compiler flags, `-fix`, arbitrary
argument list or source rewriting is supplied by this operation. The selected
project's compiler/configuration inputs remain trusted executable tooling inputs.

Dirty/conflicting live documents are refused. Document identity/revision,
workspace observations, saved source and database bytes guard the result. A
changed observation returns `status: stale`. Compiler coordinates are one-based
UTF-8 byte columns (`byteColumn`), not editor UTF-16 positions. The result contains
bounded actual diagnostics, output and process/cancellation status. Use the
existing build status/output/cancel operations for its native process owner.
Each request analyses one translation unit and included headers; agents can
iterate an explicit scope without claiming whole-project completeness.

## Guarded C++ transformations {#refactoring}

Existing code-action listing/preparation now supports clangd's ExtractFunction,
ExtractVariable, InlineVariable, ExpandMacro, ExpandDeducedType, DefineInline,
DefineOutline, RemoveUsingNamespace, ScopifyEnum and SwapIfBranches when the server
actually offers them. These are a fixed allowlist, not arbitrary command execution. Availability depends on the installed clangd, source context and selection. An allowlisted name does not by itself mean the backend offers it.

The server computes an edit; its `workspace/applyEdit` is always refused. One
captured edit is validated by the existing native preview/Apply/Undo transaction.
Source URI, range, document revision, workspace and backend/session guards remain.
No source is saved automatically. Unsupported file operations remain refused.
An interrupted command preview requires restarting the language backend before
another command preview, preventing an uncorrelated late edit from being reused.

## Read performance observations {#benchmarks}

Use returned per-operation timings and result counts in their actual context. A warm text index, a compiler request and a full project traversal measure different work. Compare the same project, configuration, scope and lifecycle before interpreting a time or memory difference. No general Rider/CLion equivalence follows from a quick response.

## Check a diagnostic result {#validation}

Read the native status, error, selected configuration and actual diagnostics. A stale result needs current source/context before another inspection or edit. An operation finishing is distinct from a successful external process. Preserve UTF-8 byte columns from compiler reports; editor/LSP positions use their documented coordinates.

## Use the IDE view {#ide}

In CyCodeIDE, **View → Analysis and inspections → C++ inspections**, select a saved C++ source,
its real compilation database and one of the five native profiles. The configured
database can be copied from the existing project build configuration. An empty
tool field uses Core discovery; missing tools are reported. Run and cancel the
inspection explicitly. Results show stale/truncated state, diagnostics and native
output. Locations use one-based UTF-8 byte columns; they are not zero-based LSP
UTF-16 positions. Inspection does not apply fixes or save the source.



## Limits {#limits}

The available action depends on the configured compiler/tool version and source selection. Native guards, supported file-operation types and per-operation bounds still apply. A host panel is separate from Core service availability. Do not infer unrestricted Blueprint refactors, remote debugging or whole-IDE parity from one offered compiler action.
