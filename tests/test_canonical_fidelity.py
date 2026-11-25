import shutil, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from validate import validate
class CanonicalFidelity(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)/"project"
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns("dist","__pycache__",".venv"))
    def test_primary_fallback_drift(self):
        p=self.root/"plugin/skills/ceo-coach/SKILL.md"
        p.write_text(p.read_text().replace("- Intellectual breadth:","- Capital allocation:"))
        with self.assertRaises(ValueError): validate(self.root)
    def test_planner_fallback_drift(self):
        p=self.root/"plugin/skills/development-planner/SKILL.md"
        p.write_text(p.read_text().replace("- Judgment:","- Systems thinking:"))
        with self.assertRaises(ValueError): validate(self.root)
    def test_reference_drift(self):
        p=self.root/"plugin/skills/development-planner/references/COMPETENCY_MODEL.md"
        p.write_text(p.read_text().replace("- Strategy:","- Strategic judgment:"))
        with self.assertRaises(ValueError): validate(self.root)
