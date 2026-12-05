"""First curvature correction to the velocity conic at generic positions.
Only the terms that lie on X78's critical-speed face are kept. Orders and
sufficient conditions for discarding the others are handled separately.
"""
from pathlib import Path
import sys
from functools import lru_cache
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'X78'))
from critical_speed import ROWS, face

c,d,u,s=sp.symbols("c d u s", nonzero=True)
v=s-u

def clean(f):
    return sp.factor(f)

def e(f):
    return clean(c*u*f.diff(c)+d*v*f.diff(d)-s*s*f.diff(s))

def derive(a):
    z,n,h=a
    return (e(z),clean(e(n)-2*s*n+z.diff(u)),
            clean(e(h)-u*v*n/(8*c)+(u/d+v/c)*z.diff(s)/8))

def mul(a,b):
    z,n,h=a
    Z,N,H=b
    return (z*Z,z*N+n*Z,z*H+h*Z)

def jorder(mon):
    return sum(int(v.lstrip('Qb'))*exp for v,exp in mon if v.startswith("Q"))

def forms():
    env={}
    for pref,var in [('Q',c),('Qb',d)]:
        a=(var,sp.S.Zero,sp.S.Zero)
        for j in range(7):
            env[pref+str(j)]=a
            a=derive(a)
    ans={}
    for name in ROWS:
        _,terms=face(name)
        jmax=max(jorder(k[3]) for k,val in terms)
        sums=[sp.S.Zero]*3
        for (curv,xp,bp,mon),co in terms:
            gap=jmax-jorder(mon)
            if gap>1: continue
            assert not xp and not bp
            a=(sp.Rational(co.numerator,co.denominator),0,0)
            for var,exp in mon:
                if var=='I':
                    a=tuple(z*(-1)**(exp//2) for z in a)
                    continue
                for _ in range(exp):
                    a=mul(a,env[var])
            if gap==0:
                sums=[g+z for g,z in zip(sums,a)]
            else:
                sums[2]+=a[0]
        ans[name]=tuple(clean(z) for z in sums)
        assert ans[name][0]==0,(name,ans[name])
        print(name,"jmax",jmax,"normal",ans[name][1],"curvature",ans[name][2],flush=True)
    return ans

def main():
    f=forms()
    n,h=f['H30'][1:]
    for name,(_,other,forcing) in f.items():
        print("det",name,clean(n*forcing-h*other),flush=True)
    if n:
        N=clean(-h/n)
        print("N/lambda =",N,flush=True)
        print("tangency error",clean(e(N)+2*s*N+u*v/(8*c)),flush=True)
    print("complete",flush=True)

if __name__=='__main__':
    main()
