"""The selected position valuation in characteristic zero, with all seven lower profiles symbolic."""
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path
import sys
import sympy as sp

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'X64'/'lane'))
from r4_mod import INV, PARAM, ROOT
import json


def main():
    names=('a','u','v','e','t','c','d',*PARAM)
    syms=sp.symbols(' '.join(names))
    a,u,v,e,t,c,d=syms[:7]
    weight=(0,-29,-113,-149,7,29,113)+(0,)*len(PARAM)
    raw=json.loads((ROOT/'r4_exact.json').read_text())

    def term(value=1,**exponents):
        return {tuple(exponents.get(s,0) for s in names):Fraction(value)}

    def add(*rows):
        out=defaultdict(Fraction)
        for row in rows:
            for key,vv in row.items():out[key]+=vv
        return {k:v for k,v in out.items() if v}

    def scale(row,co=1,**powers):
        offset=next(iter(term(**powers)))
        return {tuple(k+x for k,x in zip(key,offset)):value*co for key,value in row.items()}

    def transport(label,imag=0):
        out=defaultdict(Fraction)
        for nn,dd,mon in raw[label]:
            p=defaultdict(int)
            for x,n in mon:
                if x in INV:p[INV[x]]-=n
                else:p[x]+=n
            # K=1, Kb=1/t, g=a, gb=a/t+1, Q=tc, Qb=d/t, J=cd*e/i.
            iorder=(p['I']-p['J']+imag)%4
            assert iorder in (0,2)
            coef=Fraction(nn if iorder==0 else -nn,dd)
            q=p['Q0']+p['Q1']; bq=p['Qb0']+p['Qb1']; jj=p['J']
            for ka in range(p['gb0']+1):
                key=(p['g0']+ka,p['Q1'],p['Qb1'],jj,q-bq-p['Kb0']-ka,
                     q+jj,bq+jj,*(p[s] for s in PARAM))
                out[key]+=comb(p['gb0'],ka)*coef
        return {k:v for k,v in out.items() if v}

    def first(row):
        val=lambda key:sum(x*y for x,y in zip(key,weight))
        low=min(map(val,row))
        head=sum(sp.Rational(co.numerator,co.denominator)*sp.prod(s**i for s,i in zip(syms,key))
                 for key,co in row.items() if val(key)==low)
        return low,sp.factor(head)

    qq=scale(transport('Q2'),t=-1,c=-1)
    qb=scale(transport('Qb2'),t=1,d=-1)
    du=add(qq,term(-1,u=2))
    dv=add(qb,term(-1,v=2))
    de=add(scale(qq,Fraction(1,2),v=1),scale(qb,Fraction(-1,2),u=1),
           scale(transport('ImQQ3',1),c=-1,d=-1),term(-1,e=1,u=1),term(-1,e=1,v=1))
    da=add(term(hF=1),term(-1,a=2),term(-2,t=1,c=1))
    dt=add(term(-2,t=1,a=1),term(-1,t=2),term(2,t=1,c=1),term(2,t=1,d=1))
    dc=add(term(c=1,u=1),term(t=1,c=1),term(2,c=2),term(-2,c=1,d=1))
    dd=add(term(d=1,v=1),term(-1,d=1,t=1),term(-2,c=1,d=1),term(2,d=2))
    heads=[first(row) for row in (da,du,dv,de,dt,dc,dd)]
    orders=[val-old for (val,_),old in zip(heads,weight)]
    low=min(orders)
    active={j:f for j,((_,f),order) in enumerate(zip(heads,orders)) if order==low}
    assert set(active)=={1,3}
    P=sp.expand(t*c*d*active[1]); assert sp.diff(P,e)==t*c*d
    dp=lambda f:sp.factor(sum(active[j]*sp.diff(f,syms[j]) for j in active))
    lam=sp.factor(dp(P)/P)
    free=sp.factor(active[3]/P)
    xi_order,xhead=first(transport('Xi'))
    A=sp.factor(xhead/P)
    print('field degree increments',orders,'Xi order',xi_order,flush=True)
    print('P',P,flush=True)
    print('D0(u)/P',sp.factor(active[1]/P),'D0(e)/P',free,'D0(P)/P',lam,flush=True)
    print('initial Xi/P',A,flush=True)
    assert e not in free.free_symbols and u not in free.free_symbols
    assert lam and not dp(lam) and A and not dp(A)
    assert sp.factor(8*t*d*lam)==1
    h,hff,o,g=syms[7:11]
    expected=t*c*d*e+(c*u+d*v+(o-4)*a*a+2*h*g*a+hff-5*h)/16
    assert sp.expand(P-expected)==0 and sp.factor(A-v/d)==0
    assert sp.factor(16*c*d*d*t*t*free)==1 and low==-120 and xi_order==-226


if __name__=='__main__':
    main()
