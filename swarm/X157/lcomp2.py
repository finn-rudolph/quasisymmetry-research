"""Weighted rows at G,w both large. g=1/G, h=1/x, q=G/x^2, y=i x sqrt(1-q)."""
from lproject import *
from collections import defaultdict
from functools import lru_cache
g,h,q,j=s.symbols('g h q j')
def chart(r,rows=None):
    if not rows:rows=polys(r)
    factors=[(4,1,e),(5,-1,1),(5,0,1/I),(5,1,e),(6,2,e)]
    out=[]
    for p,(a,c,fac) in zip(rows,factors):
        groups=defaultdict(list)
        for mon,coef in p.to_dict().items():
            U=lambda j:int(mon[r.idx[j]])
            de=a-U('H')-U('p0')-U('t0')-U('m')-2*U('A')
            dg=c+U('K')-U('r')+U('G')-U('iG')+U('A')
            groups[de,dg].append((mon,coef))
        comp={}
        for (de,dg),terms in groups.items():
            s0=min(dg,de//2)
            if s0<0:s0=0
            env=dict(m=4*z/(L*e),H=I*u,A=I*b,p0=1,t0=I*j,K=L,r=1/L,G=1,iG=1)
            c0=convert(r,r.ctx.from_dict(dict(terms)),**env)
            comp[de-2*s0,dg-s0,s0]=s.expand(fac*c0)
        out.append(comp)
    return out
def initial(C,incz=True,maxstep=2,powh=0):
    F=[]
    for curr in C:
        z0=0
        for (de,dg,k),p in curr.items():
            if de!=powh or dg>0 or k>maxstep:continue
            for j0 in range(maxstep+1-k):
                a0=p.subs(j,1) if j0==0 else s.binomial(s.Rational(1,2),j0)*(-1)**j0*p.diff(j)
                z0+=a0*q**(k+j0)*g**(-dg)
        F.append(s.expand(z0))
    return s.Matrix(F)
def expansion(J,bases,V,order,select=None):
    # always solve first two rows
    p=J.subs({u:bases[0]+u,b:bases[1]+b})
    T=p.jacobian([u,b]).subs({u:0,b:0,**{k:0 for k in V}})
    W=T[:2,:]
    inv=W.inv()
    aux=s.symbols('slot')
    rules={k:aux*k for k in V}
    rules[u]=rules[b]=s.Integer(0)
    data=[(i,m,c) for i,P in enumerate(p) for m,c in s.Poly(P,u,b,*V).terms() if sum(m)<=order]
    for ii in range(1,order+1):
        ans=s.zeros(len(p),1)
        for i,m,c in data:
            if sum(m)>ii:continue
            if select is not None and i not in select and ii==order:continue
            term=s.Integer(1)
            for k,d in zip([u,b]+V,m):
                if d:term*=rules[k]**d
            ans[i]+=c*s.expand(term).coeff(aux,ii)
        corr=N(-inv*ans[:2,:])
        rem=N(ans+T*corr)
        for jj,k in enumerate([u,b]):rules[k]+=corr[jj]*aux**ii
        yield ii,corr,rem
if __name__=='__main__':
    r=Reduced()
    C=chart(r,polys(r))
    main=initial(C,maxstep=3)
    for p in C:print('missed',[(k,str(t)[:130]) for k,t in p.items() if k[1]>0])
    for base in [0,-L/2,-L/4]:
        print('base',base)
        pt=[base,0 if base!=-L/4 else -L**2/16]
        for i0,c,res in expansion(main,pt,[q,z],3 if base==0 else (2 if base==-L/2 else 1)):
            print(i0,c if i0==1 else '',res)
