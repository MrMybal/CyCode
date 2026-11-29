"""Machine data locations, using JSON fixtures only; no executable is created."""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from core_installation import native_data_directory
import core_dependencies


class MachineData(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.root = self.base / 'installed'
        (self.root / '_cyinstall').mkdir(parents=True)
        self.data = self.base / 'user été Σ'
        self.variable = 'LOCALAPPDATA' if os.name == 'nt' else 'XDG_DATA_HOME'
        context = patch.dict(os.environ, {self.variable: str(self.data)})
        context.start(); self.addCleanup(context.stop)

    def receipt(self, scope, portable=False):
        (self.root / '_cyinstall/app-install.json').write_text(json.dumps({
            'app_id': 'mrmybal.cycodecore', 'scope': scope, 'portable': portable,
            'install_dir': str(self.root)}), encoding='utf-8')

    def test_machine_state_and_dependency_destination_are_per_user(self):
        self.receipt('machine')
        expected = self.data / 'CyCodeCore/native/data'
        self.assertEqual(native_data_directory(self.root), expected)
        self.assertFalse((self.root / 'data').exists())
        with patch.object(core_dependencies, 'catalogue', return_value={}):
            clangd = core_dependencies.inspect(self.root, root=self.root)[0]
        self.assertEqual(Path(clangd['installationDirectory']), expected.parent / 'dependencies/clangd')

    def test_existing_per_user_and_portable_data_paths_remain_unchanged(self):
        self.assertEqual(native_data_directory(self.root), self.root / 'data')
        self.receipt('user')
        self.assertEqual(native_data_directory(self.root), self.root / 'data')
        self.receipt('user', portable=True)
        self.assertEqual(native_data_directory(self.root), self.root / 'data')

    def test_foreign_product_is_not_redirected(self):
        (self.root / '_cyinstall/app-install.json').write_text(json.dumps({
            'app_id': 'other.product', 'scope': 'machine'}), encoding='utf-8')
        self.assertEqual(native_data_directory(self.root), self.root / 'data')


if __name__ == '__main__': unittest.main()
