from lrodlead import *
from math import comb
t,a,c,d0=s.symbols('t a c d0')
def stationary_rows(r,sn=1,order=3,full=False):
    wt=dict(p0=1,t0=1,K=2,r=-2,G=2,iG=-2,H=1,A=4,m=1)
    rows=polys(r)+([r.rel['E']] if full else [])
    deg=[2,7,5,3,2]
    fac=[e,1,1,e,e]
    vals=[]
    for p,dd,f0 in zip(rows,deg,fac):
        coeff={}
        for mon,val in p.to_dict().items():
            U=lambda n:int(mon[r.idx[n]])
            de=dd-sum(U(k)*v for k,v in wt.items())
            d=de+U('p0')+U('m')+U('A')
            if d>order:continue
            coeff.setdefault(de,{})[mon]=val
        tab=0
        for de,cs in coeff.items():
            h=convert(r,r.ctx.from_dict(cs),r=1/L,K=L,G=1,iG=1,H=u,A=b,m=z/e,t0=y)*f0
            tab+=s.expand(h*t**de)
        vals.append(tab)
    return vals
def reduced(r,sn,order=3,full=False):
    vals=stationary_rows(r,sn,order,full)
    V=[x,z,u,b,t]
    J=s.Matrix(vals[:2]).jacobian([u,b])
    u0=sn*(2-L/4)
    piv=J.subs({x:0,y:sn,u:u0,b:0,z:0,t:0})
    assert piv[0,1]==piv[1,0]==0
    pieces=[]
    for f0 in vals:
        p=s.expand(f0.subs(u,u+u0))
        # y degree <=1
        q0=0
        for (a0,a1,a2,a3,a4),c0 in s.Poly(p*t**2,*V).terms():
            total=a0+a1+a2+a3+a4-2
            if total>order:continue
            for gj in range(1+(order-total)//2):
                c1=c0.subs(y,sn) if gj==0 else c0.diff(y)*sn*s.binomial(s.Rational(1,2),gj)*(-1)**gj
                q0+=c1*x**(a0+2*gj)*z**a1*u**a2*b**a3*t**(a4-2)
        pieces.append(s.Poly(q0*t**2,*V))
    vals={1:[0,0]}
    T=[[0],[0]]
    for jj in range(1,order+1):
        g=[]
        for p in pieces:
            y0=0
            for (d0,d1,d2,d3,d4),k0 in p.terms():
                deg=jj-d0-d1-d4+2
                if deg<d2+d3:continue
                if d2+d3==0:
                    if deg:continue
                    co=1
                else:
                    if d2+d3==1 and deg==jj:continue
                    ds=[d2,d3]
                    pp=s.Integer(1)
                    for i,rr in enumerate(ds):
                        if rr:pp*=sum(v*c**k for k,v in enumerate(T[i]))**rr
                    co=s.expand(pp).coeff(c,deg)
                y0+=k0*x**d0*z**d1*t**(d4-2)*co
            g.append(s.factor(y0))
        for i in range(2):T[i].append(s.factor(-g[i]/piv[i,i]))
        piv_all=s.Matrix(vals0[:2]) if False else None
        for j2 in range(2,len(pieces)):
            du=pieces[j2].coeff_monomial(u*t*t)
            db=pieces[j2].coeff_monomial(b*t*t)
            g[j2]=s.factor(g[j2]+du*T[0][-1]+db*T[1][-1])
        yield jj,[p[-1] for p in T],g[2:]
if __name__=='__main__':
    r=Reduced(full=True)
    for n,h0,gs in reduced(r,1,3,True):
        print(n,'lead',h0 if n<3 else '')
        for j2,h1 in enumerate(gs):print(j2,len(str(h1)),str(h1)[:420])
