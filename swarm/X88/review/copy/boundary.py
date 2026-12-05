"""Universal velocity boundary from the raw equations, without division by a.

On the boundary set G=(omF-4)/(16*t*c*d). Keep G variable under the principal
derivation. Compute the homogeneous rows and their true derivatives first; set
a=0, a=1 or G=0 only afterwards.
"""
from collections import defaultdict
from math import comb

from flint import fmpq_mpoly_ctx
from qslib import singular

from hilbert import EXPONENTS, checked_run, hilbert_commands, polynomial_from_basis
from raw import OUTPUT, face, principal_field, row, scores


R = fmpq_mpoly_ctx.get(("a", "u", "v", "eta", "g"))
a, u, v, eta, g = R.gens()
one = R.constant(1)
zero = R.constant(0)


def strip_unit(terms, env):
    """Collect in the independent positions/profiles after omF=4+16*t*c*d*g."""
    groups = defaultdict(lambda: zero)
    for mon, co in terms:
        powers = dict(mon)
        pos = tuple(powers.pop(k, 0) for k in ("t", "c", "d"))
        om = powers.pop("omF", 0)
        f = one * co
        for k in tuple(powers):
            if k in env:
                f *= env[k] ** powers.pop(k)
        for j in range(om+1):
            key = (tuple(n+j for n in pos), tuple(sorted(powers.items())))
            groups[key] += comb(om, j)*4**(om-j)*16**j * g**j * f
    remaining = [(pos, p) for pos, p in groups.items() if p]
    assert len(remaining) == 1, [key for key, _ in remaining]
    (pos, other), p = remaining[0]
    assert not other, other
    return pos, p


def normalized_rows():
    env = dict(a=a, u=u, v=v, eta=eta)
    speeds = {}
    for k, terms in principal_field("velocity").items():
        unit, speeds[k] = strip_unit(terms, env)
        assert unit == tuple(int(k == var) for var in ("t", "c", "d"))
    # For the three positions speeds[k]=Dk/k. The others are Dk itself.
    dg = -g * (speeds["t"]+speeds["c"]+speeds["d"])
    flow = [speeds["a"], speeds["u"], speeds["v"], speeds["eta"], dg]

    def D(f):
        return sum((f.derivative(i)*val for i, val in enumerate(flow)), zero)

    for head, speed in (("r",u), ("s",v)):
        r = speed
        for j in range(2,7):
            r = D(r) + speed*r
            env[head+str(j)] = r
    rows = []
    for name in OUTPUT:
        charge, complete = row(name)
        vel = face(complete, "velocity")
        unit, f = strip_unit(vel, env)
        if name == "L4_H03":
            charge, f = 0, 6*f
        # U=t^nt c^nc d^nd. This includes the phase connection m*(K'/K)_pr=m*a.
        logarithmic = charge*a + sum((n*speeds[k] for n, k in zip(unit, ("t","c","d"))), zero)
        deg = max(scores(complete, "velocity"))
        print(name, "position unit (t,c,d)", unit, "velocity degree", deg, flush=True)
        derivatives = []
        for n in range(3):
            assert all(i+j+k+2*l == deg+n for (i,j,k,l,_), _ in f.terms())
            derivatives.append(f)
            if n < 2:
                f = D(f) + logarithmic*f
        rows.append(derivatives)
    return rows, D


def classify(rows, D):
    mean = u+v
    at_plane = [zero, u, v, eta, g]
    assert rows[0][0].compose(*at_plane) == 16*(u*mean-eta)*(eta+v*mean)
    for root in (u*mean, -v*mean):
        args = [zero, u, v, root, g]
        assert not D(a).compose(*args)
        assert not D(eta-root).compose(*args)
        assert all(not f.compose(*args) for derivatives in rows for f in derivatives)
        # Two independent normals at a fixed smooth point, uniformly in G.
        F, DF = rows[0][:2]
        minor = F.derivative(0)*DF.derivative(3)-F.derivative(3)*DF.derivative(0)
        sample = minor.compose(*args).compose(zero,one,2*one,zero,g)
        assert sample and sample.total_degree() == 0
        print("conic root", root, "normal minor at u=1,v=2", sample)
    print("a=0: Xi/(cdt^2) factorization, 16 row restrictions at order zero, both tangencies: exact")

    chart = fmpq_mpoly_ctx.get(("u", "v", "eta", "g"))
    args = (chart.constant(1), *chart.gens())
    directions = [3*(u+v)-4*a*g, 2*eta-a*(u-v), u*v]
    dehom = lambda f: f.compose(*args, ctx=chart)
    src = [singular.ring(0, chart.names()),
           singular.ideal([dehom(f[0]) for f in rows], chart.names()),
           singular.ideal([dehom(p) for p in directions], chart.names(), name="J"),
           singular.ideal([dehom(D(p)) for p in directions], chart.names(), name="DJ"),
           "option(redSB); ideal B=std(I); ideal C=std(J);",
           singular.emit("rows_mod_directions", "size(reduce(I,C))"),
           singular.emit("directions_mod_rows", "size(reduce(J,B))"),
           singular.emit("tangency", "size(reduce(DJ,C))"),
           singular.emit("basis", "B")]
    values = checked_run("\n".join(src), 120)
    assert all(values[key] == "0" for key in ("rows_mod_directions", "directions_mod_rows", "tangency"))


def boundary_hilbert(rows):
    cover = fmpq_mpoly_ctx.get(("a", "u", "v", "w", "g"))
    A, U, V, w, G = cover.gens()
    polynomials = [f.compose(A,U,V,2*w*w,G,ctx=cover) for ders in rows for f in ders]
    equations = singular.ideal(polynomials, cover.names())
    for label, params, constant in (("generic", ("g",), 26), ("zero", (), 30)):
        src = [singular.ring(0, cover.names()[:4], params=params)]
        if not params:
            src.append("number g=0;")
        src.extend([equations, EXPONENTS, "ideal B=std(I);", *hilbert_commands("B")])
        values = checked_run("\n".join(src), 180)
        result = polynomial_from_basis(values, 4)
        print(label, "boundary Hilbert polynomial (slope, constant)", result, flush=True)
        assert result == (4,constant)


if __name__ == "__main__":
    rows, derivation = normalized_rows()
    classify(rows, derivation)
    boundary_hilbert(rows)
