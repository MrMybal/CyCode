---
id: updates
title: Update Core or a host application
description: Use the update mechanism belonging to the installed product.
section: Installation and updates
order: 30
parent: core-installation
revision: 6
kind: guide
previous: cyinstaller#updates
next: troubleshooting#updates
---

## Check, download and install {#updates}

A managed CyCodeCore copy uses **CyInstaller**, through Manager on Windows or the
Linux lifecycle launcher. Read the version/notes, download the HTTPS/SHA-256 verified compatible
payload, then choose when to apply. Save work and close clients normally. Checking,
downloading, launching a helper and confirming a healthy installation are distinct
stages. See [the complete lifecycle](doc:cyinstaller#updates).

New -portable.zip archives include their own updater and support in-place updates
after moving their folder. Older unmanaged/Ed25519 copies require the documented manual migration. A failed
network check is not “up to date”, and cached metadata is explicitly marked.

## Windows installation {#windows-installation}

Use the supplied per-user Setup in a new empty folder when migrating from the
older Inno/versioned layout. Keep the previous installation and settings until
connections work. Manager can review owned connection migration; locally modified
entries require review. A client running the old executable needs a reconnect.
See [installation](doc:core-installation#distribution) and [recovery](doc:troubleshooting#updates).

## Product-specific mechanisms {#products}

CyCodeIDE and CyCodeReader have their own product identity, packages and update
integration. The retained [storage](doc:update-storage#storage) and
[host recovery](doc:update-recovery#recover) guides describe those desktop workflows,
not the new Core managed receipt.

`CyCode::Updates` remains a native consumer library for host applications. Its
product/repository/version are target-owned, not values taken from a workspace or
network reply. Do not substitute one application's release feed for another.
Core uses CyInstaller rather than that earlier application updater.
