"""M154 first test, step 5: the first transverse order at the two h_F = 0 survivors of the wall (B = 4):
L = 4X/3 and L = 4X, on their profile strata (from wall_h0_const.py), adapting X83's wall_normal.py (h_F = 1,
one survivor) to h_F = 0 (dX = -X^2).  Normal coordinates n = l - r x, v = Z - A (A = +-2), T; linear forms of the
normalized rows and their D-derivatives in the columns n0..n2, v0..v3, T.  Full column rank 8 would put every normal
coordinate, T included, into the cutoff 2 mu: no such prime.  Rank at random rational points (X, free profiles);
then the gcd of some 8x8 minors over Q[X, free profiles].
"""
from pathlib import Path
import sys, random, itertools
import sympy as s

sys.path.insert(0, str(Path("swarm/X78/review/cont/wall").resolve()))
from own_engine import load_raw, polarized, make_face, evaluate

X, T, b = s.symbols("X T b")
omG, lGG, mGGG = s.symbols("omG lGG mGGG")
n = s.symbols("n0:9"); v = s.symbols("v0:9")
F = -X**2
def dx(f): return s.expand(F*s.diff(f, X))

def coefficients(poly, base, var, names):
    f0 = f1 = s.S.Zero
    for mon, c in poly.to_dict().items():
        terms = [(key, k) for key, k in zip(names, mon) if k]
        zero = [(key, k) for key, k in terms if base[key] == 0]
        if len(zero) > 1 or any(k > 1 for key, k in zero): continue
        if zero and var[zero[0][0]] == 0: continue
        cf = s.Rational(int(c.p), int(c.q))
        product = cf*s.prod(base[key]**k for key, k in terms if base[key] != 0)
        if zero:
            f1 += product*var[zero[0][0]]
        else:
            f0 += product
            f1 += sum(cf*k*var[key]*s.prod(base[y]**(j - int(key == y)) for y, j in terms)
                      for key, k in terms if var[key] != 0)
    return s.expand(f0), s.expand(f1)

STRATA = {
    "L=4X/3": (s.Rational(4, 3), dict(hFF=0, omF=0, hFFF=0, lFF=0, lFG=0, hFFFF=0, mFFF=0, mFFG=0, mFGG=0,
                                       omG=omG, lGG=lGG, mGGG=mGGG)),
    "L=4X": (s.Integer(4), dict(hFF=0, omF=-8, hFFF=0, lFF=-12, lFG=4*omG, hFFFF=0, mFFF=-36, mFFG=22*omG,
                                 mFGG=8*lGG, omG=omG, lGG=lGG, mGGG=mGGG)),
}

def main():
    raw = load_raw(); pol = polarized(raw); ctx = make_face(N=6); names = ctx['R'].names()
    layers = {}
    for key, items in pol.items():
        row = evaluate(ctx, raw, items)
        k = next(i for i, a in enumerate(row.c) if a)
        layers[key] = row.c[k:k+2]
    random.seed(154)
    for tag, (r, prof) in STRATA.items():
        def linD(f):
            return s.expand(dx(f) - r*X*T/2*s.diff(f, T)
                            + sum(s.diff(f, z)*w for jets in (n, v) for z, w in zip(jets, jets[1:])))
        for A in (2, -2):
            base = {key: 0 for key in names}
            base.update(dict(x=X, b=b, h=0, Z0=A)); base.update(prof)
            var = {key: 0 for key in names}
            for j in range(9): var[f"Z{j}"] = v[j]
            g, e = X, s.S.Zero
            for j in range(9):
                base[f"l{j}"] = r*g
                var[f"l{j}"] = n[j] + r*e
                e = linD(e) + s.diff(g, X)*b*A*T
                g = dx(g)
            rows = {}
            for key, (c0, c1) in layers.items():
                val, lin = coefficients(c0, base, var, names)
                if s.expand(val) != 0:
                    print(tag, A, key, 'base value NOT zero:', s.factor(val)); continue
                forcing, _ = coefficients(c1, base, dict.fromkeys(names, 0), names)
                row = s.expand(lin + T*forcing)
                assert not s.diff(row, T, 2)
                col = s.diff(row, T)
                assert s.expand(col - b*col.subs(b, 1)) == 0
                rows[key] = row.subs(b, 1)
            sel, tags = [], []
            for key in rows:
                sel.append(rows[key]); tags.append((key, 0))
                sel.append(linD(rows[key])); tags.append((key, 1))
            cols = (*n[:3], *v[:4], T)
            keep = [i for i, f in enumerate(sel) if not any(f.has(z) for z in (*n[3:], *v[4:]))]
            sel = [sel[i] for i in keep]; tags = [tags[i] for i in keep]
            for f in sel:
                assert s.expand(f - sum(s.diff(f, c)*c for c in cols)) == 0
            mat = s.Matrix([[s.expand(s.diff(f, c)) for c in cols] for f in sel])
            extra = set().union(*[set(map(str, f.free_symbols)) for f in sel]) - {*(str(c) for c in (*n, *v, T)), 'X', 'omG', 'lGG', 'mGGG'}
            assert not extra, extra
            # the forms must be linear in the columns (higher jets than the columns must not occur)
            hi = [f for f in sel if any(f.has(z) for z in (*n[3:], *v[4:]))]
            ranks = []
            for trial in range(3):
                pt = {X: s.Rational(random.randint(2, 50), random.randint(1, 9)), omG: random.randint(-20, 20),
                      lGG: random.randint(-20, 20), mGGG: random.randint(-20, 20)}
                ranks.append(mat.subs(pt).rank())
            print(tag, 'A', A, 'rows kept (only these columns)', len(sel), [k for k in tags],
                  'rank of [n0..n2, v0..v3, T] at 3 random points:', ranks, flush=True)
            # rank without the T column, to see whether T is forced
            ranks0 = [mat[:, :7].subs({X: s.Rational(7, 3), omG: 3, lGG: -5, mGGG: 11}).rank()]
            print('   rank without T column at one point:', ranks0, flush=True)
            Path(f"swarm/M154/brief/wall_normal_h0_{'a' if r == s.Rational(4,3) else 'b'}_{A}.txt").write_text(
                "\n".join(f"{t}|{[str(x) for x in mat.row(i)]}" for i, t in enumerate(tags)) + "\n")
    print('EXIT 0')

if __name__ == '__main__': main()
