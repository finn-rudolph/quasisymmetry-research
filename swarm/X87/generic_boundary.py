"""Exclude B=3U^2-4R-4U-1=0 on the generic complex slope chart."""
from itertools import combinations
from flint import fmpq_mpoly_ctx,fmpq_poly,Ordering
from generic_face import fraction
from physical_cert import clean
from pole_system import compact


D=fmpq_mpoly_ctx.get(["c","b","a","d","v","u"],Ordering.degrevlex)
c,b,a,d,v,u=D.gens()
H=(3*u+1)*a+u-3
E=12*u**2+u+11
BASE_GUARDS=[v,a,a-1,H]
PAIRS=[("Q4_h5","C53_h5"),("Q4_h5","Q3_h5"),("C53_h5","Q3_h5"),
       ("Q4_h5","Q3_h6"),("C53_h5","Q3_h6")]


def unit_factors(polys):
    out=[]
    for p in polys:
        assert p
        if p.is_constant():continue
        for f,_ in p.factor()[1]:
            if f not in out:out.append(f)
    return out


def pivot(ps,guards,key,var):
    """Solve a linear row where its leading coefficient is a unit; transform every guard."""
    j=D.names().index(var)
    q=ps[key]
    assert q.degrees()[j]==1
    den=q.derivative(j)
    num=den*D.gen(j)-q
    common=den.gcd(num)
    num,den=num//common,den//common
    old=unit_factors(guards+[q.derivative(j)])
    units=unit_factors([den]+[fraction(g,j,num,den) for g in old])
    out={k:r for k,p in ps.items() if k!=key and (r:=clean(fraction(p,j,num,den),units))}
    return out,units


def source():
    raw=compact("fullscalar",6)
    raw["mixed"]=raw["C42_h5"]+raw["Q3_h5"]
    keys=["mixed","Q5_h5","Q4_h4","C53_h5","Q4_h5","Q3_h5","Q3_h6"]
    imgs=[c,b,d,v,(3*u**2-4*u-1)/4,u,a]
    ps={k:clean(raw[k].compose(*imgs),[v,a,a-1]) for k in keys}
    assert clean(ps["mixed"].derivative(0),[a])==clean(H,[])
    assert clean(ps["Q5_h5"].derivative(3),[])==E
    return ps


def b_resultants(ps,gs):
    return [clean(ps[k].resultant(ps[l],1),gs) for k,l in PAIRS]


def trim(a):
    while a and not a[-1]:a.pop()
    return a


def as_univariate(q,variable,field=None):
    """Represent a polynomial as an array in variable, with coefficients in Q[u]/field."""
    j=D.names().index(variable)
    assert j!=5
    groups={}
    for m,k in q.to_dict().items():
        assert all(not e or n in (j,5) for n,e in enumerate(m))
        groups.setdefault(m[j],{})[m[5]]=k
    ans=[]
    for h in range(max(groups,default=-1)+1):
        coeffs=groups.get(h,{})
        p=fmpq_poly([coeffs.get(i,0) for i in range(max(coeffs,default=-1)+1)])
        ans.append(p if field is None else p%field)
    return trim(ans)


def monic(a,f):
    if not a:return []
    g,s,_=a[-1].xgcd(f)
    assert g==1
    return [q*s%f for q in a]


def divide(a,b,f):
    """Division by the monic associate of b over Q[u]/f."""
    b=monic(b,f)
    assert b
    a=a[:]
    quo=[fmpq_poly([]) for _ in range(max(0,len(a)-len(b)+1))]
    while len(a)>=len(b):
        j=len(a)-len(b)
        t=a[-1]
        quo[j]=t
        for i,q in enumerate(b):a[i+j]=(a[i+j]-t*q)%f
        trim(a)
    return trim(quo),a


def field_gcd(a,b,f):
    while b:a,b=b,divide(a,b,f)[1]
    return monic(a,f)


def fibers(polys,guards,constraint,variable):
    assert constraint
    for fac,_ in constraint.factor()[1]:
        coeff=as_univariate(fac,variable)
        assert len(coeff)==1
        f=coeff[0]/coeff[0].leading_coefficient()
        guards_f=[as_univariate(g,variable,f) for g in guards]
        if any(not g for g in guards_f):
            print("fiber degree",f.degree(),"excluded by a guard",flush=True)
            continue
        rows=sorted([v for p in polys if (v:=as_univariate(p,variable,f))],key=len)
        assert rows
        anchor=monic(rows.pop(0),f)
        for g in guards_f:
            while len(anchor)>1:
                part=field_gcd(anchor,g,f)
                if len(part)<=1:break
                anchor,rem=divide(anchor,part,f)
                assert not rem
        degree=len(anchor)-1
        for q in rows:
            if len(anchor)<=1:break
            anchor=field_gcd(anchor,q,f)
        assert anchor==[fmpq_poly([1])]
        print("fiber degree",f.degree(),"saturated anchor degree",degree,"common gcd 1",flush=True)


def regular():
    ps,gs=pivot(source(),BASE_GUARDS,"mixed","c")
    ps,gs=pivot(ps,gs,"Q5_h5","d")
    ps,gs=pivot(ps,gs,"Q4_h4","a")
    polys=b_resultants(ps,gs)
    units=[g for g in gs if g.degrees()[4]<=0]
    common=None
    for q in polys[1:4]:
        elim=clean(polys[0].resultant(q,4),units)
        assert elim
        common=elim if common is None else clean(common.gcd(elim),units)
        print("univariate degree",elim.total_degree(),"running gcd degree",common.total_degree(),flush=True)
    assert sorted(f.total_degree() for f,_ in common.factor()[1])==[1,1,4,5,13]
    fibers(polys,gs,common,"v")


def zero_a_pivot():
    ps=source()
    h=ps.pop("Q4_h4")
    ps["a1"]=clean(h.derivative(2),[v])
    ps["a0"]=clean(h-a*h.derivative(2),[v])
    assert ps["a0"]==9*d*u+4*d-6*u-3
    assert (9*u+4).gcd(6*u+3)==1
    ps,gs=pivot(ps,BASE_GUARDS,"mixed","c")
    ps,gs=pivot(ps,gs,"a0","d")
    f=ps["Q5_h5"]
    den=f.derivative(4)
    assert den.gcd(f-v*den)==1
    ps,gs=pivot(ps,gs,"Q5_h5","v")
    bound=ps["a1"]
    assert bound.total_degree()==13
    fibers(b_resultants(ps,gs),gs,bound,"a")


def zero_d_pivot():
    def mod(q):return clean(divmod(q,E)[1],[])
    ps,gs=pivot(source(),BASE_GUARDS,"mixed","c")
    ps={k:mod(p) for k,p in ps.items()}
    gs=[mod(g) for g in gs]
    f=ps["Q5_h5"]
    assert f.degrees()[3]<=0 and f.derivative(4).gcd(E)==1
    ps,gs=pivot(ps,gs,"Q5_h5","v")
    ps={k:mod(p) for k,p in ps.items()}
    gs=[mod(g) for g in gs]
    ps,gs=pivot(ps,gs,"Q4_h4","a")
    ps={k:mod(p) for k,p in ps.items()}
    gs=[mod(g) for g in gs]
    fibers(b_resultants(ps,gs),gs,E,"d")


if __name__=="__main__":
    regular()
    zero_a_pivot()
    zero_d_pivot()
    print("GENERIC_B_ZERO_WITH_H_NONZERO_EXCLUDED")
