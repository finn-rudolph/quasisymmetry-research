"""Export the polynomial coefficient identities in M165 n0.tex, row V, at its two positions.

SW_CORES=12-15 SW_MEM_GB=6 swarm/sw run X106 lean/gen/stored_vertex.py
The quotient by z^13 records equality through degree 12. These are coefficient identities,
not the subsequent valuation/order arguments.
"""
import re
from fractions import Fraction

import sympy as sp
from flint import fmpq
from stored_c3 import verify_rows, SOURCES
from stored_io import Modules, ROOT
from stored_sums import write_sums
from radial import Radial
from collision_faces import PARAMS


def vertex(pos,mods,transcript):
    block=transcript.split(f"line {pos}: X89 radial engine,")[1].split("line (1,")[0]
    cache=Radial(15,(1,3),{},PARAMS,position=pos,indices=(0,3,6,1,2,4,7),reparam=True)
    vals,rem=cache.solve()
    assert cache.pivots==(0,3,6)
    ctx=cache.ring
    variables=dict(zip(ctx.names(),ctx.gens(),strict=True))
    z,g,k=[variables[n] for n in ("z","g","k")]
    one=ctx.constant(1)
    zpow=z**13
    def layer(f,h=0,order=None,gk=False,zmax=12):
        terms={}
        for ex,c in f.terms():
            e=list(ex)
            if e[1]!=h or e[0]>zmax or (order is not None and e[0]!=order): continue
            if gk and (e[ctx.names().index("g")] or e[ctx.names().index("k")]): continue
            e[1]=0
            if order is not None: e[0]=0
            terms[tuple(e)]=c
        return ctx.from_dict(terms)
    s0,s1=vals[2]
    A,B=rem[1]
    F=cache.cut(A*A+A*B*s1-B*B*s0,12)
    r0=layer(A)
    ru=layer(cache.cut(A+B*s1,12))
    # Read the actual printed factors on the k=0 axis.
    factors=re.search(r"k = 0: \[z\^6\] r0 = (.*?), \[z\^6\] rU = (.*?), F\(z,0\) = (.*?) z\^12",block).groups()
    def in_g(s):
        G=sp.Symbol("g")
        p=sp.Poly(sp.sympify(s,locals={"g":G}),G)
        return sum((g**int(i[0])*fmpq(int(c.p),int(c.q)) for i,c in p.terms()),ctx.constant(0))
    f0,fu,prod=map(in_g,factors)
    slope=fmpq(Fraction(re.search(r"\[z\^5\] rU = \((.*?)\) k",block)[1]).numerator,
               Fraction(re.search(r"\[z\^5\] rU = \((.*?)\) k",block)[1]).denominator)
    h0=layer(F)
    quotient=(r0*ru-h0)/zpow
    assert not layer(s0)
    assert layer(r0,order=6).subs({"k":0}) == f0
    assert layer(ru,order=6).subs({"k":0}) == fu
    ids=[("V1 s1 restriction",[(one,layer(s1)),(-z**3,g/(12*pos[1]*pos[2]))]),
         ("V2 boundary norm through z^12",[(one,h0),(-r0,ru),(zpow,quotient)]),
         ("V3 coefficients of r0 through order 5",[(one,layer(r0,zmax=5)),(-z**5,slope*k)]),
         ("V3 coefficients of rU through order 5",[(one,layer(ru,zmax=5)),(-z**5,slope*k)]),
         ("V3 norm coefficient at z^10",[(one,layer(F,order=10)),(-slope*k,slope*k)]),
         ("V3 norm on k=0",[(one,h0.subs({"k":0})),(-z**12,prod)]),
         ("V3 product of printed factors",[(one,prod),(-f0,fu)])]
    # The source's V4 masks g=k=0 before taking the constant and first h layers.
    bs=layer(B,gk=True)
    first=fmpq(int(re.search(r"B_1\(z,0\) = \{3: (-?\d+)",block)[1]))
    ids.append(("V4 B1",[(one,bs),(-z**3,ctx.constant(first)),
                          (-z**4,27*(variables["lGG"]+variables["omG"]**2)/2)]))
    mult={2:20,4:-9,7:9}
    coeff={2:fmpq(-21,2),4:fmpq(-5),7:fmpq(5)}
    D=ctx.constant(0)
    for j,(a,b) in rem.items():
        if j not in (1,2,4,7): continue
        assert not layer(a,gk=True), j
        if j==1: continue
        ids.append((f"V4 B{j} multiple",[(one,layer(b,gk=True)),(ctx.constant(-coeff[j]),bs)]))
        D+=mult[j]*cache.cut(A*b-B*a,12)
    ratio=Fraction(re.search(r"\[h z\^9\] D_\* = (-?\d+/\d+)",block)[1])
    f=fmpq(ratio.numerator,ratio.denominator)
    ids.append(("V4 first h layer through z^9",[(one,layer(D,1,gk=True,zmax=9)),(-z**9,ctx.constant(f))]))
    preds=[(one,ctx.constant(f))]
    for j,mu in mult.items():
        preds.extend([(-mu*layer(A,1,6,True),layer(rem[j][1],0,3,True)),
                      (mu*layer(B,0,3,True),layer(rem[j][0],1,6,True))])
    ids.append(("V4 first-h minor coefficients",preds))
    for label,terms in ids:
        assert not sum((a*b for a,b in terms),ctx.constant(0)),label
    mod="NZeroVertex"+"".join(map(str,pos))
    assert len(ids)==13
    write_sums(mods,mod,ids,ctx.names(),f"M165 verify.txt V1–V4 at {pos}, 13 polynomial relations "
               "among the generator-extracted radial layers. The generator checks the vanishing s0 "
               "and A layers and the two order-six factors")


def main():
    paths=[p for p in SOURCES if any(k in p for k in ["verify9","generators.py","own.py","C3.txt","res_L45"])]
    paths+=["swarm/M165/verify.py","swarm/M165/verify.txt","swarm/X89/radial.py","swarm/X89/collision_faces.py"]
    mods=Modules(__file__,paths)
    verify_rows()
    text=(ROOT/"swarm/M165/verify.txt").read_text()
    for pos in [(1,3,5),(1,2,3)]: vertex(pos,mods,text)
    mods.register()

if __name__=="__main__":
    main()
