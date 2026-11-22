# Last updated 2026-11-21 20:27 by X40
"""Bounded stage-9 arcs at one rational crossing sheet, without a-pivots.

Raw M25 T,D residuals are evaluated in a truncated polynomial ring. First use
dual numbers in all jet coordinates for the Jacobian, then solve a-adically
with six specified top coordinates held constant. This tests the full jet,
including affine sources. One prime/one engine: CLAIM.
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import json
import time
sys.path.insert(0, str(Path('swarm/M25').resolve()))
from pjet import Eng
from slice import setup
from flint import nmod_mat

P = 65521
ORDER = int(sys.argv[1]) if len(sys.argv)>1 else 4
LOW = dict(k1=-5071, h1=-14401, k2=-19003, g1=-31682, g2=-27849)
FREE = ['g5', 'k6', 'h6', 'g6', 'k7', 'h7']
t0 = time.monotonic()

class TruncEng(Eng):
    def __init__(self, order):
        super().__init__(P, 9, {}, [])
        self.order = order

    def trunc(self, f):
        return self.ctx.from_dict({m:c for m,c in f.to_dict().items() if sum(m)<=self.order})

    def xs_mul(self, a, b, n):
        return [self.trunc(sum((a[i]*b[d-i] for i in range(d+1)
                    if i<len(a) and d-i<len(b)), self.zero)) for d in range(n+1)]

    def s_mul(self, A, B):
        out, N = super().s_mul(A, B)
        return {m:self.trunc(f) for m,f in out.items() if not self.trunc(f).is_zero()}, N

    def impose_a1(self):
        a, k1 = self.val['a0'], self.val['k1']
        self.val['a1'] = self.trunc((self.c(28-12)+40*a+5*(a*a+self.one)-2*k1*a)*pow(2,-1,P))

    def rows(self):
        data = self.fields(9)
        return {(kind,m): f for kind in ('Th','Dn') for m,f in data[kind][0].items()}

E0 = setup(P,9,3,0,5,7,verbose=False)
for stage in range(5,10):
    E0.solve_stage(stage)
    E0.solve_core_linear()
assert E0.pending==FREE, E0.pending
assert set(E0.core)==set(LOW)

def at_point(f, top):
    vals={**{n:0 for n in E0.names}, **LOW, **dict(zip(FREE,top))}
    total=0
    for mon,c in f.to_dict().items():
        term=int(c)
        for n,e in zip(E0.names,mon):
            if e: term=term*pow(vals[n],e,P)%P
        total=(total+term)%P
    return int(total)

records=[]
for top in ([0]*6,[2,3,5,7,11,13]):
    point={n:at_point(E0.val[n],top) for n in E0.names}
    assert all(at_point(f,top)==0 for st,f in E0.conditions)
    E=TruncEng(1)
    fixed={'k0','h0','g0','a1'}
    names=[n for n in E.names if n not in fixed]
    for n in E.names:
        E.val[n]=E.c(point[n])+(E.gen[n] if n in names else E.zero)
    E.impose_a1()
    rows=E.rows()
    assert all(f.to_dict().get(tuple([0]*len(E.names)),0)==0 for f in rows.values())
    labels=[(kind,(i,j,k)) for kind in ('Th','Dn') for i in range(6)
            for j in range(6-i) for k in range(6-i-j) if (j+k)%2==1]
    def lin(f,n):
        mon=[0]*len(E.names);mon[E.ix[n]]=1
        return int(f.to_dict().get(tuple(mon),0))
    solve=[n for n in names if n!='a0' and n not in FREE]
    A=nmod_mat([[lin(rows.get(lab,E.zero),n) for n in solve] for lab in labels],P)
    aug=nmod_mat([[lin(rows.get(lab,E.zero),n) for n in solve+['a0']] for lab in labels],P)
    full=nmod_mat([[lin(rows.get(lab,E.zero),n) for n in names if n!='a0'] for lab in labels],P)
    print('TOP',top,'RAW_ROWS',len(labels),'SOLVE',len(solve),'RANK',A.rank(),
          'FIXED_A_RANK',full.rank(),'WITH_A_RANK',aug.rank(),flush=True)
    assert A.rank()==len(solve)==37 and aug.rank()==37 and full.rank()==37
    rr, rank=A.transpose().rref()
    independent=[next(j for j in range(rr.ncols()) if rr[i,j]) for i in range(rank)]
    square=nmod_mat([[A[i,j] for j in range(A.ncols())] for i in independent],P)
    inv=square.inv()
    coeffs={n:[point[n]] for n in E.names}
    history=[]
    for order in range(1,ORDER+1):
        T=TruncEng(order)
        t=T.gen['a0']
        for n in T.names:
            T.val[n]=sum((T.c(c)*t**j for j,c in enumerate(coeffs[n])),T.zero)
        T.val['a0']=t
        T.impose_a1()
        residual=T.rows()
        mon=[0]*len(T.names);mon[T.ix['a0']]=order
        b=[int(residual.get(lab,T.zero).to_dict().get(tuple(mon),0)) for lab in labels]
        assert all(lab in labels or f.is_zero() for lab,f in residual.items()), 'new raw row'
        rhs=nmod_mat(37,1,[(-b[i])%P for i in independent],P)
        answer=inv*rhs
        assert all((sum(int(A[i,j])*int(answer[j,0]) for j in range(37))+b[i])%P==0
                   for i in range(len(labels))), 'a-adic compatibility fails'
        for n in T.names:
            coeffs[n].append(0)
        coeffs['a0']=[0,1]+[0]*(order-1)
        for j,n in enumerate(solve): coeffs[n][order]=int(answer[j,0])
        # a1 is recomputed from E0; retain its complete coefficients for the record.
        T.val['k1']=sum((T.c(c)*t**j for j,c in enumerate(coeffs['k1'])),T.zero)
        T.impose_a1()
        coeffs['a1']=[int(T.val['a1'].to_dict().get(tuple(j if n=='a0' else 0 for n in T.names),0))
                       for j in range(order+1)]
        for n in T.names:
            T.val[n]=sum((T.c(c)*t**j for j,c in enumerate(coeffs[n])),T.zero)
        check=T.rows()
        assert all(f.is_zero() for f in check.values())
        history.append(order)
        print('ARC_ORDER',order,'ALL_RAW_RESIDUALS_ZERO',True,flush=True)
    # A second arithmetic path evaluates the original, UNTRUNCATED engine on
    # the resulting polynomial jets, then checks coefficients through a^ORDER.
    U=Eng(P,9,{},[])
    for n in U.names:
        U.val[n]=sum((U.c(c)*U.gen['a0']**j for j,c in enumerate(coeffs[n])),U.zero)
    direct=U.fields(9)
    assert all(not c for kind in ('Th','Dn') for f in direct[kind][0].values()
               for m,c in f.to_dict().items() if sum(m)<=ORDER)
    print('UNTRUNCATED_ENGINE_CHECK_ORDER',ORDER,True,flush=True)
    records.append(dict(prime=P,hgs=[3,5,7],top=top,coefficients=coeffs,verified_orders=history))

out=Path('swarm/X40/work/full_jet_arcs.json')
out.write_text(json.dumps({'updated':time.strftime('%Y-%m-%d %H:%M')+' by X40','records':records},indent=2,default=int)+'\n')
print('OUTPUT',out,'SECONDS',round(time.monotonic()-t0,3),flush=True)
