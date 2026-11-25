import shutil, subprocess, sys, tempfile, unittest, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from package import build
class Packaging(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.repo=Path(self.tmp.name)/"repo"; self.root=self.repo/"ceo-development-os"
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns(".git","dist","__pycache__",".venv"))
        self.git("init","-q"); self.git("config","user.email","synthetic@example.invalid"); self.git("config","user.name","Synthetic")
        self.git("add","."); self.git("commit","-qm","fixture"); self.sha=self.git("rev-parse","HEAD").strip()
    def git(self,*args): return subprocess.check_output(["git","-C",str(self.repo),*args],text=True)
    def test_ignored_file_and_determinism(self):
        a=Path(self.tmp.name)/"a.zip"; b=Path(self.tmp.name)/"b.zip"
        h1=build(self.sha,a,self.root)[1]
        p=self.root/"plugin/private"; p.mkdir(); (p/"synthetic-journal.txt").write_text("synthetic private marker")
        self.assertEqual(self.git("status","--porcelain"),"")
        h2=build(self.sha,b,self.root)[1]; self.assertEqual(h1,h2)
        with zipfile.ZipFile(b) as z: self.assertFalse(any("private" in n for n in z.namelist()))
    def test_dirty(self):
        (self.root/"plugin/plugin.json").write_text("{}")
        with self.assertRaises(ValueError): build(self.sha,Path(self.tmp.name)/"a.zip",self.root)
    def test_unreviewed_ref(self):
        with self.assertRaises(ValueError): build("HEAD",Path(self.tmp.name)/"a.zip",self.root)
    def test_tracked_extra(self):
        (self.root/"plugin/extra.txt").write_text("synthetic")
        self.git("add","."); self.git("commit","-qm","extra")
        with self.assertRaises(ValueError): build(self.git("rev-parse","HEAD").strip(),Path(self.tmp.name)/"a.zip",self.root)
    def test_standalone_root_layout(self):
        root=Path(self.tmp.name)/"standalone"
        shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns(".git","dist","__pycache__",".venv"))
        def run(*args): return subprocess.check_output(["git","-C",str(root),*args],text=True)
        run("init","-q"); run("config","user.email","synthetic@example.invalid"); run("config","user.name","Synthetic")
        run("add","."); run("commit","-qm","standalone fixture")
        sha=run("rev-parse","HEAD").strip()
        a=Path(self.tmp.name)/"root.zip"; b=Path(self.tmp.name)/"nested.zip"
        self.assertEqual(build(sha,a,root)[1],build(self.sha,b,self.root)[1])
        self.assertEqual(a.read_bytes(),b.read_bytes())
