# Last updated 2026-11-27 14:32 by X49
"""Restrict the rerun X47 fans to the bounded-core k3v0 pole sectors."""
import re
import ast
from pathlib import Path

def records(file,prefix):
    re_row=r"\(\(([0-9, ()]+)\)\)"
    for line in Path(file).read_text().splitlines():
        if not line.startswith(prefix):
            continue
        left=line.index("((")
        level=0
        for loc in range(left,len(line)):
            level+=int(line[loc]=="(")-int(line[loc]==")")
            if level==0:
                right=loc+1
                break
        rays=ast.literal_eval(line[left:right])
        value=line[right:].strip().removeprefix("boundary ").split(" ",1)[0]
        if value not in {"-1","0","1","2","3","4","5"}:
            raise ValueError(value)
        yield rays,int(value),line

def open_meets(rays,a,b):
    # Relative interior meets a(w)>=0 and b(w)>0.
    vals=[a(w) for w in rays]
    if not any(x>0 for x in vals) and any(x<0 for x in vals):
        return False
    cand=[b(w) for w,c in zip(rays,vals) if c>=0]
    for i,(u,x) in enumerate(zip(rays,vals)):
        for v,y in zip(rays[i+1:],vals[i+1:]):
            if x*y<0:
                cand.append(abs(y)*b(u)+abs(x)*b(v))
    return any(x>0 for x in cand)

a=lambda r:r[1]-r[0]
b=lambda r:r[0]-r[2]
normal=list(records("swarm/X49/scratch/rerun_hszfan.txt","normal"))
selected=[(d,text) for rays,d,text in normal if open_meets(rays,a,b)]
print("bounded z-shift, v(z-c)<v(h)<=v(s)",len(selected),
      "survivors",sum(d>=0 for d,_ in selected),flush=True)
for d,txt in selected:
    if d>=0:
        print(txt[:180])
strict=list(records("swarm/X49/scratch/rerun_hsover.txt","nonzero b"))
selected=[(d,text) for rays,d,text in strict if any(b(r)>0 for r in rays)]
print("strict b/s pole chart v(b/s)<v(H)",len(selected),
      "survivors",sum(d>=0 for d,_ in selected),flush=True)
for d,txt in selected:
    if d>=0:
        print(txt[:180])
