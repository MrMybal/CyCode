---
id: tour
title: Understand the components
description: Follow a request from its client to the native Core and project tools.
section: Start here
order: 20
parent: overview
revision: 4
kind: guide
previous: overview#getting-started
next: quickstart#first-work
---

## Component map {#interface}

This is an explanatory diagram, not a screenshot. The CLI, an MCP client and an
embedded application reach native services. The Core owns document revisions,
indexing and guarded transactions; external tools provide compiler/debug services.

```image
{"id":"interface-image","src":"assets/interface-en.svg","alt":"Clients connect to the native Core, which owns documents and index and calls installed tools","controls":"minimal"}
```

```gallery
{"id":"interface-gallery","controls":"minimal","items":[{"type":"image","src":"assets/interface-en.svg","alt":"Native Core component map","description":"Identify clients, native document/index services and external tools."},{"type":"image","src":"assets/app-logo.png","alt":"CyCodeCore logo","description":"The application's logo."}]}
```

CyCodeIDE owns its editor and panels. CyCodeReader uses the standalone text profile;
linking that profile does not start project analysis. Core has no desktop editor,
chat or local inference model. See [host workflows](doc:host-workflows#choose).

## Help and navigation {#help-flow}

Open the installed `app/Documentation/Documentation.html` directly. Desktop help
shortcuts belong to the host: in CyCodeIDE, Ctrl+F1 opens the manual and Shift+F1
opens a contextual topic. F1 depends on that host's keyboard profile.

Use the sidebar tree and breadcrumb to stay oriented. **Previous/Next** follows
the learning path on introductory pages. Ctrl+K searches prose, code and API
operations. Switching English/French keeps the same page and explicit section.
[Reader controls](doc:reader#navigate) also cover notes and diagram enlargement.
