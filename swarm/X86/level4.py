"""One full transverse layer at scalar finite-F rates, over an exact univariate quotient.

Rate increments are introduced only after building the physical row polynomial.
At fixed generic positions the columns in (delta r, delta h, A) are extracted by
three degree-one rate shifts. The highest spatial degree contains only o,eta,chi.
"""
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
import sys
import sympy as sp
from flint import fmpq_poly as Poly, fmpq as Q
from affine_graph import raw
from covectors import covectors


def read_basis(name):
    lines=Path(__file__).with_name(name).read_text().splitlines()
    assert lines[-1]=="complete"
    b=next(t[6:] for t in lines if t.startswith("basis "))
    return [sp.sympify(p.replace("^","**")) for p in b.split(",")]


def unipoly(x,p):
    f=sp.Poly(p,x,domain="QQ")
    return Poly([Q(int(a.p),int(a.q)) for a in reversed(f.all_coeffs())])


class Algebra:
    def __init__(self, x, mod, order):
        self.x=x
        self.mod=unipoly(x,mod)
        self.N=order
        self.zero=Poly([])
        self.one=Poly([1])
        self.szero=(self.zero,)*(order+1)
        self.sone=(self.one,)+self.szero[1:]
    def red(self,a):return a%self.mod
    def inv(self,a):
        g,u,_=a.xgcd(self.mod)
        assert g.degree()==0,(a,g)
        return self.red(u/g[0])
    def val(self,p):
        a,b=sp.cancel(p).as_numer_denom()
        return self.red(unipoly(self.x,a)*self.inv(unipoly(self.x,b)))
    def const(self,f):return (f,)+self.szero[1:]
    def add(self,a,b):return tuple(x+y for x,y in zip(a,b))
    def scale(self,a,k):return tuple(self.red(x*k) for x in a)
    def mul(self,a,b):
        return tuple(self.red(sum((a[i]*b[j-i] for i in range(j+1) if a[i] and b[j-i]),self.zero)) for j in range(self.N+1))
    def power(self,a,k):
        if k==0:return self.sone
        if k==1:return a
        p=self.power(a,k//2);p=self.mul(p,p)
        return self.mul(p,a) if k%2 else p
    def inverse(self,a):
        inv=self.inv(a[0]);out=[inv]
        for j in range(1,self.N+1):
            out.append(self.red(-inv*sum((a[i]*out[j-i] for i in range(1,j+1)),self.zero)))
        return tuple(out)


class Quotient:
    """Reduced rational function in one rate variable."""
    def __init__(self,n,d=None):
        if d is None:d=Poly([1])
        assert d
        if not n:self.n,self.d=Poly([]),Poly([1]);return
        cf=n.gcd(d)
        self.n,self.d=n//cf,d//cf
        lc=self.d.leading_coefficient()
        self.n,self.d=self.n/lc,self.d/lc
    def __bool__(self):return bool(self.n)
    def __neg__(self):return Quotient(-self.n,self.d)
    def __add__(self,y):
        if not isinstance(y,Quotient):y=Quotient(y)
        if not y:return self
        if not self:return y
        return Quotient(self.n*y.d+y.n*self.d,self.d*y.d)
    def __sub__(self,y):return self+(-y)
    def __mul__(self,y):
        if not isinstance(y,Quotient):return Quotient(self.n*y,self.d)
        return Quotient(self.n*y.n,self.d*y.d)


class Functions(Algebra):
    def __init__(self,x,order):
        self.x,self.N=x,order
        self.zero=Quotient(Poly([]));self.one=Quotient(Poly([1]))
        self.szero=(self.zero,)*(order+1)
        self.sone=(self.one,)+self.szero[1:]
    def red(self,a):return a
    def inv(self,a):return Quotient(a.d,a.n)
    def val(self,p):
        a,b=sp.cancel(p).as_numer_denom()
        return Quotient(unipoly(self.x,a),unipoly(self.x,b))


def candidate_zero(reflect):
    x=sp.Symbol("r" if reflect else "h")
    polys=read_basis("reflected_lex.txt" if reflect else "zero_lex.txt")
    q=next(p for p in polys if p.free_symbols=={x})
    pars={}
    for name in ("o","eta","chi"):
        t=sp.Symbol(name)
        p=next(p for p in polys if t in p.free_symbols and p.free_symbols<={t,x})
        assert sp.degree(p,t)==1
        pars[name]=sp.cancel(-p.subs(t,0)/p.diff(t))
    r,h=(-1,x) if not reflect else (x,-1)
    return x,q,{"r":r,"h":h,**pars}


def solve_at(engine,ring,params,pivots,position,dr,dh,keys):
    ch,fs=raw("graded_"+engine,5,tuple(dict.fromkeys([*keys,*pivots])))
    N=ring.N
    qvar=(ring.zero,ring.one)+ring.szero[2:]
    tc=lambda x:ring.const(ring.val(x))
    add,mul,scale=ring.add,ring.mul,ring.scale
    rv=add(tc(params["r"]),scale(qvar,Poly([dr])))
    hv=add(tc(params["h"]),scale(qvar,Poly([dh])))
    c,d=position
    cv,dv=tc(c),tc(d)
    U=scale(add(ring.sone,rv),Poly([Q(1,16)]))
    V=scale(add(ring.sone,hv),Poly([Q(1,16)]))
    F=scale(add(ring.sone,scale(mul(rv,hv),Poly([-1]))),Poly([Q(1,16)]))
    data={"c":cv,"d":dv,"ic":tc(sp.Rational(1,c)),"id":tc(sp.Rational(1,d)),"L":ring.sone,
          "U":U,"V":V,"omF":tc(params["o"]),"eta":tc(params["eta"]),"chi":tc(params["chi"])}
    names=ch.r.names;inds=[names.index(x) for x in ("n","z","A","T")]
    @lru_cache(None)
    def pw(k,j):return ring.power(data[k],j)
    @lru_cache(None)
    def coeff(b):
        a=ring.sone
        for k,j in b:a=mul(a,pw(k,j))
        return a
    tabs={}
    for k,p in fs.items():
        t=defaultdict(lambda:ring.szero)
        for ex,cf in p.terms():
            i,j,a,b=(int(ex[l]) for l in inds)
            if i+j+a+2*b>N:continue
            mon=i,j,a,b
            term=tuple((s,int(v)) for s,v in zip(names,ex) if v and s not in ("n","z","A","T","L"))
            t[mon]=add(t[mon],scale(coeff(term),Poly([cf])))
        tabs[k]=t
    n,z=ring.szero,ring.szero
    cap=scale(add(tc(4),scale(data["omF"],Poly([-1]))),ring.one)
    w,b=pivots
    # Static linear sensitivities. For a divided J, extract from the first
    # physical coefficient after substitution for T and division by A.
    def evaluate(n,z):
        T=mul(mul(qvar,qvar),mul(cap,ring.inverse(add(F,n))))
        @lru_cache(None)
        def mon(i,j,a,t):
            p=mul(ring.power(n,i),ring.power(z,j))
            p=mul(p,ring.power(qvar,a))
            return mul(p,ring.power(T,t))
        out={}
        for k,tab in tabs.items():
            row=ring.szero
            for e,cf in tab.items():row=add(row,mul(mon(*e),cf))
            if k=="J":
                assert not row[0]
                row=row[1:]+(ring.zero,)
            out[k]=row
        return out
    base=evaluate(n,z)
    pens=[evaluate(qvar,z),evaluate(n,qvar)]
    M={k:[v[k][1]-base[k][1] for v in pens] for k in fs}
    det=ring.red(M[w][0]*M[b][1]-M[b][0]*M[w][1])
    inv=ring.inv(det)
    for i in range(1,5):
        res=evaluate(n,z)
        dn=ring.red(inv*(M[w][1]*res[b][i]-M[b][1]*res[w][i]))
        dz=ring.red(inv*(M[b][0]*res[w][i]-M[w][0]*res[b][i]))
        n=n[:i]+(dn,)+n[i+1:];z=z[:i]+(dz,)+z[i+1:]
    res=evaluate(n,z)
    assert all(not v for k in pivots for v in res[k][:5])
    D2=add(scale(mul(rv,hv),Poly([4])),add(rv,hv))
    W,B=res["W30"],res["W31"]
    corr=add(mul(D2,res["H30"]),add(scale(mul(add(scale(mul(cv,hv),Poly([-1])),mul(dv,rv)),W),Poly([Q(16,3)])),
                                    scale(mul(add(mul(cv,hv),mul(dv,rv)),B),Poly([Q(-8,3)]))))
    rows={"H":(2,corr)}
    rr,hh,cs,ds=sp.symbols("r h c d")
    values={rr:rv,hh:hv,cs:cv,ds:dv}
    def angular_coeff(expr):
        num,den=sp.fraction(sp.cancel(expr))
        def pol(expr):
            pp=sp.Poly(expr,rr,hh,cs,ds)
            vv=ring.szero
            for exp,c0 in pp.terms():
                a=tc(c0)
                for s,p in zip((rr,hh,cs,ds),exp):
                    if p:a=mul(a,ring.power(values[s],p))
                vv=add(vv,a)
            return vv
        return mul(pol(num),ring.inverse(pol(den)))
    cov=covectors(engine)
    for k in keys:
        if k in ("W30","W31","H30","J"):continue
        a,b=(angular_coeff(p) for p in cov[k])
        y=add(res[k],scale(add(mul(a,W),mul(b,B)),Poly([-1])))
        rows[k]=3,y
    for k,(h,row) in rows.items():
        assert all(not v for v in row[:h+1]),(k,h,row[:h+1])
    return {k:row[h+1] for k,(h,row) in rows.items()}


def main(engine,family):
    if family=="second":
        from loci import second
        x,params,_=second()
        g=Functions(x,5)
        pivots=("W30","H30")
        guard=x*(x+1)*(3*x+1)*(4*x+1)*(7*x**2+4*x+1)*(x**2+4*x+1)
        for k in ("o","chi","eta"):guard*=sp.fraction(sp.cancel(params[k]))[1]
        guard*=sp.fraction(sp.cancel(params["o"]-4))[0]
        guard=unipoly(x,guard)
    else:
        assert family in ("U0","V0")
        x,q,params=candidate_zero(family=="V0")
        print("guarded rate polynomial",sp.factor(q),flush=True)
        g=Algebra(x,q,5)
        pivots=("H30","J")
    keys=("W30","W31","H30","H41","H42","DW30","DW31","DH41","DH42")
    common=None if family=="second" else g.mod
    for pos in ((2,3),(3,5),(2,5)):
        a,b,c=[solve_at(engine,g,params,pivots,pos,*delta,keys) for delta in ((0,0),(1,0),(0,1))]
        names=list(a)
        cols={k:(b[k]-a[k],c[k]-a[k],a[k]) for k in names}
        best=None
        for i,j,k in combinations(names,3):
            x1,y1,z1=cols[i];x2,y2,z2=cols[j];x3,y3,z3=cols[k]
            det=g.red(x1*(y2*z3-z2*y3)-y1*(x2*z3-z2*x3)+z1*(x2*y3-y2*x3))
            if family=="second":
                dd=det.n
                if not dd:continue
                # A rational function at a fixed pair of positions can cancel
                # two zero factors at a special rate. Keep a possible root
                # whenever the chosen W30,H30 pivot vanishes at these positions.
                dd=dd*unipoly(x,pos[1]*(4*x+1)-pos[0])
                while dd.gcd(guard).degree()>0:dd=dd//dd.gcd(guard)
            else:dd=det
            gg=dd if common is None else common.gcd(dd)
            if common is None or gg.degree()<common.degree():
                best=(i,j,k)
                common=gg
                print("positions",pos,"rows",best,"remaining rate degree",common.degree(),flush=True)
                if common.degree()==0:
                    print("complete");return 0
    print("unexcluded rate polynomial",common)
    print("complete")
    return 0


if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
