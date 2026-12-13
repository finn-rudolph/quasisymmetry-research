from transfer import *
import sympy as sy
from collections import defaultdict


def slow(top):
    r=Meridian(pairs+' J s A D Z e '+' '.join(s+str(i) for s in 'PV' for i in range(10)))
    J,s,n,h,P,V=r.get('J s n h P0 V0')
    r.rules.insert(0,J**2+1)
    r.sigma=-J*r.L**2-s*h
    r.tau=r.g['I2']-J*(P+s)+V*h*r.k**2/2
    r.d.update(k=r.k*P,L=-r.L*P,s=s*s+n*n+V)
    force(r)
    jets(r,'PV')
    F=r.compute(top)
    return r,F

def work(r,F):
    J,s,n,h,P,V,A,D,Z=r.get('J s n h P0 V0 A D Z')
    Q=F['Q2']
    rhs=r.red(r.g['V1']-J*h*r.k**2*Q/4)
    print('RHS',group(r,rhs,dict(k=-1,L=1))[0])
    eq=[]
    for k in ['Q2','C32','Q3']:
        v=F[k]
        top=max(i for i in range(10) if v.degrees()[r.idx['V'+str(i)]]>0)
        y=triangular(r,v,'V',rhs,top,0 if k=='C32' else 2,dict(k=-1,L=1)) if k!='Q2' else v
        for e,c in [(0,0),(2,0),(2,4),(1,0),(1,1),(1,2),(2,-2),(1,-1)]:
            z=r.sub(y,b11=r.z,I2=r.z) if c<0 else y
            wt=dict(k=-1,L=1,s=e)
            for i in range(10):
                wt['P'+str(i)]=(i+1)*e
                wt['V'+str(i)]=c+i*e
            g=group(r,z,wt)
            u=max(g)
            assert u==dict(Q2=2+e+c,C32=3*e+c,Q3=2+4*e+c)[k]
            if e==1 and c>=0:assert not delta(r,g[u])
            if (e,c)==(1,-1):
                z=r.sub(g[u],a=J*n*A,s=r.one,V0=-J*n*Z,V1=J*n*Z,k=r.one,L=r.one,pp=2*r.g['b02']-4*r.g['b20']-D)
                eq.append(sy.sympify(str(z).replace('^','**'),locals={'J':sy.I}))
                print(k,'final term',z)
    A,D,Z=sy.symbols('A D Z')
    vals=sy.solve(eq,[A,D,Z],dict=True)
    print('singular tilt requires',vals)
    assert vals==[{A:-sy.Rational(23,8),D:sy.Rational(1,16),Z:sy.Rational(1,32)}]


if __name__=='__main__':
    try:work(*slow(3))
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)
