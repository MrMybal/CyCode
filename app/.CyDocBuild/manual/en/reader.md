---
id: reader
title: Use the offline reader
description: Navigate topics, search a section, enlarge diagrams and keep personal notes.
section: Start here
parent: overview
order: 30
revision: 2
kind: guide
previous: overview
next: troubleshooting#reader
---

## Open the local reader {#open}

Open the installed `app/Documentation/Documentation.html` directly with a local
`file://` URL. Keep its complete `DocData/` beside it. Reading needs no server,
CDN, Node or Internet; external repository/licence links still need a connection.
Desktop help menus/shortcuts are owned by the host application. Core's CLI does
not open an IDE window. If files are missing, restore the complete export rather
than opening Markdown sources as a substitute.

## Navigate and keep your place {#navigate}

Use the tree to expand topics, and the breadcrumb above an article to return to
its actual parent. Introductory **Previous/Next** buttons follow a learning path;
they need not match global page order. Labels expose their complete title and
description on focus/hover. Switching English/French keeps page and explicit anchor.

Search in the header or press Ctrl+K. Results cover prose, code and API operations.
Use content/language filters to narrow a query; clear them to widen it. A result
may lead directly to the matching section. Search is local, with accent-insensitive
and typo-tolerant matches; it does not search your project files.

**My space** contains bookmarks and notes. Its data and reading positions depend
on the browser's file-origin storage. With unavailable storage, keep the session
open and use **Export bookmarks and notes** for a copy; there is no import command.
The reader has six themes; it does not automatically inherit the host's DPI/theme.

## Images, galleries and diagrams {#media}

Image controls appear on hover/focus and stay available for touch. Enlargement
stays in this window; Escape reduces it. Galleries mount the selected image.
Static diagrams offer an enlargement button and a collapsible textual alternative
of their elements/connections. Closing restores focus to the triggering control.
The [component map](doc:tour#interface?media=interface-image) is an illustration,
not a screenshot. This manual needs image/gallery readers only, without video,
GIF-frame controls, mesh/Three.js or an interactive graph runtime.
