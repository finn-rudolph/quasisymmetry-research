"""Exact alternative-2 exclusion, including all jet and profile strata.

Run from the repository root:
    swarm/sw run X75 swarm/X75/alt2_certificate.py
"""
from flint import fmpq, fmpq_mpoly_ctx, fmpq_poly
from qslib import singular

from jet_ideal import equations, trim_polys
from pole_series import Expansion
from project_pole import base_project
from triangular import eliminate

ROWS = ["C3", "L4_W11", "W", "L4_H03", "L5_H22"]


def first_coefficients():
    e = Expansion(4)
    v = e.vars
    mixed = e.row("L5_W12")
    trace = e.row("L4_W11")
    lower = e.row("C3")
    assert mixed[-5] == -60*v['v1']
    assert trace[-3] == 8*(3*v['v1']*v['z0']+v['z1'])
    replacements = list(e.ring.gens())
    for name in ['v1','z1']:
        replacements[list(v).index(name)] = e.ring.constant(0)
    assert mixed[-4].compose(*replacements) == 12*(v['hF']-2*v['X']**2)
    replacements[list(v).index('hF')] = 2*v['X']**2
    assert lower[-4].compose(*replacements) == 16*(
        v['X']**2*(fmpq(29,2)-v['omF']-4*v['X']*v['omG'])-v['hFF'])
    print("Leading rows force v1=z1=0, hF=2X^2 and hFF=X^2(29/2-omF-4X omG).",flush=True)


def certify_unit(label, variables, polynomials):
    # Asking for a representation of 1 and multiplying it back makes the
    # result checkable without any reliance on the algorithm's GB status.
    script = singular.ring(0,variables) + "\nideal I = " + ",\n".join(polynomials) + ";\n"
    script += "ideal target=1; matrix A=lift(I,target); matrix product=matrix(I)*A;\n"
    script += singular.emit("unit","product[1,1]==1")
    result = singular.run(script, timeout=60)
    if not result.ok:
        raise RuntimeError(f"{label}: {result.summary()} {result.error_lines}")
    assert result.value("unit") == "1", (label,result.values)
    print(label, "verified I*A=1;", result.summary(), flush=True)


def zero_chart():
    e,eq=equations(10,0,ROWS)
    eq=eliminate(e,eq)
    names,polys=trim_polys(e,eq)
    certify_unit("X=0, beta=1",names,[p for _,p in polys])


def univariate(p):
    coeffs=[0]*(p.degrees()[0]+1)
    for (j,k),c in p.terms():
        assert k==0
        coeffs[j]=c
    return fmpq_poly(coeffs)


def nonzero_chart():
    e,eq=equations(7,1,ROWS)
    eq=eliminate(e,eq)
    names,polys=trim_polys(e,eq)
    certify_unit("X=1, Z=0",names+["ib"],[p for _,p in polys]+["z0","b*ib-1"])

    r,S,conditions=base_project(7,(e,eq))
    plane=fmpq_mpoly_ctx.get(("U","V"))
    def to_plane(f):
        assert all(ex[0]==ex[1]==0 for ex,c in f.terms())
        return plane.from_dict({ex[2:]:c for ex,c in f.terms()})
    S=to_plane(S)
    conditions={name:to_plane(f) for name,f in conditions}
    pairs=[
        ("W_diff0_L4_H03e0","W_common0_W_diff0"),
        ("W_diff0_L4_H03e0","W_common0_L4_H03e0"),
        ("W_diff0_L4_H03e1","W_common1_W_diff0"),
    ]
    common=None
    for (a,b),degree in zip(pairs,[386,419,556]):
        res=univariate(conditions[a].resultant(conditions[b],1))
        assert res.degree()==degree
        common = res if common is None else common.gcd(res)
        print("V resultant",a,b,"degree",degree,"gcd degree",common.degree(),flush=True)
    U,V=plane.gens()
    factors=[160*U**2-1262*U+2491,12*U-53,224*U**2-1738*U+3393,2184*U**2-17876*U+36297]
    expected=univariate(factors[0]*factors[1]**3*factors[2]**7*factors[3]**8)
    assert common/common.leading_coefficient()==expected/expected.leading_coefficient()
    names=["U","V"]
    for h in factors:
        eq=[singular.poly(h,names)]+[singular.poly(f%h,names) for f in conditions.values()]
        eq.append("iS*("+singular.poly(S%h,names)+")-1")
        certify_unit("X=1, Z!=0, factor "+str(h),names+["iS"],eq)


if __name__=="__main__":
    first_coefficients()
    zero_chart()
    nonzero_chart()
    print("All alternative-2 charts excluded over Q for arbitrary complex profile constants.")
