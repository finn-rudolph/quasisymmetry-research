"""Dominant shifted torsion over the generic curvature curve."""
import sys
sys.path.insert(0,'swarm/X152')
from rates import build
from transfer import group
import sympy as sy

def faces():
    r,q=build()
    t,z,F,H,C,rG,P,X,A,B,S = r.get('A5 A4 d W5 c Gi p X A W W1')
    R=r.red(q*r.k**2*rG)
    r.rules=r.rules[:2]
    wt=dict(Y=1,p=1,X=1,A=1,W=1,W1=2,G=2,Gi=-2,c=5,d=5)
    bwt=dict(Y=-1,W=1,W1=1,G=-2,Gi=2,c=-3,d=-3)
    def shift(f,deg,extra):
        out=r.z
        f=r.sub(f,a=r.z,b=r.z)
        for m,v in group(r,f,wt).items():
            for a,g in group(r,v,bwt).items():
                assert deg+extra+a-m>=0 and m<=deg,(g,deg,m,a)
                out+=g*t**(deg+extra+a-m)*(z*r.h*r.k**2)**(deg-m)
        return r.sub(out,Y=r.one,G=1+t**2*P**2)
    DA=shift(r.d['A'],2,0)
    DH=shift(r.d['W1'],3,1)
    # Remove the term 2 K d X p/(G n) before shifting.
    R=shift(R-2*r.k**2*F*X*P*r.h*rG,4,2)+2*rG*H
    def face(f):return r.sub(f,A5=r.z,Gi=r.one)
    a0,c0,m0=map(face,(DA,DH,R))
    print('DA',a0,'DH',c0,'R',m0,sep='\n')
    assert a0==X*(P+A)/2+2*P*A-2*A**2+3*z/2
    assert c0==-5*z-5*X**2/2-13*X*A/2-F/2
    assert m0==8*B+32*P**2-56*P*A+64*A**2-20*P*X-21*X**2-26*X*A-8*F+2*H
    print('DH t part',r.coeff(DH,A5=1))
    assert not r.coeff(DH,A5=1)
    low=r.sub(DH,X=r.z,A4=r.z,d=r.z,c=r.z,Gi=r.one)
    print('DA t part',r.coeff(DA,A5=1))
    assert not r.coeff(DA,A5=1)
    rg=r.coeff(low,A5=2)
    print('DH at x=z=F=0 t^2',rg)
    assert rg==r.sub(r.coeff(DH,A5=2),X=r.z,A4=r.z,d=r.z,c=r.z,Gi=rG)
    assert rg==-10*P*A*B-2*P*S-4*A*S+2*B**2

p,x,a,z,f,h,b,s=sy.symbols("p x a z f h b s")
def diff(q,flow):
    return sy.expand(sum(sy.diff(q,k)*v for k,v in flow.items()))

def high():
    B=-4*p**2+7*p*a-8*a**2+sy.Rational(5,2)*p*x+21*x**2/8+13*x*a/4+f-h/4
    F=-10*z-5*x**2-13*x*a
    flow={x:x**2+2*z,a:x*(p+a)/2+2*p*a-2*a**2+3*z/2,p:p*a-B,z:z*(a-2*p+2*x),f:-3*a*f}
    # z!=0, normalize x to 1. Apply the normalized flow to F,
    # using its expression in z,a, and to the discrepancy in its equation.
    lam=1+2*z
    F1=F.subs(x,1)
    rs={u:sy.cancel((flow[u]-w*lam*u).subs(h,f*x*p/z).subs(f,F).subs(x,1))
        for u,w in [(p,1),(a,1),(z,2)]}
    row=sy.expand(diff(F1,rs)+(3*a+2*lam)*F1)
    A=sy.diff(row,p); BB=sy.expand(row-A*p)
    print('x=1,z nonzero, F derivative',row)
    assert p not in A.free_symbols and p not in BB.free_symbols
    assert sy.gcd(A,BB)==1 and sy.diff(A,z)!=0
    m=sy.together(diff(row,rs)).as_numer_denom()[0]
    h1=sy.cancel(m.subs(p,-BB/A)).as_numer_denom()[0].expand()
    # The projection to a,z is driven by this vector field divided by A.
    vf={v:sy.cancel(A*rs[v].subs(p,-BB/A)) for v in (a,z)}
    common=sy.factor(sy.gcd(h1,diff(h1,vf)))
    print('tangency gcd',common,flush=True)
    # Remove the factors that are excluded on this chart.
    while sy.total_degree(sy.gcd(common,z*A)):
        common=sy.cancel(common/sy.gcd(common,z*A))
    assert common.is_number
    # Ratios are therefore constant on A=0 or on A!=0, p from dz=0.
    P1=sy.solve(rs[z]/z,p)[0]
    fixed=[sy.cancel(v.subs(p,P1)).as_numer_denom()[0] for v in (rs[a],rs[p],row)]
    print('constant ratios',list(map(sy.factor,fixed)),flush=True)
    FGB=sy.groebner(fixed,a,z,domain=sy.QQ)
    print('basis',list(FGB))
    assert list(FGB)==[1] or not FGB.reduce(z**10)[1]
    # z=0, x=1, p=0: Dp=0, and either F or H could persist.
    curr=f-F;rows=[]
    for _ in range(2):
        curr=diff(curr,{k:v for k,v in flow.items() if k in (a,x,f)})
        u=sy.expand(curr.subs(f,F).subs({p:0,x:1,z:0}))
        rows.append(u)
    print('x=1,p=z=0',list(map(sy.factor,rows)))
    assert sy.gcd_list(rows)==1
    # z=0, x=1, p!=0: F=0. A=-5 X/13
    env={x:1,z:0,f:0,a:-sy.Rational(5,13)}
    sol=sy.solve([(flow[v]-v).subs(env) for v in [a,p]],[p,h],dict=True)
    print('x=1,p!=0',sol)
    for u in sol:
        assert u[p]!=0 and u[h]!=0 and 2*u[p]-2-4*env[a]!=0
    print('Dominant torsion checks PASS')
if __name__=='__main__':
    try:
        faces()
        high()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

