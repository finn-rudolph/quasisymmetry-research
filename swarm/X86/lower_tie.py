"""Weighted chart at m=1/3. B=theta*s^2, v=sR, z=theta^2*s^3 Z, A=y B^2."""
from collections import defaultdict
from functools import lru_cache
from math import comb
from affine_graph import Scalars,Free,Rat,Q,sym
import sympy as sp
import sys


def run(engine,order):
    ch=Free(engine,order//3)
    ring=ch.r
    keys=("W30","W31","H30","H41","H42")
    fs={k:ch.row(k) for k in keys}
    fs["J"]=3*ch.E(fs["H30"])+fs["W31"]
    fs["I"]=ch.E(fs["W30"])-2*fs["H41"]
    fs["B"]=ch.E(fs["W31"])-4*fs["H42"]
    sc=Scalars({k:k for k in ("R","Z","y","theta","K0")})
    K=sc.K
    g={k:v.n for k,v in sc.val.items() if v.d.is_one()}
    C,D,R,Z,Y,theta,om,k0=[g[k] for k in ("c","d","R","Z","y","theta","o","K0")]
    sc.val["lFG"]=sc.from_expr((sp.Symbol("K0")-sp.Symbol("o")*sp.Symbol("omG"))/2)
    one=sc.one; zero=K.constant(0)
    def prod(a,b):
        out=[zero]*(order+1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b[:order+1-i]):
                    if y:out[i+j]+=x*y
        return out
    @lru_cache(None)
    def power(kind,n):
        if not n:return tuple([one]+[zero]*order)
        if kind=="inv":
            return tuple((-R)**j*comb(n+j-1,j) for j in range(order+1))
        base=[one/8,R/16, -(4-om)*Y*theta if kind=="UF" else zero]
        return tuple(prod(base,power(kind,n-1)))
    @lru_cache(None)
    def coeff(u,v,j):
        return prod(prod(power("U",u),power("UF",v-j)),power("inv",v))
    active=["n","z","A","T","U","V"]
    idx=[ring.names.index(k) for k in active]
    keep=[i for i,x in enumerate(ring.names) if x not in active]
    tn=[ring.names[i] for i in keep]
    tab={}
    for k,p in fs.items():
        groups=defaultdict(dict)
        for e,b in p.terms():
            i,j,a,t,u,v=[int(e[l]) for l in idx]
            if 3*(i+j)+4*a+6*t<=order:
                groups[i,j,a,t,u,v][tuple(e[l] for l in keep)]=b
        vals={}
        for (i,j,a,t,u,v),terms in groups.items():
            f=sc.scalar(terms,tn)
            if not f.n:continue
            base=Rat(f.n*theta**(2*j+2*a+3*t)*Z**j*Y**(a+t),f.d)
            shift=3*j+4*a+6*t
            for m in range(min(v,(order-shift)//3-i)+1):
                for l,p0 in enumerate(coeff(u,v,m)[:order+1-shift-3*(i+m)]):
                    if p0:
                        key=i+m,l+shift
                        vals[key]=vals.get(key,sc.Z)+Rat(base.n*p0*comb(v,m),base.d)
        tab[k]=vals
    pivot=tab["W30"][1,0]
    nvec=[sc.Z]*(order+1)
    out={k:[] for k in fs}
    for h in range(order+1):
        @lru_cache(None)
        def npow(i,j):
            if not i:return sc.O if not j else sc.Z
            return sum((nvec[l]*npow(i-1,j-l) for l in range(3,j+1) if nvec[l].n),sc.Z)
        for k,t in tab.items():
            out[k].append(sum((p*npow(i,h-j) for (i,j),p in t.items() if p.n and 3*i+j<=h),sc.Z))
        nvec[h]=-out["W30"][-1]/pivot
        for k in fs:out[k][-1]=out[k][-1]+tab[k].get((1,0),sc.Z)*nvec[h]
    return sc,out,nvec


def main(engine,order):
    sc,out,n=run(engine,order)
    rows=project(sc,out,n,order)
    for name,p in rows.items():
        for j,v in enumerate(p):
            if v.n:
                print(name,j,sym(v),flush=True)
                break
    print("complete")


def project(sc,out,n,order):
    """Keep every multiplication truncated, including the rate-dependent covectors."""
    v=sc.val
    c,d,y,theta,o,k0=[v[x] for x in ("c","d","y","theta","o","K0")]
    def scale(a,f):return [p*f for p in a]
    def add(*aa):return [sum(x,sc.Z) for x in zip(*aa)]
    def mul(a,b):
        return [sum((a[j]*b[h-j] for j in range(h+1) if a[j].n and b[h-j].n),sc.Z) for h in range(order+1)]
    def single(h,value):
        a=[sc.Z]*(order+1)
        if h<=order:a[h]=value
        return a
    def C(x):return sc.from_expr(x)
    r=add(single(0,sc.O),single(1,v["R"]))
    hnum=add(single(0,sc.O),single(2,C(-16)*(C(4)-o)*y*theta),scale(n,C(16)))
    rr=mul(r,r)
    D2=add(scale(mul(r,hnum),C(4)),hnum,rr)
    W=out["W31"]
    A=single(4,y*theta**2);T=single(6,y*theta**3)
    S=single(6,C(sp.Rational(4,3))*k0*y**2*theta**3)
    ca=add(scale(hnum,c*C(5)),scale(r,c*C(3)))
    da=add(scale(rr,d*C(5)),scale(r,d*C(3)))
    return {"W31":W,
            "H":add(mul(D2,add(out["H30"],scale(S,C(-1)))),
                    scale(mul(add(scale(hnum,c),scale(rr,d)),W),C(sp.Rational(-8,3)))),
            "J":add(out["J"],scale(mul(A,W),C(sp.Rational(-14,3))*(c+d)),
                    scale(mul(add(A,scale(T,C(-4)*(c+d))),S),C(-3))),
            "H41":add(mul(r,out["H41"]),scale(mul(add(ca,scale(da,C(-1))),W),C(-1)/(C(128)*c*d))),
            "H42":add(mul(r,out["H42"]),scale(mul(add(ca,da),W),C(1)/(C(128)*c*d))),
            "I":out["I"],"B":out["B"]}


if __name__=="__main__":main(sys.argv[1],int(sys.argv[2]))
