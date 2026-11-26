# CyCodeCore distribution

Permanent application ID: `mrmybal.cycodecore`. Distribution: `MrMybal/CyCode`.
Keep the publisher key in `cyinstaller.json` stable. The private key stays outside
all checkouts and payloads. `assets/` retains the icon and GPL licence for Setup.

`app/scripts/package_core.py --installer` runs the official CyInstaller `release`.
Publish **all** generated release files together in tag `v0.1.7`, after a separate
publication request. Historical `core-v0.1.6` assets are not managed updates.

See [integration and migration](../app/Docs/CyInstaller.md). No workflow is used
or enabled. Bundle signing does not add Windows Authenticode to executables.
