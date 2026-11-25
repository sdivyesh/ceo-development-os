"""Explicit static validation; no runtime claims."""
import json, re, sys
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator, FormatChecker
ROOT=Path(__file__).resolve().parents[1]
EXPECTED={"ceo-coach","development-planner","executive-simulator","development-memory","coach-review"}
def require(condition,message):
    if not condition: raise ValueError(message)
def validate(root=ROOT):
    root=Path(root); p=root/"plugin"
    allow=json.loads((root/"scripts/package_allowlist.json").read_text())
    require(isinstance(allow,list) and len(set(allow))==len(allow),"invalid allowlist")
    actual=[]
    for x in p.rglob("*"):
        require(not x.is_symlink(),"symlink: "+str(x))
        if x.is_file(): actual.append(x.relative_to(root).as_posix())
    require(set(actual)==set(allow),"unexpected or missing plugin files")
    m=json.loads((p/"plugin.json").read_text())
    require(m.get("$schema")=="https://agent-plugins.org/schemas/1.0.0/plugin.schema.json","manifest schema")
    require(m.get("name")=="ceo-development-os","manifest name")
    require(isinstance(m.get("version"),str) and re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-(?:0|[1-9]\d*|[0-9A-Za-z-]*[A-Za-z-][0-9A-Za-z-]*)(?:\.(?:0|[1-9]\d*|[0-9A-Za-z-]*[A-Za-z-][0-9A-Za-z-]*))*)?",m["version"]),"version")
    i=m["extensions"]["com.openai"]["interface"]
    for k in ("displayName","shortDescription","longDescription","developerName","category"):
        require(isinstance(i.get(k),str) and bool(i[k].strip()),"interface "+k)
    require(len(i["shortDescription"])<=30 and i["category"]=="Productivity","listing")
    require(isinstance(i.get("capabilities"),list) and all(isinstance(v,str) and v.strip() for v in i["capabilities"]),"capabilities")
    skills=list(p.glob("skills/*/SKILL.md"))
    require({x.parent.name for x in skills}==EXPECTED,"skill set")
    for x in skills:
        s=x.read_text(); require(s.startswith("---\n") and s.count("---")>=2,"frontmatter")
        a=yaml.safe_load(s.split("---",2)[1])
        require(isinstance(a,dict) and a.get("name")==x.parent.name and isinstance(a.get("description"),str) and bool(a["description"].strip()),"skill metadata: "+x.parent.name)
        for match in re.findall(r"\]\((references/[^)]+)\)|(?<![\w/])(\.\./ceo-coach/references/[A-Z_]+\.md)",s):
            target=(x.parent/(match[0] or match[1])).resolve()
            require(target.is_relative_to(p.resolve()) and target.is_file(),"reference: "+str(target))
    canonical=(p/"skills/development-planner/references/COMPETENCY_MODEL.md").read_text()
    domains="\n".join(line for line in canonical.splitlines() if line.startswith("- "))
    require([line.split(":")[0][2:] for line in domains.splitlines()]==["Strategy","Commercial","Leadership","Judgment","Executive effectiveness","Intellectual breadth"],"canonical domain set")
    for skill in ("ceo-coach","development-planner"):
        content=(p/"skills"/skill/"SKILL.md").read_text()
        marker="<!-- CANONICAL_DOMAINS_BEGIN -->\n"+domains+"\n<!-- CANONICAL_DOMAINS_END -->"
        require(content.count(marker)==1,"canonical fallback drift: "+skill)
    policy_start="<!-- INTELLECTUAL_POLICY_BEGIN -->"
    policy_end="<!-- INTELLECTUAL_POLICY_END -->"
    policy_paths=["ceo-coach/SKILL.md","ceo-coach/references/COACHING_CHARTER.md","ceo-coach/references/SESSION_ORCHESTRATION.md","development-planner/SKILL.md"]
    policies=[]
    for rel in policy_paths:
        content=(p/"skills"/rel).read_text()
        require(content.count(policy_start)==1 and content.count(policy_end)==1,"intellectual policy markers: "+rel)
        policies.append(content.split(policy_start)[1].split(policy_end)[0])
    require(all(x==policies[0] for x in policies),"intellectual policy drift")
    require((root/"docs/PROJECT_INSTRUCTIONS_ADDENDUM.md").read_text().strip() .startswith((policy_start+policies[0]+policy_end).strip()),"project policy drift") if (root/"docs/PROJECT_INSTRUCTIONS_ADDENDUM.md").exists() else None
    hs="<!-- HOLISTIC_POLICY_BEGIN -->"
    he="<!-- HOLISTIC_POLICY_END -->"
    holistic=[]
    for rel in policy_paths:
        content=(p/"skills"/rel).read_text()
        require(content.count(hs)==1 and content.count(he)==1,"holistic policy markers: "+rel)
        holistic.append(content.split(hs)[1].split(he)[0])
    require(all(x==holistic[0] for x in holistic),"holistic policy drift")
    project=root/"docs/PROJECT_INSTRUCTIONS_ADDENDUM.md"
    if project.exists():
        require(project.read_text().strip()==(policy_start+policies[0]+policy_end+"\n\n"+hs+holistic[0]+he).strip(),"project holistic policy drift")
    for x in p.rglob("*.yaml"): require(isinstance(yaml.safe_load(x.read_text()),dict),"yaml "+str(x))
    for n in ("evidence","approval"):
        x=root/"schemas"/(n+".schema.json")
        y=p/"skills/development-memory/references"/x.name
        require(x.read_bytes()==y.read_bytes(),"schema drift "+n)
        Draft202012Validator.check_schema(json.loads(x.read_text()))
    for x in (root/"tests/fixtures").glob("*.json"):
        n=x.name.split(".")[0]; valid=".valid." in x.name
        v=Draft202012Validator(json.loads((root/"schemas"/(n+".schema.json")).read_text()),format_checker=FormatChecker())
        require(v.is_valid(json.loads(x.read_text()))==valid,"fixture "+x.name)
    print("Static structure and schema fixtures passed; runtime pending.")
if __name__=="__main__":
    try: validate()
    except Exception as e: sys.exit("Validation failed: "+str(e))
