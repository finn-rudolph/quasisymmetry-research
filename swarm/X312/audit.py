"""Check lane links, tables and display boundaries. Read only."""
from pathlib import Path
import sys
import re
import traceback
from urllib.parse import unquote

home=Path("swarm/X312")
skip={"BRIEF.md","BRIEF_NOTES.md","INBOX.md"}
bad=[]
notes=[]

def anchor(x):
    return re.sub(r'[^\w -]','',x.lower()).replace(" ","-")

def headings(f):
    ans=set()
    for line in f.read_text().splitlines():
        if line.startswith("#"):
            s=line.lstrip("# ").rstrip()
            s=re.sub(r"\[([^]]*)\]\([^)]*\)",r"\1",s)
            key=anchor(s)
            if key in ans:
                n=1
                while key+"-"+str(n) in ans:n+=1
                key+="-"+str(n)
            ans.add(key)
    return ans

def check(f):
    at=None
    code=display=False
    nlink=0
    data=f.read_text()
    for i,line in enumerate(data.splitlines(),1):
        where=f"{f.name}#{i}"
        if line.startswith(("~~~","```")):
            code=not code
            continue
        if code:continue
        if line.strip().startswith("$$"):
            display=not display
            if line.strip().endswith("$$") and len(line.strip())>2:
                display=not display
            continue
        if display:continue
        prose=re.sub("`[^`]+`","",line)
        if prose.count("$")%2:
            bad.append((where,"unpaired dollar",prose[:100]))
        if line.startswith("|"):
            cols=len(re.findall(r"(?<!\\)\|",line))
            if at is None: at=cols
            if at!=cols:
                bad.append((where,"table expected",at,"got",cols))
        else:
            at=None
        if f.name!="NOTES.md":
            plain=re.sub(r"\$[^$]*\$","",prose)
            if ";" in plain or re.search(r":(\s|$)",plain):
                notes.append((where,"punctuation",plain[:72]))
        for s in re.findall(r"\[[^\]]+\]\(([^)]+)\)",prose):
            if s.startswith(("http:","https:")):continue
            nlink+=1
            base,_,ref=unquote(s).partition("#")
            target=(f.parent/base if base else f).resolve()
            if not target.is_file():
                bad.append((where,"missing",s))
            elif ref:
                if ref.startswith("L") and (match:=re.fullmatch(r"L(\d+)(?:-L?(\d+))?",ref)):
                    n=len(target.read_text().splitlines())
                    if any(int(i)>n for i in match.groups() if i):
                        bad.append((where,"line missing",s))
                elif ref not in headings(target):
                    bad.append((where,"anchor",s))
    if code or display:bad.append((f.name,"unclosed block"))
    print(f.name,"lines",len(data.splitlines()),"links",nlink)
    return nlink

def run():
    n=sum(check(f) for f in sorted(home.glob("*.md")) if f.name not in skip)
    print("links",n,"failures",len(bad),"manual notes",len(notes))
    for z in bad+notes:print(*z)
    if bad:raise ArithmeticError("Fix document checks above.")
    print("PASS.")

if __name__=="__main__":
    try:run()
    except Exception:
        traceback.print_exc()
        print("FAIL. Document checks incomplete or failed.")
        sys.exit(3)
