"""Linux authoring/lifecycle contracts; no executable is built or launched."""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import core_entry
import package_core_linux as package


class LinuxDelivery(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.service = Mock(state=self.root / 'state')
        self.service.lifecycle.return_value = {'status': 'ok'}
        self.service.check.return_value = {'status': 'up_to_date', 'code': 0}

    def test_health_is_confirmed_only_after_payload_and_native_initialization(self):
        order = []
        self.service.lifecycle.side_effect = lambda op, **kw: order.append(op) or {'status': 'ok'}
        with patch.object(core_entry, 'Installer', return_value=self.service), \
             patch.object(core_entry, 'verify_payload', side_effect=lambda home: (order.append('inventory') or {'version': '0.1.8'}, 'hash')), \
             patch.object(core_entry.subprocess, 'run', side_effect=lambda *a, **k: (order.append('native') or Mock(returncode=0, stdout='CyCode 0.2.3\n'))):
            self.assertEqual(core_entry.main(self.root, ['--cy-updated-from', '0.1.7', '--version']), 0)
        self.assertEqual(order, ['startup', 'inventory', 'native', 'confirm'])

    def test_failed_native_initialization_is_never_confirmed(self):
        with patch.object(core_entry, 'Installer', return_value=self.service), \
             patch.object(core_entry, 'verify_payload', return_value=({'version': '0.1.8'}, 'hash')), \
             patch.object(core_entry.subprocess, 'run', return_value=Mock(returncode=1, stderr='loader failed')):
            with self.assertRaises(RuntimeError): core_entry.main(self.root, ['--version'])
        self.assertEqual([c.args[0] for c in self.service.lifecycle.call_args_list], ['startup'])

    def test_rollback_handoff_stops_before_initializing_or_confirming(self):
        self.service.lifecycle.return_value = {'closeRequested': True}
        with patch.object(core_entry, 'Installer', return_value=self.service), patch.object(core_entry, 'verify_payload') as verify:
            with patch.dict(core_entry.os.environ, {'DISPLAY':'', 'WAYLAND_DISPLAY':''}):
                self.assertEqual(core_entry.main(self.root, []), 103)
            verify.assert_not_called()

    def test_headless_update_does_not_claim_a_window_was_opened(self):
        with patch.object(core_entry, 'Installer', return_value=self.service), patch.dict(core_entry.os.environ, {'DISPLAY': '', 'WAYLAND_DISPLAY': ''}):
            with self.assertRaisesRegex(RuntimeError, 'No graphical session'): core_entry.main(self.root, ['--update'])
        self.service.show_update.assert_not_called()

    def test_payload_preserves_executable_bits_without_embedding_an_installer(self):
        output = self.root / 'payload.zip'
        package.archive(output, {'cycode_cli': b'contract data', 'app/settings.json': b'{}'}, ('cycode_cli',))
        with zipfile.ZipFile(output) as archive:
            self.assertEqual(archive.getinfo('cycode_cli').external_attr >> 16 & 0o777, 0o755)
            self.assertEqual(archive.getinfo('app/settings.json').external_attr >> 16 & 0o777, 0o644)
        for index, path in enumerate(('../escape', '/absolute', '_cyinstall/cyinstall', 'bad\\path')):
            refused = self.root / (str(index) + '.zip')
            with self.assertRaises(ValueError): package.archive(refused, {path: b'contract'})
            self.assertFalse(refused.exists())

    @unittest.skipUnless(os.name == 'posix', 'XDG is a Linux/POSIX contract')
    def test_manager_data_respects_xdg_and_preserves_existing_root_partition(self):
        import core_agents
        with patch.dict(os.environ, {'XDG_DATA_HOME': str(self.root / 'xdg-data')}):
            target = core_agents.manager_state(self.root)
            self.assertEqual(target.parent, self.root / 'xdg-data/CyCodeCore/manager')
        with patch.dict(os.environ, {'XDG_CONFIG_HOME': str(self.root / 'xdg-config')}):
            manager = core_agents.Manager(self.root, user_home=self.root)
            self.assertEqual(manager.appdata, self.root / 'xdg-config')

    def test_manifest_has_native_targets_and_platform_scoped_choices(self):
        value = json.loads((package.ROOT / '.cyinstaller/cyinstaller.json').read_text('utf-8'))
        self.assertEqual(value['platforms']['linux']['main_executable'], 'CyCodeCore')
        self.assertEqual(value['platforms']['windows']['main_executable'], 'CyCodeManager.exe')
        for shortcut in value['integration']['shortcuts']:
            self.assertEqual(shortcut['when'], {'option': 'host_os', 'equals': 'win'})
        detected = next(o for o in value['options'] if o['id'] == 'host_os')
        self.assertEqual(detected['default'], '{os}')
        self.assertEqual(detected['when'], {'option':'host_os','equals':'__internal__'})
        choice = next(o for o in value['options'] if o['id'] == 'install_clangd')
        self.assertFalse(choice['default'])
        self.assertEqual(choice['when'], {'option': 'host_os', 'equals': 'linux'})

    @unittest.skipUnless(os.name == 'posix', 'Linux agent registration')
    def test_native_agent_registration_accepts_system_python_and_linux_inventory(self):
        import hashlib
        from scripts import install_core_agents as agents
        for name in ('app/tool.py', 'app/core_host.py', 'app/contracts.py', 'app/CyTool.json',
                     'app/MCPMethods.json', 'app/skills/cycode-core/SKILL.md', 'cycode_cli'):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b'fixture')
        (self.root / 'core-distribution.json').write_text(json.dumps({'state':'complete', 'files':[
            {'path':'cycode_cli', 'size':7, 'sha256':hashlib.sha256(b'fixture').hexdigest()}]}))
        workspace = self.root / 'workspace'; workspace.mkdir()
        result = agents.configure(self.root, workspace, Path(sys.executable), self.root / 'skills', enabled=True)
        self.assertTrue(result['enabled'] and result['nativePresent'])
        self.assertFalse(result['executed'])


if __name__ == '__main__': unittest.main()
