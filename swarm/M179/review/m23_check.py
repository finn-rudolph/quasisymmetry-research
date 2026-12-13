"""Verify the formal weight margins in the M23 engine, before imposing the jet pivots.
Use native FLINT. Discard high disk degrees before the two determinant products.
"""
from time import monotonic
from resource import RUSAGE_SELF,getrusage
import inspect,textwrap
from m23rows import General,build
from engine_p import EngineP
from flint import fmpq_mpoly_ctx

start=monotonic()
# In-memory copy. Each multiplication is followed by truncation at n-1.
# Disk degrees are nonnegative and reduction of k and nu does not affect them.
src=textwrap.dedent(inspect.getsource(EngineP.reconstruct))
for a,b in (("Wu[i]","Wv[j]"),("t1","WP[k]")):
    old=f"self.red({a} * {b})"
    assert src.count(old)==1
    src=src.replace(old,f"self.red(sum((self.hom({a},ii) * trunc({b},n-1-ii) for ii in range(n)), self.zero))")
ns={}
exec(src,ns)
General.reconstruct=ns["reconstruct"]
e,rows=build()
assert [len(v) for v in rows.values()]==[58,477,1563,8671,4324,19528]
# Euler jets u_i=E^i L, v_i=E^i z, x_i=E^i x independent (no Riccati).
names=["k","t","n","h"]+e.cnames+[a+str(i) for a in "uvx" for i in range(e.kmax+1)]
ctx=fmpq_mpoly_ctx.get(names)
g=dict(zip(names,ctx.gens()))
k,t,n,h,u,x,v=[g[a] for a in ("k","t","n","h","u0","x0","v0")]
def red(p):
    return (p%(k*t-1))%(n*h-1)
der={"k":k,"t":-t}
for a in "uvx":
    for i in range(e.kmax):
        der[a+str(i)]=g[a+str(i+1)]
def D(p):
    return red(n*k*u*sum((p.derivative(names.index(s))*w for s,w in der.items()),ctx.constant(0)))
im=dict(k0=k,L=t,k1=n*k*k*u,nu=n,nui=h,P0=n*(k*u+x),T0=n*(v+t*t))
im.update({s:g[s] for s in e.cnames})
wt=dict(k0=1,k1=2,L=-1)
for a in "PT":
    for i in range(e.kmax+1):
        wt[a+str(i)]=i+int(a=="P")
        if i and any(p.degrees()[e.idx[a+str(i)]]>0 for p in rows.values()):
            im[a+str(i)]=D(im[a+str(i-1)])
def weight(m):
    return sum(w*m[e.idx[s]] for s,w in wt.items())
for (key,p),nominal,actual in zip(rows.items(),[4,8,10,14,13,16],[4,8,9,13,12,14]):
    mon=p.to_dict()
    assert max(map(weight,mon))==nominal
    high=e.ctx.from_dict({m:c for m,c in mon.items() if weight(m)>=actual})
    assert all(s in im or a<=0 for s,a in zip(e.names,high.degrees()))
    out=red(high.compose(*(im.get(s,ctx.constant(0)) for s in e.names),ctx=ctx))
    print(key,"formal",nominal,"free Euler weight",out.degrees()[0],"expected",actual,flush=True)
    assert out.degrees()[0]==actual
print("PASS peak KiB",getrusage(RUSAGE_SELF).ru_maxrss,"seconds %.2f"%(monotonic()-start))
