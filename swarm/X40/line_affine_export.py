# Last updated 2026-11-21 20:28 by X40
"""Actual stage-9 arc: raw M25 lower Jacobian, stage10 map and affine source.

Freeze (h,g,s,a,k0) and the five retained low coordinates at each point of the
arc. This relative fibre is explicitly different from X39's low-four-jet cut.
All field products use F_p[epsilon]/epsilon^(ORDER+1) with square-zero jet
variations. The affine source is computed too. No solving or saturation here.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import json
import subprocess
import time
sys.path.insert(0,str(Path('swarm/M25').resolve()))
from pjet import Eng
from flint import nmod_mat

root=Path('swarm/X40')
record=json.loads((root/'work/full_jet_arcs.json').read_text())['records'][0]
P=record['prime']; ORDER=max(record['verified_orders'])
low={'k1','h1','k2','g1','g2'}
t0=time.monotonic()

class ArcDual(Eng):
    def __init__(self):
        super().__init__(P,10,{},[],extra_vars=['eps'])
        self.ei=self.ix['eps']
    def trunc(self,f):
        return self.ctx.from_dict({m:c for m,c in f.to_dict().items()
                                  if m[self.ei]<=ORDER and sum(m)-m[self.ei]<=1})
    def xs_mul(self,a,b,n):
        return [self.trunc(sum((a[i]*b[d-i] for i in range(d+1)
                if i<len(a) and d-i<len(b)),self.zero)) for d in range(n+1)]
    def s_mul(self,A,B):
        out,N=super().s_mul(A,B)
        ans={m:self.trunc(f) for m,f in out.items()}
        return {m:f for m,f in ans.items() if not f.is_zero()},N

E=ArcDual(); eps=E.gen['eps']
frozen={'k0','h0','g0','a0','a1'}|low
unknowns=[n for n in E.names if n!='eps' and n not in frozen]
for n in E.names:
    if n=='eps':continue
    coeff=record['coefficients'].get(n,[0])
    E.val[n]=sum((E.c(c)*eps**j for j,c in enumerate(coeff)),E.zero)
    if n in unknowns:E.val[n]+=E.gen[n]
fields=E.fields(10)
lower=[(kind,(i,j,k)) for kind in ('Th','Dn') for i in range(6)
       for j in range(6-i) for k in range(6-i-j) if (j+k)%2==1]
later=[(kind,(i,j,6-i-j)) for kind in ('Th','Dn') for i in range(7)
       for j in range(7-i) if (6-i)%2==1]

def coefficients(labels):
    matrices=[[[0 for n in unknowns] for lab in labels] for _ in range(ORDER+1)]
    source=[[0 for lab in labels] for _ in range(ORDER+1)]
    index={E.ix[n]:j for j,n in enumerate(unknowns)}
    for i,(kind,m) in enumerate(labels):
        f=fields[kind][0].get(m,E.zero)
        for mon,c in f.to_dict().items():
            exponent=mon[E.ei]
            cols=[index[j] for j,e in enumerate(mon) if e and j!=E.ei]
            assert len(cols)<=1
            if cols:matrices[exponent][i][cols[0]]=int(c)
            else:source[exponent][i]=int(c)
    return matrices,source

Bm,bs=coefficients(lower);Pm,b=coefficients(later)
assert all(not c for v in bs for c in v),'Arc is not a stage9 solution'
B0=nmod_mat(Bm[0],P);P0=nmod_mat(Pm[0],P)
joint=nmod_mat(Bm[0]+Pm[0],P)
affine=nmod_mat([r+[0] for r in Bm[0]]+[r+[v] for r,v in zip(Pm[0],b[0])],P)
print('POINT',record['hgs'],'PRIME',P,'ARC_ORDER',ORDER,flush=True)
print('RAW_LOWER_ROWS',len(lower),'RAW_LATER_ROWS',len(later),'VARIABLES',len(unknowns),flush=True)
print('LOWER_RANK',B0.rank(),'POOLED_RANK',joint.rank(),'IMAGE_RANK',joint.rank()-B0.rank(),
      'AFFINE_POOLED_RANK',affine.rank(),flush=True)
print('LOWER_AFFINE_RESIDUAL_ALL_ORDERS_ZERO',True,flush=True)
out=root/'work/line_affine_matrices.json'
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
out.write_text(json.dumps(dict(updated=stamp+' by X40',prime=P,order=ORDER,unknowns=unknowns,
                              lower_labels=lower,later_labels=later,B=Bm,P=Pm,b=b),separators=(',',':'))+'\n')
print('OUTPUT',out,'BYTES',out.stat().st_size,'SECONDS',round(time.monotonic()-t0,3),flush=True)
