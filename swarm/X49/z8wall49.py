# Last updated 2026-11-27 14:19 by X49
"""Test whether the finite z=1/8 centres extend along h=0."""
import argparse
from pathlib import Path

from flint import fmpq_mpoly_ctx
from qslib import singular
from raw49 import load_raw,P,j48
from scaled49 import load_partial
from lower49 import level

p=argparse.ArgumentParser()
p.add_argument("--q",action="store_true")
p.add_argument("--timeout",type=int,default=90)
a=p.parse_args()
C,G,_=load_raw()
F=load_partial(C,G,6)
names=[n for n in G if 0<level(n)<6]+["g1","ig"]
R=fmpq_mpoly_ctx.get(tuple(names),ordering="degrevlex")
N=dict(zip(names,R.gens()))
z=N["k3v3"]
vals=[N.get(n,R.constant(0)) for n in G]
vals[list(G).index("s")]=(2*z-16*z*z)*N["ig"]
rows=[]
for f in F:
    f=f.subs({"h":0})
    if f:
        g=f.compose(*vals,ctx=R)
        if g:
            rows.append(g)
assert all(int(c.q)%P for f in rows for c in f.coeffs())
print("h=0 with s eliminated",len(rows),sum(map(len,rows)),flush=True)
names.remove("k3v3")
prime=0 if a.q else P
sc=[singular.ring(prime,names,params=["k3v3"],name="r0"),
    singular.ideal(rows,char=prime) if prime else singular.ideal(rows),
    'ideal J=I,ig*g1-1;option(redSB);ideal B=std(J);',
    singular.emit("dim","dim(B)"),singular.emit("length","vdim(B)"),
    singular.emit("size","size(B)"),
    'if(dim(B)==0){ideal F=eliminate(B,'+'*'.join(n for n in names if n!="g1")+');'+
    singular.emit("eliminant","string(F[1])")+'}']
res=singular.run("\n".join(sc),cores="4-7",timeout=a.timeout,max_rss_gb=2.6)
if not res.ok:
    print(res.summary(),res.reason,flush=True)
    raise SystemExit(3)
core=res.values
print(res.summary(),{k:v for k,v in core.items() if k!="eliminant"},flush=True)
if "eliminant" in core:
    from hashlib import sha256
    out=Path(f"swarm/X49/scratch/z8_h0_{prime}.txt")
    out.write_text(core["eliminant"]+"\n")
    print("eliminant sha256",sha256(out.read_bytes()).hexdigest(),flush=True)
