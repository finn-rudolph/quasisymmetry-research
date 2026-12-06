"""Exact one-parameter projections on the exceptional unit-slope chart."""
from exceptional_unit import C,S,L,N,chart_one
from exceptional_core import single
from physical_cert import clean


def indices(*names):
    return [C.names().index(name) for name in names]


def l_zero():
    # S != 0, L = 0 in the b-pivot coordinates.
    ib,id_,in_=indices("b11","d","N")
    source,gs=chart_one(5,False,True,compress=False)
    E=24*S**2+26*S+29
    assert clean(source["flux"].derivative(id_),[])==E
    ps=dict(source)
    single(ps,"flux","d",gs+[E])
    qa=ps["Q4_h4"]
    assert qa.degrees()[ib]<=0
    univariates=[]
    for k in ("C42_h5","Q4_h5"):
        q=clean(ps["Q3_h5"].resultant(ps[k],ib),gs+[E])
        u=clean(qa.resultant(q,in_),[S,E])
        assert all(v<=0 or n=="S" for v,n in zip(u.degrees(),C.names()))
        univariates.append(u)
    assert univariates[0].gcd(univariates[1])==1
    print("S!=0,L=0,E!=0: two univariate degrees",[p.total_degree() for p in univariates],"gcd 1")

    # On E=0 the flux fixes N. Reduction modulo E preserves every evaluation on this fiber.
    def rem(p):
        return clean(divmod(p,E)[1],[])
    f=rem(source["flux"])
    assert f.degrees()[id_]<=0 and f.degrees()[in_]==1
    ns={k:rem(f.resultant(rem(source[k]),in_)) for k in ("Q3_h5","C42_h5","Q4_h4")}
    eliminant=rem(ns["Q3_h5"].resultant(ns["C42_h5"],ib))
    corner=rem(ns["Q4_h4"].resultant(eliminant,id_))
    assert corner.gcd(E)==1
    print("S!=0,L=0,E=0: final polynomial degree",corner.total_degree(),"coprime to",E)


def flux_zero():
    # S != 0, b-pivot != 0, flux coefficient of d equals zero.
    id_,in_=indices("d","N")
    ps,gs=chart_one(5,False,False,flux_coordinates=True,flux_zero=True,short_lower=True,compress=False)
    f=ps["flux"]
    num=f-N*f.derivative(in_)
    den=clean(f.derivative(in_),[])
    assert num.gcd(den)==1
    print("flux d coefficient zero: constant term and N coefficient are coprime in S")
    single(ps,"flux","N",gs+[den])
    base=ps["Q4_h5"]
    vals=[clean(base.resultant(q,id_),gs+[den]) for q in (ps["Q3_h5"],ps["C42_h5"])]
    assert all(all(n=="S" or v<=0 for n,v in zip(C.names(),q.degrees())) for q in vals)
    assert vals[0].gcd(vals[1])==1
    print("S!=0,L!=0,flux d coefficient zero: univariate degrees",[p.total_degree() for p in vals],"gcd 1")


if __name__=="__main__":
    l_zero()
    flux_zero()
