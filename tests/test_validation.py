import json, shutil, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from validate import validate
class Validation(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)/"project"; shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns("dist","__pycache__",".venv"))
    def test_valid(self): validate(self.root)
    def test_missing_skill(self):
        (self.root/"plugin/skills/ceo-coach/SKILL.md").unlink()
        with self.assertRaises(ValueError): validate(self.root)
    def test_invalid_name(self):
        p=self.root/"plugin/skills/ceo-coach/SKILL.md"; p.write_text(p.read_text().replace("name: ceo-coach","name: wrong"))
        with self.assertRaises(ValueError): validate(self.root)
    def test_broken_reference(self):
        p=self.root/"plugin/skills/ceo-coach/SKILL.md"; p.write_text(p.read_text().replace("references/SESSION_PROTOCOL.md","references/MISSING.md"))
        with self.assertRaises(ValueError): validate(self.root)
    def test_bad_manifest(self):
        p=self.root/"plugin/plugin.json"; m=json.loads(p.read_text()); m["version"]="02.0.0"; p.write_text(json.dumps(m))
        with self.assertRaises(ValueError): validate(self.root)
    def test_unexpected_file(self):
        (self.root/"plugin/extra.txt").write_text("synthetic")
        with self.assertRaises(ValueError): validate(self.root)
    def test_schema_drift(self):
        p=self.root/"schemas/evidence.schema.json"; p.write_text("{}")
        with self.assertRaises(ValueError): validate(self.root)
    def test_symlink(self):
        (self.root/"plugin/link").symlink_to(self.root/"README.md")
        with self.assertRaises(ValueError): validate(self.root)
