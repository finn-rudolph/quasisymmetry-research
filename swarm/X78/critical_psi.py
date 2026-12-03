"""Tensor consistency from the actual level-six W rows at the critical tD scale.

psi_rows(model,depth) returns the first depth+1 Taylor polynomials of
(b/i) t^4 w0 E-consistency, with E=tD. A Lift model supports depth through
one, and a Two model supports depth through two. Coefficients live in the
model's polynomial ring in actual c,d,x,U,V,Z, with c,d inverted only.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from flint import fmpq as Q

from critical_lift import Lift,PARAMS
from critical_second import Two
from critical_level6 import six


def six_series(m,depth):
    """Coefficient triples of -i t^6 times the three mixed W polarizations at N=0."""
    assert depth in (0,1,2)
    names=('W40','W41','W42')
    rows=six(depth+1)
    groups={}
    for name in names:
        wt,terms=rows[name]
        assert wt==12
        table=defaultdict(lambda:m.zero)
        for (k,xp,bp,mono),co in terms:
            # The unknown quartic first appears in the fourth transverse layer.
            assert all(not v.startswith('n') for v,e in mono)
            gap=wt-k-2*sum(int(v.lstrip('Qb'))*e for v,e in mono if v.startswith('Q'))
            assert gap%2==0 and 0<=gap//2<=depth
            # Every W coefficient has the same suppressed i. Restore it in the normalization.
            assert dict(mono).get('I',0)%2==1
            coeff=Q(co.numerator,co.denominator)*m.g['x']**xp*m.g['b']**bp
            vs=[]
            for v,e in mono:
                if v=='I':
                    coeff*=(-1)**(e//2)
                elif v in PARAMS:
                    coeff*=m.g[v]**e
                else:
                    vs.extend([v]*e)
            table[(gap//2,tuple(sorted(vs)))]+=coeff
        groups[name]=table
    ej=[m.e0,m.e1]
    if depth==2:
        ej.append(m.e2)
    def field(f,k):
        return sum((f.derivative(j)*v for j,v in ej[k].items()),m.zero)
    jmax=max(int(v.lstrip('Qb')) for table in groups.values() for _,vs in table for v in vs)
    jets={}
    for label,sgn in [('Q',1),('Qb',-1)]:
        q=[m.g['c' if sgn==1 else 'd']]+[m.zero]*depth
        for j in range(jmax+1):
            jets[label+str(j)]=q
            following=[]
            for k in range(depth+1):
                val=sum((field(q[k-i],i) for i in range(k+1)),m.zero)
                if k>=1:
                    val+=((k-1-j)*m.dt-2*sgn*(m.g['c']-m.g['d']))*q[k-1]
                if k>=2:
                    val+=2*sgn*m.g['b']*q[k-2]
                following.append(m.red(val))
            q=following
    @lru_cache(None)
    def product(vs):
        if not vs:
            return [m.one]+[m.zero]*depth
        a,b=product(vs[:-1]),jets[vs[-1]]
        return [m.red(sum((a[k-i]*b[i] for i in range(k+1)),m.zero)) for k in range(depth+1)]
    result={}
    for name,table in groups.items():
        vals=[m.zero]*(depth+1)
        for (gap,vs),co in table.items():
            products=product(vs)
            for k in range(gap,depth+1):
                vals[k]+=co*products[k-gap]
        result[name]=tuple(map(m.red,vals))
    return result


def psi_rows(m,depth=1):
    """Ramification-independent regular expansion through t^depth; no substitutions in U,V,Z."""
    S=six_series(m,depth)
    # Invert X75's polarization at n=4:
    # S0=T1+T2+T3, S1=2(T3-T1), S2=-2T2 (common factor -i).
    R2=[-2*f for f in S['W42']]
    R1=[3*u+Q(3,2)*(w-v) for u,v,w in zip(S['W40'],S['W41'],S['W42'])]
    R3=[3*u+Q(3,2)*(w+v) for u,v,w in zip(S['W40'],S['W41'],S['W42'])]
    c,d,x,b=(m.g[k] for k in ('c','d','x','b'))
    ba=[(x*x-m.g['hF'])/2,-b*(2*c-x),b*b/2]
    be=[ba[0],b*(2*d-x),ba[2]]
    ej=[m.e0,m.e1]
    if depth==2:
        ej.append(m.e2)
    out=[]
    for k in range(depth+1):
        er=sum((R2[k-i].derivative(idx)*rate for i in range(k+1) for idx,rate in ej[i].items()),m.zero)
        # E(t^{-4} R_2) times t^4, including E(t^j)/t^j = j t dt.
        if k:
            er+=(k-5)*m.dt*R2[k-1]
        z=b*er-2*sum((ba[i]*(R3[k-i]-R2[k-i])+be[i]*(R2[k-i]-R1[k-i])
                     for i in range(k+1)),m.zero)
        out.append(m.red(z))
    return tuple(out)


def tests(depth):
    m=Two() if depth==2 else Lift()
    psi=psi_rows(m,depth)
    c,ic,d,id,x,g,V,Z,b=m.r.gens()[:9]
    U0=m.red((c+g)*id/8)
    V0=m.red((d-g)*ic/8)
    Z0=m.red(U0*(1-8*V0)*id/8)
    gens=list(m.r.gens());gens[5:8]=[U0,V0,Z0]
    on=lambda f:m.red(f.compose(*gens))
    cen=list(m.r.gens());cen[5:8]=[m.one/8,m.one/8,m.zero]
    center=lambda f:m.red(f.compose(*cen))
    print('Psi layer sizes',list(map(len,psi)),'leading pulled back to the full g-family',on(psi[0]),flush=True)
    assert not on(psi[0])
    print('at the g=d-c center, through first order',[center(f).factor() for f in psi[:2]],flush=True)
    for k,f in enumerate(psi):
        if k>=2:
            cc=center(f)
            print('center layer',k,'terms',len(cc),'factors',[(len(f),str(f)[:200],e) for f,e in cc.factor()[1]],flush=True)
    print('leading linear displacement at center',[(str(center(psi[0].derivative(i)).factor())) for i in (5,6,7)],flush=True)


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--depth',type=int,choices=(1,2),default=1)
    tests(ap.parse_args().depth)
