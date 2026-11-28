"""The single CyInstaller process adapter. No release selection or payload writes here.

Use an explicit product root, never PATH, the Python directory or the working
directory. UI launch is a hand-off, not evidence that an update was installed.
"""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time

from core_installation import installation_root, management_lock, portable_paths
from scripts.install_core_agents import ordinary, bounded

APP_ID = 'mrmybal.cycodecore'
SETUP_PAGE = 'https://github.com/MrMybal/CyCode/releases'
MAX_OUTPUT = 2 * 1024 * 1024


class InstallerError(RuntimeError):
    def __init__(self, message, *, code=None, result=None):
        super().__init__(message)
        self.code, self.result = code, result


class Installer:
    def __init__(self, home, *, root=None, state=None):
        self.root = ordinary(root or installation_root(home)).resolve(strict=True)
        self.engine = ordinary(self.root / '_cyinstall')
        self.cli = ordinary(self.engine / ('cyinstall.exe' if os.name == 'nt' else 'cyinstall'))
        self.ui = ordinary(self.engine / ('cyinstall-ui.exe' if os.name == 'nt' else 'cyinstall-ui'))
        # Same lock for startup, background, CLI and graphical requests.
        from core_agents import manager_state
        self.state = ordinary(state or manager_state(self.root))

    def metadata(self):
        required = (self.cli, self.ui, self.engine / 'app-install.json', self.engine / 'cyinstaller.json')
        if not all(p.is_file() for p in required):
            return None
        data = json.loads(bounded(required[2]))
        portable = portable_paths(self.root)
        if (data.get('app_id') != APP_ID or data.get('scope') not in ('user', 'machine')
                or (not portable and (data.get('portable') or ordinary(data.get('install_dir', '')).resolve() != self.root))):
            raise InstallerError('CyInstaller registration does not match this installation; repair with Setup.')
        return data

    def target(self, metadata):
        if metadata.get('portable'):
            return ['--portable-dir', str(self.root)]
        return ['--app', APP_ID, '--scope', metadata['scope']]

    def run(self, args, *, codes=(0,), cancelled=lambda: False, timeout=120, progress=None):
        """Bound both output and time, keep the final result and engine error code."""
        flags = subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
        with tempfile.TemporaryFile() as output:
            with subprocess.Popen([str(self.cli), '--json', *args], cwd=self.engine,
                    stdin=subprocess.DEVNULL, stdout=output, stderr=subprocess.STDOUT,
                    creationflags=flags, close_fds=True) as process:
                start = time.monotonic()
                while process.poll() is None:
                    reason = ('Cancelled' if cancelled() else 'CyInstaller timed out' if
                              time.monotonic() - start > timeout else 'CyInstaller output exceeded its limit' if
                              os.fstat(output.fileno()).st_size > MAX_OUTPUT else None)
                    if reason:
                        process.terminate()
                        try: process.wait(timeout=5)
                        except subprocess.TimeoutExpired: process.kill(); process.wait()
                        raise InstallerError(reason)
                    time.sleep(.05)
                output.seek(0)
                raw = output.read(MAX_OUTPUT + 1)
        if len(raw) > MAX_OUTPUT:
            raise InstallerError('CyInstaller output exceeded its limit')
        result = None
        for line in raw.decode('utf-8', errors='replace').splitlines():
            try: event = json.loads(line)
            except ValueError: continue
            if not isinstance(event, dict): continue
            if event.get('type') == 'result': result = event
            elif progress: progress(event)
        if result is None or process.returncode not in codes or result.get('code') != process.returncode:
            message = (result or {}).get('message') or raw.decode('utf-8', errors='replace')[-2048:]
            raise InstallerError(message or 'CyInstaller returned no result', code=process.returncode, result=result)
        return result

    def registered(self, *, cancelled=lambda: False):
        metadata = self.metadata()
        if metadata is None: return None
        info = self.run(['info', *self.target(metadata)], cancelled=cancelled)
        receipt = info.get('app', {})
        if (receipt.get('app_id') != APP_ID or receipt.get('version') != metadata.get('version')
                or ordinary(receipt.get('install_dir', '')).resolve() != self.root
                or bool(receipt.get('portable')) != bool(metadata.get('portable'))):
            raise InstallerError('CyInstaller receipt is missing or inconsistent; repair with Setup.')
        return metadata

    def setup_required(self):
        return {'status': 'setup_required', 'managed': False, 'release': None, 'page': SETUP_PAGE,
                'message': 'Install the CyInstaller offline Setup from the publisher in a new empty folder. '
                           'Existing Core installations and their data are kept.'}

    def check(self, *, automatic=False, cancelled=lambda: False, progress=None):
        with management_lock(self.state / 'cyinstaller'):
            metadata = self.registered(cancelled=cancelled)
            if metadata is None: return self.setup_required()
            result = self.run(['check', *self.target(metadata),
                               *(['--auto'] if automatic else [])], codes=(0, 100, 102),
                              cancelled=cancelled, progress=progress)
        release = None
        if result['code'] in (100, 102):
            release = {'version': result['latest_version'], 'page': result.get('release_url', SETUP_PAGE),
                       'notes': '\n\n'.join(str(c.get('notes', '')) for c in result.get('changelog', []))}
        return {**result, 'managed': True, 'release': release}

    def lifecycle(self, operation, *, owner_pid=None, language='en', defer_launch=False):
        if operation not in ('startup', 'confirm'): raise ValueError('Invalid lifecycle operation')
        with management_lock(self.state / 'cyinstaller'):
            metadata = self.registered()
            if metadata is None: return self.setup_required()
            result = self.run([operation, *self.target(metadata)], codes=(0, 103))
            if result['code'] == 103:
                if defer_launch:
                    result['handoff'] = self.window_request(['startup'], metadata, owner_pid=owner_pid, language=language)
                else:
                    self.launch(['startup'], metadata, owner_pid=owner_pid, language=language)
                result['closeRequested'] = True
            return {**result, 'managed': True}

    def window_request(self, command, metadata, *, owner_pid, language):
        if type(owner_pid) is not int or owner_pid <= 0 or language not in ('en', 'fr'):
            raise ValueError('Expected the actual calling application PID and a supported language')
        return {'status': 'handoff_prepared', 'managed': True, 'cwd': str(self.engine),
                'argv': [str(self.ui), *command, *self.target(metadata),
                         '--lang', language, '--wait-pid', str(owner_pid), '--relaunch']}

    def launch(self, command, metadata, *, owner_pid, language):
        request = self.window_request(command, metadata, owner_pid=owner_pid, language=language)
        flags = 0
        if os.name == 'nt':
            flags = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.CREATE_BREAKAWAY_FROM_JOB
        try:
            child = subprocess.Popen(request['argv'], cwd=self.engine, stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True,
                creationflags=flags, start_new_session=os.name != 'nt')
        except OSError as error:
            raise InstallerError('Cannot open CyInstaller: ' + str(error)) from error
        return {'status': 'window_opened', 'pid': child.pid, 'managed': True,
                'message': 'CyInstaller is open. Later keeps this application running.'}

    def show_update(self, *, owner_pid, language='en', defer_launch=False):
        with management_lock(self.state / 'cyinstaller'):
            metadata = self.registered()
            if metadata is None: raise InstallerError(self.setup_required()['message'])
            if defer_launch:
                # Manager launches outside runProcess's short-lived kill-on-close job.
                return self.window_request(['update', 'ui'], metadata, owner_pid=owner_pid, language=language)
            return self.launch(['update', 'ui'], metadata, owner_pid=owner_pid, language=language)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--home', type=Path, required=True)
    parser.add_argument('--installation-root', type=Path)
    parser.add_argument('--state', type=Path)
    parser.add_argument('--auto', action='store_true')
    parser.add_argument('--language', choices=('en', 'fr'), default='en')
    parser.add_argument('operation', choices=('check', 'startup', 'confirm', 'update-ui'))
    args = parser.parse_args(argv)
    service = Installer(args.home, root=args.installation_root, state=args.state)
    try:
        if args.operation == 'check': value = service.check(automatic=args.auto)
        elif args.operation == 'update-ui': value = service.show_update(owner_pid=os.getpid(), language=args.language)
        else: value = service.lifecycle(args.operation, owner_pid=os.getpid(), language=args.language)
        print(json.dumps(value, ensure_ascii=False))
        return value.get('code', 0)
    except (InstallerError, ValueError, OSError) as error:
        print(json.dumps({'status': 'error', 'message': str(error), 'code': getattr(error, 'code', None)}))
        return 1


if __name__ == '__main__': raise SystemExit(main())
