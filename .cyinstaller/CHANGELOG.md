# Changelog

## [0.1.10] - 2026-12-05
<!-- cyinstaller: severity=recommended -->

- Update CyMCPSDK to 0.8.0 with categorized on-demand discovery and native retained result grep.
- Enable embedded Code Mode and lazy AI/manual documentation discovery by default; keep explicit opt-outs and historical access profiles.
- Publish locally built Windows/Linux x64 packages and complete offline EN/FR documentation, without GitHub Actions.
- License original CyCodeCore source, documentation and examples under MIT; retain all third-party notices.

## [0.1.9] - 2026-11-28
<!-- cyinstaller: severity=recommended -->

- Publish current native Core and CyMCPSDK 0.7.5 on Windows and Ubuntu 24.04 x64.
- Correct new installation folders and startup labels to CyCodeCore, retain custom locations and all existing installed paths; repackage 0.1.9 without recompiling application binaries.
- Use explicit GitHub HTTPS/SHA-256 verification, without a publisher signing key.
- Add autonomous managed portables, Linux .run and local .deb installers.
- Keep portable settings, dependencies and updater state within each movable copy.
- Keep machine-install SDK jobs, settings, agent receipts and private dependencies in per-user data directories; no writes to the immutable program directory.
- Update the complete offline English/French manual to CyDoc 0.2.0.
- Existing Ed25519/root installations require a separate manual migration; trust is never downgraded by an update.

## [0.1.8] - 2026-11-27
<!-- cyinstaller: severity=recommended -->

- Add native Linux x64 packaging and the CyInstaller lifecycle launcher.
- Keep native CLI/MCP independent of Python and graphical libraries.
- Validate Ubuntu 24.04 x64 in isolated VirtualBox environments.

## [0.1.7] - 2026-11-26
<!-- cyinstaller: severity=recommended -->

- Adopt signed CyInstaller installation, update checks, update UI and rollback.
- Keep agent registration and private clangd installation in CyCodeCore Manager.
- Integrate CyMCPSDK 0.7.5 and local MCP discovery.
- First migration requires the offline Setup in a new empty directory. Existing installations and private data are retained.

## [0.1.6] - 2026-11-20

- Previous Inno Setup distribution with Free local MCP access profiles.
- This version predates CyInstaller and is not a previous signed update manifest.
