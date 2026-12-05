"""Fork O: do the ordinary exclusions survive without the transport C_0 of D_eH30?

Same lane code path (ordinary_reduce / nf_poly / nf_witness / minor_field), but the decisive tests use only
P (= projected D_eH30 = projected T_H) and the transports C_+, C_- of the two nonradial scalars, which the
referee's own chart reproduces (own_T.py). Prints, per rate factor, the admissible h degree and, on the
degree-30 factor, a mod-p norm witness with C_+ alone and with C_- alone; on the profile minor, the gcd
over the number field of {T_H, DH} with T_c_sum and with T_d_difference.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from ordinary_transport import calc
from ordinary_reduce import Plane
from affine_graph import Rat
from nf_poly import Field, uni_from_plane
import nf_witness
from level4 import read_basis, unipoly
import minor_field as mf
import sympy as sp


def forms_off_minor(engine):
    p, ans = calc(engine, (2, 3))
    plane = Plane(p.K); one, zero = plane.one, plane.zero
    r, h = plane.r, plane.h
    orig = (r+1)*(h+1)*(r*h-1)*(3*r*h-r-h-1)*(4*r*h+r+h)
    groups = {k: plane.groups(v.n) for k, v in ans.items()}
    lin = lambda g: [g.get(i, zero) for i in ((1,0,0),(0,1,0),(0,0,0))]
    a, b, c0 = lin(groups["c_sum"]); d0, e, f = lin(groups["d_difference"])
    initial = a*e-d0*b; no = b*f-e*c0; nc = d0*c0-a*f
    op, cp = Rat(no, initial), Rat(nc, initial)
    params = [(op.n, op.d), (cp.n, cp.d), (one, one)]
    H = groups["H"]; coefH = H.get((0,0,1), zero)
    H0 = {i: z for i, z in H.items() if i[2] == 0}
    dx = max(i[0] for i in H0); dy = max(i[1] for i in H0)
    ep = Rat(-plane.insert(H0, params), coefH*op.d**dx*cp.d**dy)
    params[2] = ep.n, ep.d
    guard = orig*initial*coefH*(op.n-4*op.d)
    forms = {}
    for name, g in groups.items():
        v = plane.strip(plane.insert(g, params), guard)
        if v: forms[name] = v
    return plane, forms, guard


def main(engine):
    plane, forms, guard = forms_off_minor(engine)
    P = forms["DH"]
    print("P equals projected T_H:", P == forms["T_H"], flush=True)
    sets = {"C+": ["T_c_sum"], "C-": ["T_d_difference"], "C+,C-": ["T_c_sum", "T_d_difference"]}
    for label, keys in sets.items():
        q = None
        for k in keys:
            res = P.resultant(forms[k], "h"); assert res
            q = res if q is None else q.gcd(res)
        q = q//q.gcd(q.derivative("r")); q = q/q.leading_coefficient()
        facs = q.factor()[1]
        print(label, "squarefree r-bound degree", q.degrees()[0], "factor degrees",
              sorted(int(f.degrees()[0]) for f, _ in facs), flush=True)
        for fct, _ in facs:
            K = Field(uni_from_plane(fct)); g0 = K.from_plane(guard)
            deg = K.mod.degree()
            if not g0:
                print("  r degree", deg, "guard identically zero"); continue
            common = K.from_plane(P)
            if deg > 2:
                # monic cofactor after removing the forbidden root, witnessed by these transports only
                ys = [K.from_plane(forms[k]) for k in keys]
                u, hh = sp.symbols("u h")
                basis = read_basis("minor_rur_r.txt")
                qq = unipoly(u, next(f for f in basis if f.free_symbols == {u}))
                if qq % K.mod:
                    print("  r degree", deg, "not the minor field: no witness attempted"); continue
                ok = nf_witness.generic_witness(K, common, ys, g0, "minor_rur_r.txt")
                print("  r degree", deg, label, "norm witness", ok, flush=True)
                continue
            for k in keys:
                common = K.gcd(common, K.from_plane(forms[k]))
            while len(common) > 1:
                den = K.gcd(common, g0)
                if len(den) == 1: break
                common, rem = K.divmod(common, den); assert not rem
            print("  r degree", deg, label, "admissible h degree", len(common)-1, flush=True)
    # profile minor: gcd over the degree-30 field with the alternative transports
    spec, allrows = calc(engine, (2, 3))
    pl = Plane(spec.K); g = {k: pl.groups(v.n) for k, v in allrows.items()}
    x, q, rate = mf.rates("minor_rur_r.txt")
    for fac, _ in sp.factor_list(q)[1]:
        K = Field(unipoly(x, fac))
        val = lambda t: (unipoly(x, sp.fraction(t)[0])*K.inv(unipoly(x, sp.fraction(t)[1]))) % K.mod
        rv, hv = [val(t) for t in rate]
        eq = mf.coefficients(K, g, rv, hv)
        piv, lin = mf.linear(K, eq)
        free = [i for i in range(3) if i not in piv]
        param = [None]*3
        if free: param[free[0]] = [K.zero, K.one]
        for i, row in zip(piv, lin):
            param[i] = K.trim([-row[-1], -row[free[0]] if free else K.zero])
        omega, chi, eta = reversed(param)
        polys = {}
        for k, coef in eq.items():
            p = []
            for ex, v in coef.items():
                f = [K.one]
                for a_, n_ in zip((omega, chi, eta), ex): f = K.mul(f, K.power(a_, n_))
                p = K.add(p, K.scale(f, v))
            polys[k] = p
        guard4 = K.add(omega, [type(K.one)([-4])])
        for b0 in ("DH", "T_c_sum", "T_d_difference"):
            print("minor: gcd(T_H,", b0, ") o-degree", len(K.gcd(polys["T_H"], polys[b0]))-1, flush=True)
        base = K.gcd(polys["T_H"], polys["DH"])
        print("minor field degree", K.mod.degree(), "free", free, "gcd(T_H, DH) degree", len(base)-1)
        for k in ("T_c_sum", "T_d_difference", "T_DH"):
            cm = K.gcd(base, polys[k]) if polys[k] else base
            while len(cm) > 1:
                b2 = K.gcd(cm, guard4)
                if len(b2) == 1: break
                cm, rem = K.divmod(cm, b2); assert not rem
            print("  with", k, "admissible o degree", len(cm)-1, flush=True)
    print("complete")


if __name__ == "__main__":
    main(sys.argv[1])
