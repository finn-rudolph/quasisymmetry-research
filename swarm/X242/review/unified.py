"""One projection per profile. No split by A or D.

Run SW_MEM_GB=5 swarm/sw run X242 swarm/X242/review/unified.py
from repository root. Reuses the writer's eight equations (independently
checked in direct.py), Bareiss interpolation and residue field maps.
"""
import determinants as det
from coefficients import make, matrix, group


def inputs(case):
    a, eq = make(case)
    # First lower degrees using RC from M3, even before solving Q3.
    m = eq["M3"]
    d = a.diff(a.diff(m, "R"), "C")
    assert a.inv(d)
    R, C, E, D = a.get("R C E D")
    q = eq.pop("Q3")
    # T = E - R/2. Store T in the R position for the matrix helper.
    shifted = a.sub(q, E=E+R/2)
    print(case, "Q3 shifted R pivot", a.diff(shifted, "R"), "M3 RC", d, flush=True)
    r = a.sub(a.solve(shifted, "R"), E=R)
    assert not a.sub(q, R=r, E=R+r/2)
    for k,p in eq.items():
        count = 0 if k=="M3" else 2 if k in ["M6","H6"] else 1
        for _ in range(count):
            u,v = divmod(p, R*C)
            assert p == u*R*C+v
            p = a.red(d*p-m*u)
        eq[k] = a.sub(p, R=r, E=R+r/2)
        assert all(not e or name in "gDWRCF" for name,e in zip(a.names,eq[k].degrees()))
    assert [max(group(a,p,dict(R=1,C=1,F=1))) for p in eq.values()]==[2]*5+[3]*2
    alpha = a.solve(a.A,"D")
    beta = (98-70610*a.g0)/3597 if case==3 else (668749130-2433226290*a.g0)/2188184501
    # F^3 column vanishes at beta. Move D-beta onto this vector coordinate.
    rows = matrix(a,eq)
    cols = sorted({tuple(m[a.idx[k]] for k in "RCF") for p in rows for m in p.to_dict()})
    assert len(cols)==20 and cols[0]==(0,0,0) and cols[3]==(0,0,3)
    for row in rows:
        term = a.coeff(row,F=3)
        assert not a.sub(term,D=beta)
    print(case, "entire F^3 column divisible by D-beta",flush=True)
    return a,eq,[alpha,beta]


def normalized(mat,omit,roots,expected):
    # Compute det before column division, hence the extra D-beta.
    p = det.dense(mat,omit)
    t,w = det.bounds(p)
    assert (t-1,w)==expected
    coeff = [s.to_dict() for s in (p.a,p.b)]
    for j in range(w+1):
        row = [tuple(z.get((k,j),0) for z in coeff) for k in range(t-j+1)]
        det.check_mult(row,roots[1],1+(j==w))
        if j==w:
            det.check_mult(row,roots[0],1)
    x = det.modular.gens()[0]
    h,rem = divmod(p.mod(),x-det.red_root(roots[1]))
    assert not rem and (h.total_degree(),h.degrees()[1])==expected
    print(omit,"normalized total and W degrees",t-1,w,"top divisible by (D-alpha)(D-beta)",flush=True)
    return h


def check(case):
    # Use the same Z[G] and reduction as determinants.py on the new inputs.
    det.present = inputs
    a,eq,exc = det.setup(case)
    mat = det.coeffs(a,eq)
    roots = [det.coord(a,v) for v in exc]
    aa,bb = map(det.red_root,roots)
    assert aa!=bb
    x = det.modular.gens()[0]
    f = normalized(mat,(20,21),roots,(37,25))
    h = normalized(mat,(2,6),roots,(38,25))
    k = normalized(mat,(18,21),roots,(36,24))
    # Divide the highest column in each W Sylvester matrix by this factor.
    # This preserves the first coordinate of the annihilated vector.
    common = (x-aa)*(x-bb)
    res1 = f.resultant(h,1)
    res2 = f.resultant(k,1)
    assert res1.degrees()==(37*25+38*25-25*25,0)
    assert res2.degrees()==(1186,0)
    assert res1.gcd(res2)==common
    r,s = divmod(res1,common)
    u,v = divmod(res2,common)
    assert not s and not v and r.gcd(u).total_degree()==0
    print(case,"Sylvester degrees",res1.total_degree(),res2.total_degree(),"gcd",common,flush=True)
    print(case,"column-scaled degrees",r.total_degree(),u.total_degree(),"gcd 1",flush=True)


if __name__=="__main__":
    for case in (3,1):
        check(case)
