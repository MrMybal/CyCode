---
id: settings
title: Personalise the workspace
description: Set language, theme, text size and session restoration.
section: Host applications
order: 30
parent: host-workflows
revision: 4
---

```callout
{"type": "note", "title": "Application context", "body": "This guide describes the desktop host interface, not a window built into CyCodeCore. [Choose the host application](doc:host-workflows#choose) before following its menus and shortcuts."}
```


## Appearance {#appearance}

Open Options to choose English or French, a theme and the editor text size. Graphite is the application-specific appearance; other CyUI themes are available. Enlarge text to suit your display instead of changing source indentation.


CyCode includes offline Roboto interface faces, JetBrains Mono and a compact control-icon font for systems without the Windows fonts. No font download occurs at startup. These resources follow the existing text-size and DPI controls. Their included character repertoire does not establish complete CJK, emoji or complex-script support.

## Windows and sessions {#windows}

Drag a dockable panel or editor tab out of its dock to create a separate native window. Move it to another monitor or dock it again. File offers a new application window; independent instances can open different projects.

Options > Restore last workspace session controls reopening tabs and layout. The session retains editor positions, wrapping, folds, image-view settings and panel layout. It does not restore terminal processes, active debug sessions or the complete Undo history. Unsaved text is handled separately through [Recovery](doc:recovery#recover).
