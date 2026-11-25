"""Package only explicitly allowlisted blobs from a reviewed commit."""
import argparse, hashlib, json, subprocess, tempfile, zipfile
from pathlib import Path
from validate import ROOT, validate, require
def git(*args,root=ROOT):
    return subprocess.check_output(["git","-C",str(root),*args])
def build(ref, out, root=ROOT):
    root=Path(root); out=Path(out)
    require(not git("status","--porcelain","--untracked-files=all","--",".",root=root).strip(),"dirty project tree")
    commit=git("rev-parse","--verify",ref+"^{commit}",root=root).decode().strip()
    require(len(ref)==40 and ref==commit,"explicit full reviewed commit SHA required")
    prefix=git("rev-parse","--show-prefix",root=root).decode().strip()
    def blob(rel): return git("show",commit+":"+prefix+rel,root=root)
    allow=json.loads(blob("scripts/package_allowlist.json"))
    require(isinstance(allow,list) and len(set(allow))==len(allow),"invalid allowlist")
    entries={}
    for raw in git("ls-tree","--full-tree","-r","-z",commit,"--",prefix+"plugin/",root=root).split(b"\0"):
        if not raw: continue
        meta,path=raw.decode().split("\t",1); mode,typ,sha=meta.split()
        rel=path.removeprefix(prefix)
        require(mode=="100644" and typ=="blob","nonregular plugin entry")
        entries[rel]=sha
    require(set(entries)==set(allow),"tracked plugin differs from allowlist")
    with tempfile.TemporaryDirectory() as td:
        temp=Path(td)
        support=["scripts/package_allowlist.json","schemas/evidence.schema.json","schemas/approval.schema.json"]
        for rel in support+allow:
            require(not Path(rel).is_absolute() and ".." not in Path(rel).parts,"unsafe path")
            dst=temp/rel; dst.parent.mkdir(parents=True,exist_ok=True); dst.write_bytes(blob(rel))
        validate(temp)
        out.parent.mkdir(parents=True,exist_ok=True)
        with zipfile.ZipFile(out,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
            for rel in sorted(allow):
                info=zipfile.ZipInfo("ceo-development-os/"+rel.removeprefix("plugin/"),(1980,1,1,0,0,0))
                info.compress_type=zipfile.ZIP_DEFLATED; info.external_attr=0o100644<<16
                z.writestr(info,(temp/rel).read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    with zipfile.ZipFile(out) as z: require(z.testzip() is None,"archive integrity")
    return commit,hashlib.sha256(out.read_bytes()).hexdigest()
if __name__=="__main__":
    a=argparse.ArgumentParser(); a.add_argument("--ref",required=True); a.add_argument("--out",type=Path,default=ROOT/"dist/ceo-development-os-2.0.0-rc.5.zip"); args=a.parse_args()
    try: print("commit, sha256:",*build(args.ref,args.out))
    except Exception as e: raise SystemExit("Packaging failed: "+str(e))
