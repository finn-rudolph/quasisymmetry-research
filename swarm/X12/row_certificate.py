"""Direct outward compatibility-row nonextension certificate, arbitrary high jet.
C(B0)=Delta(B0.grad e_dot+B0.e_br) annihilates the level10 symbol identically.
Unlike Phi=Delta(u.gradF), C(B0)*E10 is valid off the stage9 zero set too.
"""
from rational import assemble
from newton import *
from flint import arb,ctx
from fractions import Fraction
import os
ctx.dps=100
source=sys.argv[1] if len(sys.argv)>1 else 'swarm/X3/runs/certcenter_decimal.json'
tag=sys.argv[2] if len(sys.argv)>2 else 'row_certificate'
data=json.loads(Path(source).read_text());xs=data['coefficients'][:594]
Q=SparseStage(10);S=Q.S;ri=np.flatnonzero(S.rowlev==10).tolist();rm={r:i for i,r in enumerate(ri)}
mons=S.R.mons;p6=[m for m in mons if sum(m)==6];idx={m:i for i,m in enumerate(p6)};Cs=np.zeros((3,28,235),int)
for j,r in enumerate(ri):
    name,lev,comp,mi=S.rows[r];m=mons[mi]
    axes=range(3) if name=='dot' else ([comp] if name=='br' else [])
    for k in axes:
        n=list(m);v=1
        if name=='dot':v=n[k];n[k]-=1
        if not v:continue
        for l in range(3):
            if n[l]>=2:
                mm=n.copy();mm[l]-=2;Cs[k,idx[tuple(mm)],j]+=v*n[l]*(n[l]-1)
ops=[[(k,j,int(Cs[k,i,j])) for k in range(3) for j in range(235) if Cs[k,i,j]] for i in range(28)]
free=S.R.harmonic_basis()[2];bmap=np.zeros((3,594),int)
for j in S.chi_cols:
    if S.collev[j]==1:
        m=free[S.cols[j][2]]
        for k in range(3):bmap[k,j]=m[k]
_,terms,linear=assemble(10)
exact_terms=[(rm[r],c,u,v) for (r,c,u),v in terms.items() if r in rm and c<594 and u<594 and v]
terms=[(rm[r],c,u,arb(v.numerator)/v.denominator) for (r,c,u),v in terms.items() if r in rm and c<594 and u<594 and v]
linear=[(rm[r],c,v) for r,c,v in linear if r in rm and c<594]
rec=[];t=time.time();centered=os.environ.get('X12_CENTERED','0')=='1';bounds=[];counts=[]
if centered:
    reverse=[[] for _ in ri];polys=[{} for _ in range(28)]
    for i,op in enumerate(ops):
        for k,j,v in op:reverse[j].append((i,k,v))
    for j,c,u,v in exact_terms:
        for i,k,w in reverse[j]:
            for bc in np.flatnonzero(bmap[k]):
                mon=tuple(sorted((int(bc),c,u)));polys[i][mon]=polys[i].get(mon,Fraction(0))+v*w*int(bmap[k,bc])
    assert all(not reverse[j] for j,c,v in linear)
    xc=[arb(str(v)) for v in xs];bc=[sum(int(bmap[k,j])*xc[j] for j in np.flatnonzero(bmap[k])) for k in range(3)]
    raw=[arb(0) for _ in ri]
    for r,c,u,v in terms:raw[r]+=v*xc[c]*xc[u]
    for i,poly in enumerate(polys):
        p0=arb(0);grad={};quad={};third=arb(0);count=0
        for m,v in poly.items():
            if not v:continue
            count+=1;a=arb(v.numerator)/v.denominator;p0+=a*xc[m[0]]*xc[m[1]]*xc[m[2]];third+=abs(a)
            for k in range(3):
                others=[l for l in range(3) if l!=k]
                grad[m[k]]=grad.get(m[k],arb(0))+a*xc[m[others[0]]]*xc[m[others[1]]]
                pair=tuple(m[l] for l in others);quad[pair]=quad.get(pair,arb(0))+a*xc[m[k]]
        coeff={};slope=arb(0)
        for k,j,v in ops[i]:coeff[j]=coeff.get(j,arb(0))+v*bc[k];slope+=abs(v)*sum(abs(int(z)) for z in bmap[k])
        direct=sum(v*raw[j] for j,v in coeff.items());assert abs(p0-direct).upper()<arb('1e-60')
        bounds.append((p0,sum(abs(v) for v in grad.values()),sum(abs(v) for v in quad.values()),third,sum(abs(v) for v in coeff.values()),slope));counts.append(count)
    print('CENTERED exact cubic counts',counts,'center comparison PASSED',flush=True)
radii=['1e-40','1e-25','1e-15','1e-12','1e-11','1e-10','2e-10','5e-10','1e-9','1e-6','1e-3','2e-3','5e-3','1e-2','2e-2','5e-2','1e-1','2e-1','5e-1','9e-1']
for radius in radii:
    rho=arb(radius)
    if not centered:
        x=[arb(str(v),radius) for v in xs];b=[arb(0) for _ in ri]
        for r,c,u,v in terms:b[r]+=v*x[c]*x[u]
        for r,c,v in linear:b[r]+=v*x[c]
        B=[sum(int(bmap[k,i])*x[i] for i in np.flatnonzero(bmap[k])) for k in range(3)]
    results=[]
    for i,op in enumerate(ops):
        if centered:
            p0,g,h,t3,n0,n1=bounds[i];error=rho*g+rho**2*h+rho**3*t3
            val=p0+arb(0,error.upper());norm=(n0+rho*n1).upper()
        else:
            coeff={}
            for k,j,v in op:coeff[j]=coeff.get(j,arb(0))+v*B[k]
            val=sum(v*b[j] for j,v in coeff.items());norm=sum(abs(v) for v in coeff.values())
        if not val.contains(0):
            bound=abs(val)/norm
            results.append((float(bound.lower()),i,bound,val,norm))
    best=max(results,key=lambda a:a[0]) if results else None
    if best is not None:assert best[2].lower()>0
    row=dict(radius=radius,excludes_extension=best is not None,number_nonzero_rows=len(results),
             lower_bound=None if best is None else str(best[2]),coefficient=None if best is None else list(p6[best[1]]),
             obstruction=None if best is None else str(best[3]),row_l1=None if best is None else str(best[4]))
    if best is not None:row.update(certified_lower_endpoint=str(best[2].lower()),obstruction_lower=str(best[3].lower()),obstruction_upper=str(best[3].upper()))
    rec.append(row);print(json.dumps(row),flush=True)
assert rec[0]['excludes_extension']
if centered and source=='swarm/X3/runs/certcenter_decimal.json':
    chosen=next(r for r in rec if r['radius']=='1e-2')
    assert chosen['excludes_extension'] and arb(chosen['certified_lower_endpoint'])>arb('3.276')
out=dict(source=source,precision_digits=ctx.dps,method='exact cubic expansion and centered Taylor bounds' if centered else 'natural interval evaluation',term_counts=counts,
         scope='all594 lower raw coefficients in infinity box; arbitrary new186',results=rec,seconds=time.time()-t)
if centered:
    out['taylor_bounds']=[dict(monomial=list(p6[i]),center=str(a[0]),linear_sum=str(a[1]),quadratic_sum=str(a[2]),cubic_sum=str(a[3]),row_norm_center=str(a[4]),row_norm_slope=str(a[5])) for i,a in enumerate(bounds)]
Path('swarm/X12/runs',tag+'.json').write_text(json.dumps(out,indent=2));print('ROW CERTIFICATE PASSED',flush=True)
