"""X83 wall.md 'The first transverse order excludes the survivor', redone without H40 on the larger stratum that the
twelve h_FFFF-free faces leave at B = 4 (wall9.py): hFF = hFFF = 3, omF = omG = lFG = 0, lFF = -lGG, with lGG,
mFFF, mFFG, mFGG, mGGG free (hFFFF does not occur). X83's own linearization (wall_normal.py, imported) is used; the
profile-dependent T coefficient is split into columns T * (profile monomial), as X83 does with one column m T.
Full column rank of the constant matrix at X = 2 forces every column into the 2 mu cutoff."""
import sys
from pathlib import Path
import sympy as s

sys.path.insert(0, str(Path("swarm/X83").resolve()))
sys.path.insert(0, str(Path("swarm/X78/review/cont/wall").resolve()))
import wall_normal as WN  # noqa: E402
from own_engine import load_raw, polarized, make_face, evaluate  # noqa: E402

X, T, b = WN.X, WN.T, WN.b
n, v = WN.n, WN.v
lam, m1, m2, m3, m4 = s.symbols("lam m1 m2 m3 m4")
PROF = (lam, m1, m2, m3, m4)


def main(maxder=1):
    raw = load_raw()
    pol = polarized(raw)
    ctx = make_face(N=6)
    names = ctx['R'].names()
    layers = {}
    for key, items in pol.items():
        if key == "H40":
            continue
        row = evaluate(ctx, raw, items)
        k = next(i for i, a in enumerate(row.c) if a)
        assert k+1 < len(row.c)
        layers[key] = row.c[k:k+2]
    print("faces used:", list(layers), flush=True)
    for A in (2, -2):
        base = {key: 0 for key in names}
        base.update(dict(x=X, b=b, h=1, hFF=3, hFFF=3, lFF=-lam, lGG=lam, mFFF=m1, mFFG=m2, mFGG=m3, mGGG=m4,
                         Z0=A))
        var = {key: 0 for key in names}
        for j in range(9):
            var[f"Z{j}"] = v[j]
        g, e = X, s.S.Zero
        for j in range(9):
            base[f"l{j}"] = WN.r*g
            var[f"l{j}"] = n[j]+WN.r*e
            e = WN.linD(e)+s.diff(g, X)*b*A*T
            g = WN.dx(g)
        forms = []
        for key, (c0, c1) in layers.items():
            val, l = WN.coefficients(c0, base, var, names)
            assert s.expand(val) == 0, (key, val)
            forcing, _ = WN.coefficients(c1, base, dict.fromkeys(names, 0), names)
            row = s.expand(l+T*forcing)
            assert not s.diff(row, T, 2)
            col = s.diff(row, T)
            assert s.expand(col-b*col.subs(b, 1)) == 0
            row = s.expand(row.subs(b, 1))
            f = row
            for d in range(maxder+1):
                forms.append(((key, d), f))
                f = WN.linD(f)
        jets = sorted({z for _, f in forms for z in f.free_symbols if z in n or z in v}, key=str)
        # linear coefficients of the jets must not depend on the free profiles
        dep = [(tag, z) for tag, f in forms for z in jets if s.diff(f, z).free_symbols & set(PROF)]
        print("A", A, "jets", jets, "jet coefficients depending on free profiles:", dep[:5], flush=True)
        monos = set()
        for tag, f in forms:
            tc = s.Poly(s.expand(s.diff(f, T)), *PROF)
            monos |= set(tc.monoms())
        monos = sorted(monos)
        cols = list(jets)+[("T", mo) for mo in monos]
        mat = []
        for tag, f in forms:
            tc = s.Poly(s.expand(s.diff(f, T)), *PROF)
            rowv = [s.diff(f, z) for z in jets]+[tc.coeff_monomial(mo) for mo in monos]
            if not dep:
                model = sum(c*z for c, z in zip(rowv, jets))+T*sum(
                    tc.coeff_monomial(mo)*s.prod(p**k for p, k in zip(PROF, mo)) for mo in monos)
                assert s.expand(model-f) == 0
            mat.append(rowv)
        M = s.Matrix(mat)
        M2 = M.subs(X, 2)
        rk = M2.rank()
        print("A", A, "rows", len(forms), "columns", len(cols), "(jets", len(jets), ", T-monomials", len(monos),
              ") rank at X=2:", rk, flush=True)
        print("  T monomials in (lam, mFFF, mFFG, mFGG, mGGG):", monos, flush=True)
        if dep:
            print("  jet coefficients depend on profiles: the constant-matrix argument does not apply as is")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2)   # default 2 (D^0..D^2), the run recorded in wall9_normal.txt; 1 gives rank 13 of 15
