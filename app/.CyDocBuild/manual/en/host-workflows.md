---
id: host-workflows
title: CyCodeIDE and CyCodeReader
description: Identify which desktop application owns the interface described by a guide.
section: Host applications
order: 200
kind: guide
previous: overview
next: editing#documents
revision: 1
---

## Choose the application {#choose}

| Component | What it provides |
| --- | --- |
| CyCodeCore | Native libraries, CLI/MCP, documents, index and project services. No editor window. |
| CyCodeIDE | Desktop editor, project panels, commands and adapters to Core services. |
| CyCodeReader | Standalone text/code editor and Core text session; project analysis is not implied. |
| CyCodeCore Manager | Windows companion for agent configuration, dependencies and CyInstaller updates. |

The retained interface guides describe CyCodeIDE or the historical CyCode desktop
application. Their stable addresses also serve contextual host help. A panel/menu
in these guides is not a command built into the headless Core, nor a guarantee that
every host exposes the same feature. Consult that application's own manual for its
current release and graphical platform availability.

Start with [editing](doc:editing#documents), [search](doc:search#find),
[projects](doc:projects#projects) or [extensions](doc:plugins#extensions).
For a direct Core task, return to [the native quickstart](doc:quickstart#first-work).
