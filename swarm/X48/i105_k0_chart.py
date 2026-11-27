# Last updated 2026-11-27 10:30 by X48
"""Separate K0 by eliminating the rank-divisor coordinate."""
import argparse
from itertools import combinations

from i105_exact import P, FREE, Laurent, SCRATCH
from m40_red import _coeffs_in
from i105_order2 import normalized_direction, load_normal
from i105_geometry import primitive, shape
from qslib import msolve


def substitute(f, j, top, den, ring):
    """Clear exactly the powers of an affine pivot before substituting."""
    if not f:
        return f
    d = f.degrees()[j]
    return ring.norm(sum((p*top**k*den**(d-k)
                          for k,p in _coeffs_in(f,j,ring.ctx).items()),ring.zero))


def chart(prime):
    ring=Laurent(FREE,prime)
    d,num=normalized_direction()
    if prime is not None:
        d,num=ring.reduce(d),list(map(ring.reduce,num))
    _,_,normal,_,_,_,cols,*_=load_normal(ring)
    x=ring.names.index("e6_4")
    assert d.degrees()[x] == 1
    den=d.derivative(x)
    top=-d.compose(*[ring.zero if i==x else v for i,v in enumerate(ring.ctx.gens())])
    fs=[primitive(substitute(num[j],x,top,den,ring),ring) for j in cols]
    g=fs[0]
    for f in fs[1:]:
        g=g.gcd(f)
    # Factors of den are units on this chart.
    while (common:=g.gcd(primitive(den,ring))).total_degree():
        g/=common
    return ring,d,num,normal,cols,top,den,fs,g


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prime",type=int)
    ap.add_argument("--loci",action="store_true")
    args=ap.parse_args()
    ring,r,num,normal,cols,top,den,fs,g=chart(args.prime)
    print("rank-divisor e6_4 pivot",den,flush=True)
    print("K0 projections",[(normal[j],shape(f)) for j,f in zip(cols,fs)],flush=True)
    print("gcd",str(g) if len(g)<30 else shape(g),flush=True)
    print("gcd factors",[(shape(f),m) for f,m in g.factor()[1]],flush=True)
    j=ring.names.index("e5_1")
    print("coefficient of e5_1 factors",[(shape(f),m) for f,m in g.derivative(j).factor()[1]],
          flush=True)
    for f in fs:
        print("projected quotient",f/g,flush=True)
    print("quotient sizes",[len(f/g) for f in fs],flush=True)
    if args.loci:
        h,s = [ring.v[n] for n in ("ph","ps")]
        k=ring.names.index("e3_1")
        pols=[primitive(f/g,ring) for f in fs]
        mid=pols[1]
        assert mid.degrees()[k]==1
        a=mid.derivative(k)
        b=a*ring.v["e3_1"]-mid
        proj=[primitive(substitute(f,k,b,a,ring),ring) for f in [pols[0],pols[2],den]]
        print("projection quotient polys onto h,s",
              [[(shape(d),m) for d,m in f.factor()[1]] for f in proj],flush=True)
        j=ring.names.index("ps")
        ps_pivot=den.derivative(j)
        ps_numerator=ps_pivot*s-den
        restricted=primitive(substitute(r,j,ps_numerator,ps_pivot,ring),ring)
        print("R after D=0 eliminates s",
              [(shape(f),m) for f,m in restricted.factor()[1]],flush=True)
        flds=[*FREE,"ph","ps"]
        p=ring.prime
        if p is None:
            return
        for name, rows, dims in [
            ("offD_quotients",proj[:2],["ph","ps"]),
            ("onD", [primitive(f,ring) for f in [den,r,*(num[j] for j in cols)]],flds),
        ]:
            guards=[h*s,proj[2]] if name=="offD_quotients" else [h*s]
            path=SCRATCH/f"i105_K0_{name}.ms"
            w=msolve.write_input(path,rows,p,dims,guards=guards)
            print(name,"input sha",w.sha256,flush=True)
            out=msolve.run_msolve(path,timeout=60,threads=4,mode="g2",linalg=2)
            print(out.summary(),flush=True)
            if not out.answer.ok:
                raise SystemExit(3)
            print("vdim",out.answer.vdim(),flush=True)
            if not out.answer.is_unit:
                sups=[{v.split("^")[0] for v in m.split("*")} for m in out.answer.leading_monomials()]
                height=next(k for k in range(len(out.answer.variables)+1)
                            if any(all(set(x)&s for s in sups)
                                   for x in combinations(out.answer.variables,k)))
                print("dimension",len(out.answer.variables)-height,flush=True)
            if len(out.answer.basis)<20:
                print("basis",[f if len(f)<250 else f[:100]+"..." for f in out.answer.basis],flush=True)


if __name__=="__main__":
    main()
