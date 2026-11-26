"""Non-destructive first migration of owned agent settings; no native processes."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import core_agents as agents

class Migration(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name).resolve(); self.old=self.base/'old'; self.new=self.base/'new'; self.project=self.base/'project'
        for p in [self.old,self.new,self.project]: p.mkdir()
        for p in [self.old,self.new]:
            (p/'core-distribution.json').write_text(json.dumps({'format':'cycode-core-distribution/1','product':'CyCodeCore','state':'complete','version':'0.1.7','sourceRevision':'a'*40}))
        state=patch.object(agents,'manager_state',side_effect=lambda root: root/'.manager-state')
        state.start(); self.addCleanup(state.stop)
        self.before=agents.Manager(self.old,user_home=self.base,appdata=self.base/'appdata')
        self.after=agents.Manager(self.new,user_home=self.base,appdata=self.base/'appdata')
        verify=patch.object(agents,'verify_payload',return_value=({},'hash')); verify.start(); self.addCleanup(verify.stop)
        self.before.apply(self.before.prepare(['codex'],self.project,skill=False,access_profile='protected',access='edit'))
        self.config=self.project/'.codex/config.toml'
        settings=self.old/'data/settings/language-servers/custom.json'
        settings.parent.mkdir(parents=True); settings.write_text('{"keep":42}')
        self.original=self.config.read_bytes()
        self.before.state.joinpath('preferences.json').write_text('{"language":"fr","theme":"violet","compact":true}')

    def test_preview_then_apply_keeps_profiles_old_receipts_and_destination_preferences(self):
        old_receipts=[Path(r['_receipt']) for r in self.before.receipts()]
        old_bytes={p:p.read_bytes() for p in old_receipts}
        self.after.state.mkdir(parents=True)
        (self.after.state/'preferences.json').write_text('{"language":"en"}')
        plan=self.after.prepare_migration(self.old)
        self.assertEqual(self.config.read_bytes(),self.original)
        self.after.apply(plan)
        self.assertIn(str(self.new).replace('\\','\\\\'),self.config.read_text())
        row=self.after.receipts()[0]
        self.assertEqual(row['accessProfile'],'protected'); self.assertEqual(row['access'],'edit')
        self.assertEqual(row['root'],str(self.new))
        preferences=json.loads((self.after.state/'preferences.json').read_text())
        self.assertEqual(preferences['language'],'en'); self.assertEqual(preferences['theme'],'violet')
        for p,b in old_bytes.items(): self.assertEqual(p.read_bytes(),b)
        self.assertTrue((self.after.state/'backups').is_dir())
        self.assertEqual((self.new/'data/settings/language-servers/custom.json').read_text(),'{"keep":42}')
        self.assertTrue((self.old/'data/settings/language-servers/custom.json').is_file())
        second=self.after.prepare_migration(self.old)
        self.assertTrue(any('destination' in s for s in second.skipped))

    def test_modified_entry_is_kept_and_reported(self):
        self.config.write_bytes(self.original.replace(b'protected',b'local-controlled'))
        current=self.config.read_bytes()
        plan=self.after.prepare_migration(self.old)
        self.after.apply(plan)
        self.assertEqual(current,self.config.read_bytes())
        self.assertTrue(any('modified' in s for s in plan.skipped))
        self.assertEqual(self.after.receipts(),[])

    def test_same_root_is_refused(self):
        with self.assertRaises(ValueError): self.before.prepare_migration(self.old)

if __name__=='__main__': unittest.main()
