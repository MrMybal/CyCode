---
id: overview
title: CyCodeCore
description: Understand the native Core, install it and choose a first task.
section: Start here
order: 0
revision: 5
kind: guide
previous:
next: core-installation#distribution
---

CyCodeCore is the native code engine shared by applications and AI clients. It reads
and indexes project files, connects real language/build/debug tools and prepares
guarded document changes. It has a CLI and MCP service; it does not contain an IDE
window, chat or language model.

## Start here {#getting-started}

- **First use:** [install Core](doc:core-installation#distribution), then [search a small project](doc:quickstart#first-work).
- **Connect an AI client:** [configure an existing project](doc:core-agents#connect), choose its access profile and reload the client.
- **Use the native APIs:** follow [CLI/MCP](doc:native-automation#connect) and the [public operation reference](doc:api-links#contract).
- **Use an editor window:** see [CyCodeIDE and CyCodeReader](doc:host-workflows#choose). Their interface guides are kept in a separate branch of this manual.

## Platforms and tools {#platforms}

Core uses C++20 and needs no CyUI, SDL, OpenGL or GPU model. The Windows package
includes its runtime and Manager. Linux x64 has a native Core and `.run` installer;
the graphical Manager remains Windows-only. Current Linux validation covers Ubuntu
24.04 x64, not every distribution. macOS/ARM64 delivery remains outside that scope.

Compiler-backed C++ navigation needs clangd and real compiler commands. Compilers,
debug adapters and revision-control clients are separate tools. Indexed text search
can work before compiler analysis is ready. See [capabilities and limits](doc:limits#limits).

## Licence {#licensing}

CyCodeCore is GPL-3.0-only. Included libraries keep their own licences; see
[licences](doc:licences#licence). A local unsigned executable and a signed update
manifest describe different properties of a distribution.

## Choose a workflow {#task-guides}

- [Understand the components](doc:tour#interface).
- [Search, prepare analysis and review an edit](doc:core-agents#index).
- [Resume a large-project traversal](doc:analysis-progress#persistence).
- [Read large text and manage transactions](doc:large-projects#storage).
- [Install a dependency or reconnect a client](doc:core-manager#dependencies).
- [Resolve a concrete problem](doc:troubleshooting#start).
- [Use navigation, search and personal notes in this reader](doc:reader#navigate).
