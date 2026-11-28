# CyCodeCore distribution

Permanent ID: `mrmybal.cycodecore`. GitHub repository: `MrMybal/CyCode`.
Explicit `signing.mode=github`: HTTPS/SHA-256, no signing key and no `--key`.
Use the verified release in `app/cyinstaller-source.lock.json`.

Windows and Linux packagers call the official `release` command. Combine their
assets with `release-manifest`, regenerate SHA256SUMS, and publish all assets
together under `v0.1.9`. Keep workflows disabled. No Actions required.

Ed25519/root installations reject a trust downgrade: use the documented separate
manual migration, retaining old trust records and personal data.
See [integration](../app/Docs/CyInstaller.md).
