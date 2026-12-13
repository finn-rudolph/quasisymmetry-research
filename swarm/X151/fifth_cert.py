"""Level-five classification, bounded curvature poles.
Fresh run using the X87 polynomial exporter. No scratch reads or GB calls.
See level5.md for the equations on the compact curve.
"""
import sympy as sy
from sympy import Rational as rat
from flint import fmpq
from speed import raw, group
from reduced import reduce, step
from pole7 import lower
from zero_norm import coeff,J
from bounded5 import Slow
from slow_res import get,Elim,eliminate
from indicial import fac

def equations():
    r,rows=raw(4)
    flip='nu ni b11 c21 c03 e13 e31 j2 j4 I2 I4 I6'.split()
    change=[(-1 if k in flip or k.startswith('T') else 1)*r.g[k] for k in r.names]
    for name,f in rows.items():
        z=f.compose(*change)
        assert z==f or z==-f,name
        print('reflection',name,len(f),'+' if z==f else '-',flush=True)
    F=reduce(r,rows)
    F["M"]=step(r,F)
    del F["H"]
    # C43 in the Infinity lift denotes the polynomial N, after subtraction.
    F["C43"]=lower(r,F,rows["C43"],"drop43")
    for f in F.values():
        assert all(f.degrees()[r.idx[t]]<=0 for t in ('F','Fp','u','v','pi'))
    return r,F

def initial(src):
    n,H,Z,W,E,B,c,d=sy.symbols('nu H Z W E b20 c12 d')
    c03,c21=sy.symbols('c03 c21')
    a,F=src
    low=(a,{key:f for key,f in F.items() if key in ('Q','C','M')})
    for case,rho in enumerate([-1,-rat(1,2)]):
        delta=rat(1,2)+rho
        env=dict(k=1,ki=1,nu=n,ni=1/n,b02=B+delta,b11=0,j2=n*H,pp=2-2*B+2*delta-d,I2=W/n,x=J*n,P0=J*n*(1+rho),T0=Z/n if case else 0)
        env.update({f'{k}{j}':0 for k in 'PT' for j in range(1,9)})
        u={}
        for key,h in low[1].items():
            p=group(a,h,k=1,ki=-1)
            assert max(p)==2
            u[key]=coeff(a,p[2],env)
        assert not u['Q']
        sol=sy.solve([u['C'],u['M']],[sy.Symbol('c30'),H],dict=True)
        assert len(sol)==1
        m=sol[0][sy.Symbol('c30')]-c
        h=sol[0][H]
        print('rho',rho,'Delta',delta,'c30-c12',m,'H',h,flush=True)
        assert sy.expand(m-J*(c03-c21))==rat(1,12 if case else 6)
        assert sy.expand(h-((2*W+d-1)/4 if case else -d/2))==0
        if not case:
            for d0,shift in [(1,lambda t,e: -t/5-rat(1,120)-rat(1,10)+rat(13,40)),
                       (-rat(8,9),lambda t,e: t/3+(324*e**2+234*e+79)/162),
                       (rat(5064,583),lambda t,e: t/3+(4078668*e**2-6817602*e+7244253)/2039334)]:
                diff=sy.factor(shift(-sy.Rational(d0)/2,delta)-rat(1,6))
                print('full-speed partner difference',d0,diff,flush=True)
                assert diff
    g=-rat(1,6)
    diff=(58*g**2+8*g+1)/6-rat(1,12)
    assert diff
    print('spin at E=0 difference',diff,flush=True)
    a=Slow(1,low,1)
    g=a.g
    h=a.evaluate(0)
    for k,t in [('M','c30'),('C','H')]:
        h=a.solve(h,k,t,0)
    assert not any(h.values())
    a.extend()
    h=a.evaluate(1)
    h=a.solve(h,'Ric','X',0,False)
    h=a.solve(h,'Q','V',0,False)
    assert a.X[1]==2*g['Z']*g['ni']**2
    assert set(a.names[j] for j,v in enumerate(a.V[1].degrees()) if v>0)<={'Z','W','d','b20','nu','ni'}
    print('half-speed first tilt and p coefficients',a.X[1],a.V[1],flush=True)

def prove(src,j):
    print('mix case',j,flush=True)
    a=Elim(*get(src,j,5 if j==3 else 4,False,True))
    a.easy()
    assert [(key,t) for key,t,q,h in a.swaps]==[('M1' if j==3 else 'J0','F'),('M2','A'),('M3','P')]
    assert set(a.pol)==({'Ric2','Q3','M4','M5'} if j==3 else {'J1','M1','Ric2','Q3','M4'})
    ans=eliminate(a,j)
    assert ans==1
    print('exact exclusion',j,flush=True)
def main():
    src=equations()
    initial(src)
    for j in (3,0,1):prove(src,j)
    print('LEVEL_FIVE_BOUNDED_CHECK_PASS',flush=True)
if __name__=='__main__':main()
