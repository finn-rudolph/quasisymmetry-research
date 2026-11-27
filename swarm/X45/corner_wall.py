# Last updated 2026-11-26 22:54 by X45
"""The finite h=g=0 wall with b and g²t/kappa bounded and eta bounded."""
from audit import load,parts,FREE,LANE,P
from flint import nmod_mpoly_ctx, Ordering
from qslib import msolve
import sys
sys.path.insert(0,str(LANE.parent/'M40'))
from m40_red import reduce_ff,_coeffs_in,_strip_units
names,ctx,rows,om=load()
v,F,k,p3,p5,dk,dl,cf=parts(names,ctx,rows,om)
ns=[n for n in names if n.startswith('e') and int(n[1])<=8 and n not in FREE+('e7_1','e7_5')]+['ps']
ix=[names.index(n) for n in ns]
rm=set(range(len(names)))-set(ix)
dst=nmod_mpoly_ctx.get(ns+['tau'],P,Ordering.degrevlex)
tau=dst.gens()[-1]
def zero(f):
    return dst.from_dict({tuple(m[i] for i in ix)+(0,):int(c.p)*pow(int(c.q),-1,P)%P
                          for m,c in f.to_dict().items() if all(not m[i] for i in rm)})
g=v['pg']
eq=[zero(f)-30*tau*zero(cf(dl(f),1)) for lab,f in rows.items() if lab[0]<10]
X=-18*v['e3_0']*v['ps']-v['e3_3']
for f,slope in zip(F[:3],(0,0,1200)):
    eq.append(zero(f)+tau*zero(cf(k*dk(f)-30*g*dl(f),2)+slope*X))
R=reduce_ff(eq,dst,units=('ps',),param_pivots=False)
assert not R['guards']
zz=zero(k)
idx=list(dst.names()).index
for name,num,pv in R['elim']:
    j=idx(name); d=zz.degrees()[j]
    if d:
        zz=sum(c*num**i*pv**(d-i) for i,c in _coeffs_in(zz,j,dst).items())
        zz=_strip_units(zz,[idx('ps')],dst)
var=dst.gens()
used=[n for n in dst.names() if any(f.degrees()[idx(n)]>0 for f in R['polys']+[zz,var[idx('ps')]])]
path=LANE/'scratch'/'corner_wall.ms'
out=msolve.write_input(path,R['polys'],P,used,guards=[var[idx('ps')],zz])
print('input',out.sha256,'bytes',out.nbytes,flush=True)
if '--generate-only' in sys.argv:
    sys.exit(0)
for name,inp in [('sample',msolve.extend_input(path,LANE/'scratch'/'corner_wall_s7.ms',['ps-7']).path),('all',path)]:
    rr=msolve.run_msolve(inp,mode='g2',linalg=2,threads=4,timeout=105,max_rss_gb=2.6)
    print(name,rr.summary(),rr.input_sha256,rr.answer.vdim() if rr.answer.status!=msolve.NO_ANSWER else rr.answer.reason,flush=True)
