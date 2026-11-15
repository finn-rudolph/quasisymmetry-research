"""Direct outward compatibility-row nonextension certificate, arbitrary high jet.
C(B0)=Delta(B0.grad e_dot+B0.e_br) annihilates the level10 symbol identically.
Unlike Phi=Delta(u.gradF), C(B0)*E10 is valid off the stage9 zero set too.
"""
from rational import assemble
from newton import *
from flint import arb,ctx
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
terms=[(rm[r],c,u,arb(v.numerator)/v.denominator) for (r,c,u),v in terms.items() if r in rm and c<594 and u<594 and v]
linear=[(rm[r],c,v) for r,c,v in linear if r in rm and c<594]
rec=[];t=time.time()
for radius in ['1e-40','1e-25','1e-15','1e-9','1e-6','1e-3','1e-2','1e-1','2e-1','5e-1','9e-1']:
    x=[arb(str(v),radius) for v in xs];b=[arb(0) for _ in ri]
    for r,c,u,v in terms:b[r]+=v*x[c]*x[u]
    for r,c,v in linear:b[r]+=v*x[c]
    B=[sum(int(bmap[k,i])*x[i] for i in np.flatnonzero(bmap[k])) for k in range(3)]
    results=[]
    for i,op in enumerate(ops):
        coeff={}
        for k,j,v in op:coeff[j]=coeff.get(j,arb(0))+v*B[k]
        val=sum(v*b[j] for j,v in coeff.items());norm=sum(abs(v) for v in coeff.values())
        if not val.contains(0):
            bound=abs(val)/norm
            results.append((float(bound.lower()),i,bound,val,norm))
    best=max(results,key=lambda a:a[0]) if results else None
    row=dict(radius=radius,excludes_extension=best is not None,number_nonzero_rows=len(results),
             lower_bound=None if best is None else str(best[2]),coefficient=None if best is None else list(p6[best[1]]),
             obstruction=None if best is None else str(best[3]),row_l1=None if best is None else str(best[4]))
    rec.append(row);print(json.dumps(row),flush=True)
assert rec[0]['excludes_extension']
out=dict(source=source,precision_digits=ctx.dps,scope='all594 lower raw coefficients in infinity box; arbitrary new186',results=rec,seconds=time.time()-t)
Path('swarm/X12/runs',tag+'.json').write_text(json.dumps(out,indent=2));print('ROW CERTIFICATE PASSED',flush=True)
