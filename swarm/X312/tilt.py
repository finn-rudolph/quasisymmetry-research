"""Test the degree-five scalar on the two large-tilt boundary curves."""
import sys
import traceback
from pathlib import Path
sys.path.insert(0,str(Path("swarm/X153").resolve()))
from hnormal import Normal, expr, sp
from flint import fmpq_mpoly


def overlap(q):
    p=fmpq_mpoly(Path("swarm/X153/n_form.txt").read_text().strip(),q.ctx)
    tab={}
    for m,c in p.to_dict().items():
        r=dict(zip(q.names,m))
        assert not r["u"]
        r["u"]=5-sum(r[v] for v in ['x','v','a','b'])-2*r['s']
        assert r["u"]>=0,(r,c)
        r["x"]=0
        key=tuple(r[t] for t in q.names)
        assert key not in tab
        tab[key]=c
    H,d=q.g["H"],q.g["d"]
    # X153 uses a different profile H in the u and x charts
    return q.map(q.ctx.from_dict(tab),H=H-31*d/16+q.one*17/8)


def shift(q,f):
    j,u,v,a,b,s,y,d,c,L,K,z=[q.g[t] for t in 'J u v a b s y d c m K z'.split()]
    if q.family==1:
        a0=-u*z
        b0=a0+2*u
        s0=u/2+a0/2+2*u*a0-2*a0*a0-4*u*u
        mp={'a':a0+a,'v':-j*(u+v),'b':j*(b0+b),'s':j*(s0+s)}
    else:
        a0=d*y/12
        b0=a0
        s0=-a0*(1+2*a0)
        mp={'a':a+a0,'v':-j*v,'b':j*(b+b0),'s':j*(s+s0)}
    return q.cut(q.map(f,**mp),q.N),mp['a']


def test(family):
    q=Normal()
    q.prepare(family,1,False)
    p=overlap(q)
    print("family",family,"length",len(p))
    N,a=shift(q,p)
    D=q.cut(q.D(N)+(2*a+5)*N,q.N)
    for t,f in [("N",N),("D",D)]:
        print("base",t,sp.factor(expr(q,q.parts(f).get(0,q.zero))))
        print("linear",t,q.matrix([f]))
    R=list(q.iterate(7))
    E=list(q.iterate(3,f=D))
    A=q.matrix(R)
    B=q.matrix(E)
    C=q.matrix([N])
    for val in [1,0,sp.Rational(-3,4),sp.Rational(-21,11),sp.Rational(-3,8)]:
        print("d",val)
        U=A.subs({'d':val})
        V=U.col_join(B.subs({'d':val}))
        W=V.col_join(C.subs({'d':val}))
        print("pivots",U.rref()[1], V.rref()[1], W.rref()[1])
        if family==1:break
    print("done",family)


if __name__=="__main__":
    try:
        test(2)
        test(1)
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

