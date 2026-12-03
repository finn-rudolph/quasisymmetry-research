"""Two-parameter differential small-velocity-coordinate expansion (bounded x)."""
from collections import defaultdict
from irregular_jets import NAMES, MAXJET, exact_rows, deriv, s as js, x as jx
from flint import fmpq,fmpq_mpoly_ctx
from functools import lru_cache
import argparse

C=fmpq_mpoly_ctx.get(("x","s","y","b",*NAMES[NAMES.index("y10")+1:]))
V=dict(zip(C.names(),C.gens()))
x,s,y,b=(V[k] for k in ("x","s","y","b"))
z=C.constant(0); one=C.constant(1)

def add(f,g):
    a=f.copy()
    for p,c in g.items():
        val=a.get(p,z)+c
        if val:a[p]=val
        elif p in a:del a[p]
    return a

class Jet:
    def __init__(self,size):
        self.size=size
    def okay(self,m,l):return m>=0 and l>=0 and m<=self.size[0] and l<=self.size[1]
    def mul(self,f,g,shift=(0,0)):
        out=defaultdict(lambda:z)
        for (i,j),a in f.items():
            for (k,l),bb in g.items():
                p=i+k+shift[0],j+l+shift[1]
                if self.okay(*p):out[p]+=a*bb
        return {p:v for p,v in out.items() if v}
    def E(self,f,A,B,weight=0):
        out=defaultdict(lambda:z)
        def push(m,l,c):
            if self.okay(m,l) and c:out[m,l]+=c
        for (m,l),v in f.items():
            push(m,l,v.derivative(2))
            push(m+1,l,(V["hF"]-x*x)*v.derivative(0)+2*l*(s-x)*v)
            push(m+2,l+1,2*b*y*v.derivative(0))
            push(m+3,l+2,-b*b*v.derivative(0))
            for (i,j),a in A.items():push(i+m,j+l,a*v.derivative(1))
            for (i,j),a in B.items():push(i+m,j+l,(l-m+weight)*a*v)
        return {p:v for p,v in out.items() if v}
    def eval(self,rows,A,B):
        env={}
        for prefix,f in (("s",A),("y",{(0,0):one})):
            for i in range(1,7):
                env[prefix+str(i)]=f
                f=self.E(f,A,B,i)
        @lru_cache(None)
        def product(factors):
            if not factors:return {(0,0):one}
            return self.mul(env[factors[0]],product(factors[1:]))
        results=[]
        for row,offset in rows:
            groups=defaultdict(lambda:z)
            for e,co in row.terms():
                n=int(e[0]); m=n+offset
                v=C.constant(co)
                factors=[]
                for name,pwr in zip(NAMES[1:],e[1:]):
                    if not pwr:continue
                    pwr=int(pwr)
                    if name in env:
                        factors.extend([name]*pwr)
                        m-=int(name[1:])*pwr
                    else:v*=V[name]**pwr
                if self.okay(m,n):groups[m,n,tuple(factors)]+=v
                else:assert m>=0,(m,n,factors)
            out=defaultdict(lambda:z)
            for (m,n,facs),co in groups.items():
                for (i,j),a in product(facs).items():
                    if self.okay(m+i,n+j):out[m+i,n+j]+=a*co
            results.append({p:v for p,v in out.items() if v})
        return results
    def solve(self,c,w):
        A,B={},{}
        for n in range(0,sum(self.size)+1):
            c1,w1=self.eval([(c,1),(w,2)],A,B)
            assert all(i+j>=n for i,j in [*c1,*w1])
            A.update({p:v for p,v in c1.items() if sum(p)==n})
            B.update({p:v/2 for p,v in w1.items() if sum(p)==n})
        vals=self.eval([(c,1),(w,2)],A,B)
        assert not any(vals)
        return A,B

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--mu",type=int,default=4)
    ap.add_argument("--lam",type=int,default=5)
    args=ap.parse_args()
    field,(c,w,sm,di)=exact_rows()
    pol=di-deriv(c,field)+(2*js+2*jx)*c
    mix=sm-fmpq(35,4)*w
    eng=Jet((args.mu,args.lam))
    A,B=eng.solve(c,w)
    print("rectangle",eng.size,"A,B earliest",[(p,str(A[p])) for p in sorted(A) if sum(p)<=2],[(p,str(B[p])) for p in sorted(B) if sum(p)<=2],flush=True)
    pp,mm=eng.eval([(pol,3),(mix,3)],A,B)
    for label,items in (("P",pp),("M",mm)):
        for i in range(args.mu+1):
            choices=sorted(j for ii,j in items if ii==i)
            print(label,i-3,"lambda orders",choices,"first",str(items[(i,choices[0])])[:80] if choices else "",flush=True)
        assert not [p for p in items if p[0]<2]
    if args.mu>=4 and args.lam>=4:
        import sympy as sp
        cv=lambda f:sp.sympify(str(f).replace("^","**"))
        xx,ss,yy,rr,oo,h,g,f=sp.symbols("x s y r omF hF omG hFF")
        def diag(data,n):
            return sp.expand(sum(cv(co)*rr**j for (i,j),co in data.items() if i+j==n))
        P0,P1,M0,M1=diag(pp,3),diag(pp,4),diag(mm,3),diag(mm,4)
        F=(4-oo)*xx**2-3*xx*ss-2*h*g*xx+5*h-f
        d0=(h-xx**2)*sp.diff(P0,xx)+(F-4*rr)*sp.diff(P0,ss)-2*ss*rr*sp.diff(P0,rr)+sp.diff(P1,yy)
        vr=sp.factor(P0.subs({xx:3*ss,rr:0})/(20*ss))
        du=sp.factor(d0.subs(xx,3*ss).subs(rr,vr).expand().coeff(ss,4))
        dw=sp.expand((h-xx**2-3*(F-4*rr)+12*rr).subs(xx,3*ss).subs(rr,vr)).coeff(ss,2)
        assert sp.expand(sp.diff(M0,yy)-8*ss*(xx-3*ss))==0
        atwall=sp.expand(M1.subs(xx,3*ss))
        assert sp.degree(atwall,yy)<=2 and atwall.coeff(yy,2)==96*ss*rr
        assert sp.diff(P0,rr)==-4*xx-8*ss
        assert sp.expand(dw+sp.Rational(3,5)*(207*oo-670))==0
        assert sp.expand(du-sp.Rational(18,25)*(8919*oo**2-56310*oo+88700))==0
        assert du.subs(oo,sp.Rational(670,207))!=0
        assert pp[(2,1)]==-4*x-8*s and mm[(2,2)]==-176*x-640*s
        print("P0",P0,"r(S) =",vr,flush=True)
        print("M0_Y =",sp.factor(sp.diff(M0,yy)),"[Y^2]M1 =",atwall.coeff(yy,2),flush=True)
        print("s^2 and s^4 compatibility",sp.factor(dw),du,"specialized second",du.subs(oo,sp.Rational(670,207)),flush=True)
    print("EXIT 0")

if __name__=="__main__":main()
