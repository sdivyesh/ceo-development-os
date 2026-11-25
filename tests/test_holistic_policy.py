import shutil, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from validate import validate
class HolisticPolicy(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)/"project"
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns("dist","__pycache__",".venv"))
    def test_policy_drift(self):
        p=self.root/"plugin/skills/ceo-coach/SKILL.md"
        p.write_text(p.read_text().replace("Technology development.","Technology awareness."))
        with self.assertRaises(ValueError): validate(self.root)
    def test_policy_missing(self):
        p=self.root/"plugin/skills/development-planner/SKILL.md"
        p.write_text(p.read_text().replace("<!-- HOLISTIC_POLICY_END -->",""))
        with self.assertRaises(ValueError): validate(self.root)
    def test_project_drift(self):
        p=self.root/"docs/PROJECT_INSTRUCTIONS_ADDENDUM.md"
        p.write_text(p.read_text().replace("public non-identifying","private identifying"))
        p.write_text(p.read_text().replace("non-identifying queries","identifying queries"))
        with self.assertRaises(ValueError): validate(self.root)
