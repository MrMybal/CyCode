"""Compatibility facade for the single CyInstaller service.

The former GitHub selector, downloader and versioned-payload updater are retired.
Portable/legacy installations require the new offline Setup, not a fallback.
"""
from cyinstaller import Installer, InstallerError as UpdateError


def check(home, *, root=None, state=None, force=False, cancelled=lambda: False, progress=None):
    return Installer(home, root=root, state=state).check(
        automatic=not force, cancelled=cancelled, progress=progress)


def open_window(home, *, root=None, state=None, owner_pid, language='en'):
    return Installer(home, root=root, state=state).show_update(owner_pid=owner_pid, language=language)
