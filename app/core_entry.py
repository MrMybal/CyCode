"""Installed Linux lifecycle launcher. The native CLI/MCP remains directly usable.

No editor/SDK model: only installation health, CyInstaller and argv forwarding.
"""
from __future__ import annotations
import json
import os
from pathlib import Path
import subprocess
import sys

from core_installation import verify_payload
from cyinstaller import Installer
from scripts.install_core_agents import bounded


def main(home, argv=None):
    home = Path(home).resolve(strict=True)
    args = list(sys.argv[1:] if argv is None else argv)
    updated_from = None
    if args[:1] == ['--cy-updated-from']:
        if len(args) < 2: raise ValueError('Missing previous version')
        updated_from, args = args[1], args[2:]
    service = Installer(home)
    if args == ['--check-updates']:
        result = service.check()
        print(json.dumps(result, ensure_ascii=False))
        return result.get('code', 0)
    if args == ['--update']:
        if not (os.environ.get('DISPLAY') or os.environ.get('WAYLAND_DISPLAY')):
            raise RuntimeError('No graphical session. Use _cyinstall/cyinstall update --download-only, then update --apply after closing Core clients.')
        print(json.dumps(service.show_update(owner_pid=os.getpid()), ensure_ascii=False))
        return 0
    graphical = bool(os.environ.get('DISPLAY') or os.environ.get('WAYLAND_DISPLAY'))
    startup = service.lifecycle('startup', owner_pid=os.getpid(), defer_launch=not graphical)
    if startup.get('closeRequested'):
        if not graphical:
            print('Startup recovery required. Use _cyinstall/cyinstall rollback, or run CyInstaller in a graphical session.', file=sys.stderr)
            return 103
        return 0
    record, _ = verify_payload(home)
    native = home / 'cycode_cli'
    health = subprocess.run([str(native), '--version'], capture_output=True, text=True, timeout=20)
    if health.returncode or not health.stdout.startswith('CyCode '):
        raise RuntimeError('Native Core failed to initialize: ' + health.stderr[-2048:])
    # Parse the persisted Manager data before confirming, without rewriting it.
    preferences = service.state / 'preferences.json'
    if preferences.is_file(): json.loads(bounded(preferences))
    service.lifecycle('confirm', owner_pid=os.getpid())
    if args == ['--version']:
        print(health.stdout, end='')
        return 0
    if args:
        os.execv(str(native), [str(native), *args])
        raise AssertionError('execv returned')
    print('CyCodeCore ' + record['version'] + ' — native CLI / MCP')
    print('Use cycode_cli --help for native commands; CyCodeCore --update opens CyInstaller.')
    if updated_from: print('Updated from ' + updated_from)
    try:
        result = service.check(automatic=True)
        if result.get('release'): print(result.get('message', ''), file=sys.stderr)
    except Exception as error:
        # A network error does not invalidate a healthy Core or mean up to date.
        print('CyInstaller check failed: ' + str(error), file=sys.stderr)
    return 0
