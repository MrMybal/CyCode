---
id: limits
title: Capabilities and limits
description: Separate native services, external tools, host interfaces and semantic coverage.
section: Start here
order: 50
parent: overview
revision: 4
kind: guide
previous: overview
next: troubleshooting#start
---

## Scope {#limits}

Core supplies native documents, indexing, guarded transactions and project services.
Compiler language servers, DAP adapters and VCS tools decide which configured
operations can run. Linking or advertising a service does not install its backend.
Complete Rider/CLion/Visual Studio parity and exhaustive Unreal semantics are not
established. Blueprint assets, inactive configurations and macro-created names
need their own supported interpretation.

Ordinary document/LSP buffers and native paged UTF-8 storage are different profiles.
Paged saving publishes the complete owned document, not a visible fragment.
A paged storage component does not imply a live LSP overlay or a finished virtual
editor adapter. Native plugins execute trusted code; unrestricted isolation is not
provided. Shader compilation is separate from a GPU preview, and host test/debug
panels do not establish every framework or remote workflow.

Service readiness, backend initialization, current diagnostics and whole-project
coverage remain distinct. Restored checkpoints are historical until reanalysed.
See [progress](doc:analysis-progress#persistence) and [native ownership](doc:native-core#ownership).
Windows x64 and a scoped Ubuntu 24.04 x64 delivery have local evidence. Other Linux
distributions, older runtime ABIs, macOS and ARM64 require separate validation.
The graphical Manager remains Windows-only.

## English and French {#translations}

Both editions contain the same pages and explicit anchors. API identifiers,
keywords and filenames retain their literal spelling. The language selector keeps
the same topic; it is separate from project source-language support.

## Reader scope {#reader}

The complete generated folder opens offline without a server. Search stays local
to the manual. Images and static diagrams enlarge in the window; Escape closes
them. Browser storage governs notes and reading positions. No live graph, video,
3D engine or online service is needed by this manual. External links need a connection.
