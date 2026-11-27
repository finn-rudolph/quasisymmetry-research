# Last updated 2026-11-27 00:34 by X47
"""Eliminate the residual sheet variables in the z-unit g-face necessary equations."""
from pathlib import Path
import sys
from qslib import msolve,singular
from functools import reduce
from flint import nmod_mpoly_ctx
pin=msolve.parse_input(Path(sys.argv[1]).read_text())
assert pin.variables==['Y','z','h','s','iv'] or tuple(pin.variables)==('Y','z','h','s','iv')
ix=[0,1,4,2,3]
vs=[pin.variables[i] for i in ix]
ps=[{tuple(m[i] for i in ix):c for m,c in f.items()} for f in pin.polys]
info=msolve.write_input(sys.argv[2],ps,65521,vs,keep_unused=True)
ans=msolve.run_msolve(sys.argv[2],mode='g2',elim=3,elim_drl=2,linalg=2,threads=4,timeout=100,max_rss_gb=2.6,max_pairs=300)
print(info.sha256,ans.summary(),flush=True)
if not ans.answer.ok:raise SystemExit(3)
polys=ans.answer.elimination_ideal()
R=nmod_mpoly_ctx.get(('h','s'),65521,ordering='degrevlex')
F=[]
for f in polys:
    original=msolve.parse_polynomial(f,vs)
    F.append(R.from_dict({tuple(m[3:]):int(c) for m,c in original.items()}))
g=reduce(lambda f,b:f.gcd(b),F)
print('projected polynomials',len(F),'terms and degrees',[(len(q),tuple(map(int,q.degrees()))) for q in F][:18],flush=True)
print('gcd factors',[(str(q) if len(q)<65 else (len(q),tuple(map(int,q.degrees()))),int(k)) for q,k in g.factor()[1]],flush=True)
best=min(F,key=len)
print('shortest projected relation',str(best)[:900],flush=True)
