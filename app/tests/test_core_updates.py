"""CyInstaller boundaries; all process launches are mocked in this data suite."""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cyinstaller import Installer, InstallerError, APP_ID

class Adapter(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name).resolve()
        self.service=Installer(self.root,state=self.root/'state')

    def test_unmanaged_copy_never_launches_or_selects_an_old_release(self):
        with patch('cyinstaller.subprocess.Popen') as process:
            self.assertEqual(self.service.check()['status'],'setup_required')
            self.assertEqual(self.service.lifecycle('startup')['status'],'setup_required')
            with self.assertRaises(InstallerError): self.service.show_update(owner_pid=1)
            process.assert_not_called()

    def test_automatic_and_manual_checks_have_distinct_flags_and_preserve_engine_status(self):
        for automatic,code,status in [(True,100,'update_available'),(False,102,'update_ready'),(True,0,'auto_check_disabled')]:
            response={'code':code,'status':status,'latest_version':'0.1.8','offline':True,'cached':True}
            with patch.object(self.service,'registered',return_value={'scope':'user'}), patch.object(self.service,'run',return_value=response) as run:
                value=self.service.check(automatic=automatic)
                self.assertEqual('--auto' in run.call_args.args[0],automatic)
                self.assertEqual(value['offline'],True)
                self.assertEqual(value['status'],status)
                self.assertEqual(value['release'] is not None,code in (100,102))

    def test_failure_is_not_up_to_date_and_does_not_open_an_installer(self):
        with patch.object(self.service,'registered',return_value={'scope':'user'}), patch.object(self.service,'run',side_effect=InstallerError('bad signature',code=4)), patch.object(self.service,'launch') as launch:
            with self.assertRaisesRegex(InstallerError,'bad signature'): self.service.check()
            launch.assert_not_called()

    def test_rollback_handoff_uses_real_owner_and_requests_normal_exit(self):
        with patch.object(self.service,'registered',return_value={'scope':'user'}), patch.object(self.service,'run',return_value={'code':103,'status':'rollback_suggested'}), patch.object(self.service,'launch') as launch:
            result=self.service.lifecycle('startup',owner_pid=123,language='fr')
            self.assertTrue(result['closeRequested'])
            self.assertEqual(launch.call_args.kwargs['owner_pid'],123)
            self.assertEqual(launch.call_args.args[0],['startup'])

    def test_open_window_uses_installed_ui_and_does_not_request_exit(self):
        with patch('cyinstaller.subprocess.Popen') as process:
            process.return_value.pid=99
            result=self.service.launch(['update','ui'],{'scope':'user'},owner_pid=123,language='fr')
            argv=process.call_args.args[0]
            self.assertEqual(argv[0],str(self.service.ui))
            self.assertEqual(argv[argv.index('--wait-pid')+1],'123')
            self.assertIn('--relaunch',argv)
            self.assertEqual(result['status'],'window_opened')
            self.assertNotIn('closeRequested',result)
        for pid in [None,0,-1,True]:
            with self.assertRaises(ValueError): self.service.launch(['update','ui'],{'scope':'user'},owner_pid=pid,language='en')

    def test_worker_returns_an_argv_handoff_without_spawning_a_child_in_its_job(self):
        with patch.object(self.service,'registered',return_value={'scope':'user'}), patch('cyinstaller.subprocess.Popen') as process:
            result=self.service.show_update(owner_pid=123,language='fr',defer_launch=True)
            self.assertEqual(result['status'],'handoff_prepared')
            self.assertEqual(result['argv'][0],str(self.service.ui))
            self.assertNotIn('closeRequested',result)
            process.assert_not_called()
        with patch.object(self.service,'registered',return_value={'scope':'user'}), patch.object(self.service,'run',return_value={'code':103}), patch('cyinstaller.subprocess.Popen') as process:
            result=self.service.lifecycle('startup',owner_pid=123,defer_launch=True)
            self.assertTrue(result['closeRequested'])
            self.assertEqual(result['handoff']['argv'][1],'startup')
            process.assert_not_called()

    def test_foreign_install_metadata_and_missing_global_receipt_are_refused(self):
        self.service.engine.mkdir()
        for path in [self.service.cli,self.service.ui,self.service.engine/'cyinstaller.json']: path.write_bytes(b'contract data')
        file=self.service.engine/'app-install.json'
        file.write_text(json.dumps({'app_id':'foreign','scope':'user','install_dir':str(self.root)}))
        with self.assertRaises(InstallerError): self.service.metadata()
        file.write_text(json.dumps({'app_id':APP_ID,'scope':'user','install_dir':str(self.root),'version':'0.1.7'}))
        with patch.object(self.service,'run',side_effect=InstallerError('not installed',code=7)):
            with self.assertRaises(InstallerError): self.service.registered()

if __name__=='__main__': unittest.main()
