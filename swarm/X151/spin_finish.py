"""Rational last step for the divergence of T, avoiding real root isolation.
See spin.md. Rebuild four rows, but only Q,C,M are used in this check.
"""
from sympy import symbols,linear_eq_to_matrix,expand,cancel,Poly,QQ
from flint import fmpq_mpoly_ctx,fmpq
from spin_pull import do
from spin_quad import m,v,W,d
from spin_kill import guard
from spin_qc import clean
from speed import raw
from reduced import reduce,step

def pull(j,src):
    D=do(j,("Q","C","M"),src,0)
    assert set(D)=={('Q',(0,0,0)),('C',(0,1,1)),('M',(0,0,0))}
    q,c,z=(D[k] for k in [('Q',(0,0,0)),('C',(0,1,1)),('M',(0,0,0))])
    assert set(q)=={0,1,2} and max(c)==5 and max(z)==8
    u=[]
    for p in [c[5],c[4],z[8]]:
        f,b=cancel(p).as_numer_denom()
        assert not guard(j,b).free_symbols
        u.append(f)
    A,r=linear_eq_to_matrix(u,list(symbols('c12 B')))
    elim=guard(j,A.row_join(r).det())
    pol=[clean(j,q[i]) for i in (2,1,0)]+[elim]
    assert all(p.free_symbols<={m,v,W} for p in pol)
    return pol
def flint_gcd(j,pol):
    ctx=fmpq_mpoly_ctx.get(['m','W','v'])
    mm,ww,vv=ctx.gens()
    gs=[mm,vv,vv-1]+([4*vv-1,2*vv-1] if j==0 else [])
    def cleanq(p):
        assert p
        for z in gs:
            while True:
                a,r=divmod(p,z)
                if r:break
                p=a
        return p/p.leading_coefficient()
    def convert(h):
        obj=Poly(h,m,W,v,domain=QQ)
        return ctx.from_dict({u:fmpq(int(a.p),int(a.q)) for u,a in obj.terms()})
    a,b,c,z=[cleanq(convert(y)) for y in pol]
    print('input degrees in m,W,v',[list(h.degrees()) for h in (a,b,c,z)],flush=True)
    def elim(y,u,i=0):
        p=cleanq(y.resultant(u,i))
        assert p.degrees()[i]<=0
        return p
    g=ctx.constant(0)
    for y,u,symbol in [(a,b,'Q2'),(b,a,'Q1')]:
        p=elim(y,c)
        for x,tag in [(u,'Q'),(z,'J')]:
            r=elim(y,x)
            f=elim(p,r,1)
            assert f.degrees()[0]<=0 and f.degrees()[1]<=0
            g=cleanq(g.gcd(f))
            print('base',symbol,tag,'degrees before W',p.degrees()[1],r.degrees()[1],
                  'resultant degree',f.degrees()[2],'gcd degree',g.degrees()[2],flush=True)
            if g==1:return
    print('unexpected gcd',str(g)[:300],flush=True)
    raise SystemExit(3)
def test(src):
    for j in [0,1]:
        print('case',j,flush=True)
        P=pull(j,src)
        for nm,p in zip(['Q2','Q1','Q0','J'],P):
            print(nm,p,flush=True)
        flint_gcd(j,P)
    print("RATIONAL_SPIN_FINAL_PASS",flush=True)
def main():
    a,y=raw(3)
    F=reduce(a,y)
    F['M']=step(a,F)
    del F['H']
    test((a,F))
if __name__=='__main__':main()
