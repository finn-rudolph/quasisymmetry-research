"""Angular and transported rows over each exact field of exceptional rates."""
from level4 import read_basis,unipoly
from ordinary_transport import calc
from ordinary_reduce import Plane
from nf_poly import Field
from functools import lru_cache
from flint import fmpq_poly as Poly
import sympy as sp
import sys


def rates(source):
    u,r,h=sp.symbols("u r h")
    basis=read_basis(source)
    q=next(p for p in basis if p.free_symbols=={u})
    rates=[]
    for x in (r,h):
        f=next(p for p in basis if x in p.free_symbols and p.free_symbols<={x,u})
        assert sp.degree(f,x)==1
        rates.append(sp.cancel(-f.subs(x,0)/f.diff(x)))
    return u,q,rates


def coefficients(K,planes,rv,hv):
    @lru_cache(None)
    def power(a,n):
        if n==0:return K.one
        return (power(a,n-1)*(rv if a=="r" else hv))%K.mod
    @lru_cache(None)
    def term(i,j):return (power("r",i)*power("h",j))%K.mod
    def value(p):return sum((v*term(int(i),int(j)) for (i,j),v in p.terms()),K.zero)%K.mod
    return {k:{e:x for e,p in g.items() if (x:=value(p))} for k,g in planes.items()}


def linear(K,eqs):
    """Return the pivot data over the field, in eta, chi, omega order."""
    powers=((0,0,1),(0,1,0),(1,0,0),(0,0,0))
    rows=[]
    for key in ("H","c_sum","d_difference"):
        eq=eqs[key]
        assert set(eq)<=set(powers)
        rows.append([eq.get(k,K.zero) for k in powers])
    pivots=[]
    for i in range(3):
        row=len(pivots)
        j=next((j for j in range(row,len(rows)) if rows[j][i]),None)
        if j is None:continue
        rows[row],rows[j]=rows[j],rows[row]
        iv=K.inv(rows[row][i]);rows[row]=[(v*iv)%K.mod for v in rows[row]]
        for j in range(len(rows)):
            if j==row:continue
            cf=rows[j][i]
            if cf:rows[j]=[(v-cf*w)%K.mod for v,w in zip(rows[j],rows[row])]
        pivots.append(i)
    if any(not any(row[:3]) and row[-1] for row in rows):return None,None
    return pivots,rows


def main(engine,source):
    spec,allrows=calc(engine,(2,3))
    plane=Plane(spec.K);g={k:plane.groups(v.n) for k,v in allrows.items()}
    x,q,rate=rates(source)
    for fac,exp in sp.factor_list(q)[1]:
        K=Field(unipoly(x,fac))
        def val(p):
            n,d=sp.fraction(p)
            return (unipoly(x,n)*K.inv(unipoly(x,d)))%K.mod
        rv,hv=[val(t) for t in rate]
        eq=coefficients(K,g,rv,hv)
        piv,lin=linear(K,eq)
        if piv is None:
            print("field degree",K.mod.degree(),"inconsistent linear equations",flush=True);continue
        free=[i for i in range(3) if i not in piv]
        print("field degree",K.mod.degree(),"multiplicity",exp,"free profile coordinates",free,flush=True)
        if len(free)>1:
            print("more than one free coordinate");return 3
        param=[None]*3
        if free:param[free[0]]=[K.zero,K.one]
        for i,row in zip(piv,lin):
            param[i]=K.trim([-row[-1],-row[free[0]] if free else K.zero])
        omega,chi,eta=reversed(param)
        power={}
        for k,coef in eq.items():
            p=[]
            for ex,v in coef.items():
                if ex not in power:
                    f=[K.one]
                    for a,n in zip((omega,chi,eta),ex):f=K.mul(f,K.power(a,n))
                    power[ex]=f
                p=K.add(p,K.scale(power[ex],v))
            eq[k]=p
        guard=K.add(omega,[Poly([-4])])
        if not guard:
            print("omega is identically four",flush=True);continue
        common=[]
        for name,p in eq.items():
            if not p:continue
            common=K.gcd(common,p)
            print(name,"profile gcd degree",len(common)-1,flush=True)
            if len(common)==1:break
        if not common:print("all profile equations vanish");return 3
        while len(common)>1:
            b=K.gcd(common,guard)
            if len(b)==1:break
            common,rem=K.divmod(common,b);assert not rem
        if len(common)>1:print("remaining profile degree",len(common)-1);return 3
    print("complete")
    return 0


if __name__=="__main__":sys.exit(main(*sys.argv[1:]))
