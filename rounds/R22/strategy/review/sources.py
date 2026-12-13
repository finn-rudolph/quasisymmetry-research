"""Validate the graph IDs, local evidence and pilot arithmetic used by S6 at the pinned commit."""
import re
import subprocess
import tomllib
from pathlib import Path

tracked=set(subprocess.check_output(["git","ls-tree","-r","--name-only","358b8de"],text=True).splitlines())
d=Path("rounds/R22/strategy")
source=(d/"strategy.tex").read_text()
ids=sorted(set(re.findall(r"\\id\{([0-9a-f]{8})\}",source)))
items=set()
for key in ids:
    rel="knowledge/graph/"+key+".md"
    assert rel in tracked
    g=tomllib.loads(Path(rel).read_text().split("+++")[1])
    ev=g.get("evidence",[])
    for a in ev:
        for f in a.get("files",[])+a.get("verdict_refs",[]):
            items.add(f.split(" (")[0].split("#")[0])
    print(key,g["status"],g["title"][:62].rstrip(),"/".join(sorted({a.get("grade","-") for a in ev})) or "-")
print(len(ids),"distinct graph codes in git;",len(items),"graph source paths")
for item in sorted(items):
    if item not in tracked and not any(f.startswith(item.rstrip("/")+"/") for f in tracked):
        print("inspect graph path",item)
for f in sorted(set(re.findall(r"\\file\{([^}]+)\}",source))):
    if f==".txt" or f.endswith("/") or any(t in f for t in ("<",">")): continue
    if not any(t==f or t.endswith("/"+f) for t in tracked):
        print("inspect S6 citation",f)
for script in d.glob("*.py"):
    assert str(script) in tracked and str(script.with_suffix(".txt")) in tracked
grid=lambda p:(p-1)**3*p**6
for p in [13,17,19,23,29,37]:
    residues={t*t%p for t in range(p)}
    print(p,"-1",p-1 in residues,"3",3 in residues,"grid",grid(p),"ratio",round(grid(p)/grid(19),3))
print("29, fixed k",28**2*29**6,"fixed k and nu",28*29**6,"also fixed I2",28*29**5)

additional="""
swarm/ORCH/referee_round3.md swarm/X34/result.md swarm/X34/x30/theorem.md
swarm/X34/x30/generic_verify.py swarm/X34/x30/source_audit.py swarm/X34/x30/boundary_verify.py
swarm/M23/engine.py swarm/M23/engine_p.py swarm/M23/engine_g0.py
swarm/X28/higher_order_reduction.md swarm/X28/theorem.md swarm/X31/result.md
swarm/M141/review/late/census_r.py swarm/M141/lane/census.py
swarm/M141/lane/field.py swarm/M141/brief/reduce_p.py swarm/M141/lane/lift.py
swarm/M141/review/c13b_other_kvar_Tconst.json swarm/M141/review/late/c17b_other_kvar_Tconst.json
swarm/M141/review/late/c17b_liftfail.json swarm/M141/review/late/lift_c17b_all.txt swarm/M141/review/late/r29_k2_tc.json
swarm/X82/proof.md swarm/X87/bounded.md swarm/X87/other_poles.md
swarm/X79/type/two_step.md swarm/X79/type/round_ray.md
swarm/X148/isolation.md swarm/X148/pressure.md swarm/X148/helical.md
swarm/X76/lane/result.md swarm/M134/theorem_Ap.md
rounds/R8/JOBS.md rounds/R16/JOBS.md rounds/R16/RESULTS.md rounds/R17/LANES.md
statements/AXp.md statements/AXp.dictionary.md statements/KNOWN_THEOREMS.md
PROBLEM_STATEMENT.md OPEN_QUESTIONS.md rounds/R22/aim.md
""".split()
for lane in "M35 M45 M47 M133 M134 M140 M141 M143 X71 X72 X76 X77 X79 X81 X82 X85 X87 X140 X142 X143 X144 X145 X148 X150".split():
    additional.append("swarm/"+lane+"/REVIEW.md")
additional += ["swarm/X87/REVIEW_"+n+".md" for n in ('1','2')]
additional += [str(d/f) for f in ("PROMPT.md","INBOX.md","notes.md","strategy.tex")]
additional += [s for s in tracked if s.startswith(str(d)+"/") and s.endswith((".txt",".py"))]
index=set(subprocess.check_output(["git","ls-files"],text=True).splitlines())
for f in sorted(items|set(additional)):
    pre=f.rstrip("/")+"/"
    assert all(f in pool or any(x.startswith(pre) for x in pool) for pool in (index,tracked)), f
print("git ls-files and pinned tree agree on presence of",len(items|set(additional)),"source paths")
