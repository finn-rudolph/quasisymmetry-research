# Last updated 2026-11-27 00:22 by X47
"""Normalized stage-9 native chart at 65521, including the t and z guards."""
import sys
from scaled import scale,polynomials
from qslib import msolve
_,_,ps=polynomials(sys.argv[1])
ctx,qs=scale(ps)
p=int(sys.argv[3]) if len(sys.argv)>3 else 65521
vs=['v','u','t','z','iv']
def exp(m):
    t,u,v,z=m
    return (int(v)*4,int(u)*2,int(t)*2,int(z),0)
rows=[{exp(m):int(c.p)*pow(int(c.q),-1,p)%p for m,c in f.terms()} for f in qs[:-1]]
z=ctx.gen(3);t=ctx.gen(0)
guard=t*z*(8*z-1)*(24*z-1)*(32*z-1)
row={exp(m)[:-1]+(4,):int(c.p)*pow(int(c.q),-1,p)%p for m,c in guard.terms()}
row[(0,)*5]=-1; rows.append(row)
info=msolve.write_input(sys.argv[2],rows,p,vs,keep_unused=True)
ans=msolve.run_msolve(sys.argv[2],mode='g2',threads=4,cores='4-7',linalg=44,max_pairs=300,timeout=180,max_rss_gb=2.7)
print(info.sha256,ans.summary(),flush=True)
if not ans.answer.ok or not ans.answer.is_unit: raise SystemExit(3)
