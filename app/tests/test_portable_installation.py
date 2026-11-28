"""Portable paths and instance targeting: source/data tests, no native launch."""
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from core_agents import manager_state, Manager
from core_installation import portable_paths
from cyinstaller import Installer


class PortableInstallation(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.root = self.base / 'portable'
        self.engine = self.root / '_cyinstall'
        self.engine.mkdir(parents=True)
        self.metadata = {'app_id': 'mrmybal.cycodecore', 'portable': True,
                         'scope': 'user', 'install_dir': '.', 'version': '0.1.9',
                         'paths': {k: 'UserData/' + k for k in ('config', 'data', 'cache', 'logs')}}
        (self.engine / 'portable.json').write_text(json.dumps({'portable_format': 1, 'app_id': 'mrmybal.cycodecore'}))
        self.write_receipt()

    def write_receipt(self):
        (self.engine / 'app-install.json').write_text(json.dumps(self.metadata))

    def test_move_keeps_local_state_and_never_targets_global_app(self):
        state = manager_state(self.root)
        state.mkdir(parents=True)
        (state / 'preferences.json').write_text('{"language":"fr"}')
        moved = self.base / 'moved'
        shutil.move(self.root, moved)
        service = Installer(moved)
        self.assertEqual(service.state, moved / 'UserData/config')
        self.assertEqual(service.target(self.metadata), ['--portable-dir', str(moved)])
        self.assertEqual(json.loads((service.state / 'preferences.json').read_text()), {'language': 'fr'})
        handoff = service.window_request(['update', 'ui'], self.metadata, owner_pid=123, language='fr')
        self.assertIn(str(moved), handoff['argv'])
        self.assertNotIn('--app', handoff['argv'])

    def test_two_copies_have_independent_storage(self):
        other = self.base / 'other'
        shutil.copytree(self.root, other)
        self.assertNotEqual(manager_state(self.root), manager_state(other))
        self.assertTrue(manager_state(other).is_relative_to(other))

    def test_moved_connection_can_be_reviewed_and_rebound(self):
        (self.root / 'core-distribution.json').write_text(json.dumps({
            'format': 'cycode-core-distribution/1', 'product': 'CyCodeCore',
            'state': 'complete', 'version': '0.1.9', 'sourceRevision': 'a' * 40}))
        project = self.base / 'project'; project.mkdir()
        with patch('core_agents.verify_payload', return_value=({}, 'hash')):
            manager = Manager(self.root, user_home=self.base)
            manager.apply(manager.prepare(['codex'], project, skill=False))
            config = project / '.codex/config.toml'
            before = config.read_bytes()
            moved = self.base / 'relocated'
            shutil.move(self.root, moved)
            manager = Manager(moved, user_home=self.base)
            self.assertEqual(len(manager.receipts()), 1)
            plan = manager.prepare_refresh()
            self.assertEqual(config.read_bytes(), before)
            manager.apply(plan)
            self.assertIn(str(moved).replace('\\', '\\\\'), config.read_text())
            self.assertEqual(manager.receipts()[0]['root'], str(moved))

    def test_escape_and_inconsistent_identity_are_rejected(self):
        for path in ('../outside', '/outside', 'C:/outside', '_cyinstall/state', 'UserData/../outside'):
            self.metadata['paths']['config'] = path
            self.write_receipt()
            with self.assertRaises(ValueError): portable_paths(self.root)
        self.metadata['paths']['config'] = 'UserData/config'
        self.metadata['install_dir'] = str(self.root)
        self.write_receipt()
        with self.assertRaises(ValueError): portable_paths(self.root)

    def test_nonportable_state_preserves_existing_location(self):
        (self.engine / 'portable.json').unlink()
        self.assertIsNone(portable_paths(self.root))
        self.assertFalse(manager_state(self.root).is_relative_to(self.root))


if __name__ == '__main__': unittest.main()
