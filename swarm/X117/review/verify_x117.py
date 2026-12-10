"""X117 proof referee: checks of the two new face lemmas' data (internally checked, not independent).

A. Replay lean/gen/supercritical_slope.py with its write redirected to a temporary file; the SHA-256 must equal the
   register row and the file on disk. Integer lint of the data file (the 2^64 hash pitfall).
B. The three faces of the data file (radial, trace, mixed) against the w = 2 faces of C3, L4_W11, W30 computed by the
   X78 verdict-5 referee's own engine (swarm/X78/review/v5/own_v5_faces.py, own Frenet dictionary and Laurent
   arithmetic, raw rows of X64/X73), here run with beta SYMBOLIC (the referee ran beta = 1). The face of each row is
   the set of layers T^i (spin degree j) of least weight i - 2j; the extra layer carries res(t z) =: B. The check:
   engine face (x1 -> h - x^2 + beta B, l1 -> u, z0 -> 1, z1 -> p, z2 -> v + p^2) equals kappa * beta^e * (lane face
   at b = beta B), for a rational kappa != 0 and an integer e. This tests the lane's b = beta t z, not only beta = 1.
C. The lane's three polynomials reproduce X78's transcript lines (logarithmic_faces.txt): the C, W combination, the
   L-coefficient of the C face, the exceptional quartic, and the 1 < w < 2 mixed face.

Run from the worktree root: swarm/sw run X117 swarm/X117/review/verify_x117.py
"""
import hashlib
import re
import sys
import tempfile
import time
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "lean/QS/Data/SupercriticalSlope.lean"
REGISTER = "71e104b1c019153ece13bde6170cb66fc5235b9cc6cfe37a95fa860ce326f3f0"

t0 = time.time()
# ---------------------------------------------------------------- A
sys.path.insert(0, str(ROOT / "lean/gen"))
import supercritical_slope as gen  # noqa: E402

out = Path(tempfile.mkdtemp()) / "SupercriticalSlope.lean"
gen.DEST = out
gen.main()
sha_replay = hashlib.sha256(out.read_bytes()).hexdigest()
sha_disk = hashlib.sha256(DATA.read_bytes()).hexdigest()
print("A replay sha256", sha_replay)
print("A disk   sha256", sha_disk)
assert sha_replay == REGISTER == sha_disk
ints = [int(m) for m in re.findall(r"(?<![\w.^])(\d+)(?![\w.])", DATA.read_text().split("namespace", 1)[1])]
big = max(ints)
print("A integer literals:", len(ints), "largest", big, "(< 2^64:", big < 2**64, ")")
assert big < 2**64

x, l, p, b, h, u, v, B, beta = sp.symbols("x l p b h u v B beta")
radial, trace, mixed = gen.pole_faces()
lane = {"C3": radial, "L4_W11": trace, "W30": mixed}
for k, f in lane.items():
    print("lane face", k, ":", f)

# ---------------------------------------------------------------- B
sys.path.insert(0, str(ROOT / "swarm/X78/review/v5"))
import own_v5_faces as ov  # noqa: E402

Rg, G, names = ov.jet_ring([], "xlz")
one = Rg.constant(1)
syms = {n: sp.Symbol(n) for n in names}
zi = [names.index(f"z{k}") for k in range(ov.NJ)]
for key in ("C3", "L4_W11", "W30"):
    groups, mrow, mneg = ov.row_info(ov.RAW, ov.POL[key])
    L = ov.Lau(10 ** 6, Rg.constant(0))
    D = ov.make_D(L, G, names, "xlz", None)
    val = ov.frenet(L, {0: G["x0"]}, {0: G["l0"]}, {0: G["z0"]}, G["b"], D, one)  # beta symbolic
    prof = {q: G[q] for q in ov.PROF}
    prof["hF"] = G["h"]
    s = ov.evaluate(L, val, prof, groups, one, 10 ** 6)
    lay = {}
    for e, c in s.items():
        for ex, q in c.to_dict().items():
            j = sum(ex[i] for i in zi)
            lay.setdefault((e, j), {})[ex] = q
    def faces(w):
        lo = min(i - w * j for i, j in lay)
        return {k for k in lay if k[0] - w * k[1] == lo}
    crit = sorted(faces(2))
    j0 = min(j for _, j in crit)
    # every w in (1, 2) has the single layer of least spin degree in the w = 2 face (linearity in w)
    mid = faces(sp.Rational(3, 2))
    assert len(mid) == 1 and mid == faces(1) & faces(2) and next(iter(mid))[1] == j0, key
    assert len(crit) == 2 and sorted(j for _, j in crit) == [j0, j0 + 1], key
    face = 0
    for (i, j) in crit:
        face += B ** (j - j0) * ov.to_sym(Rg.from_dict(lay[(i, j)]), names, syms)
    used = {str(z) for z in face.free_symbols}
    allowed = {"x0", "x1", "l0", "l1", "z0", "z1", "z2", "h", "b", "B"}
    assert used <= allowed, (key, used - allowed)
    face = sp.expand(face.subs({syms["z0"]: 1, syms["x0"]: x, syms["x1"]: h - x**2 + beta * B, syms["l0"]: l,
                                syms["l1"]: u, syms["z1"]: p, syms["z2"]: v + p**2, syms["b"]: beta},
                               simultaneous=True))
    ref = sp.expand(lane[key].subs(b, beta * B))
    ratio = sp.factor(sp.cancel(face / ref))
    print("B", key, "layers", crit, "engine/lane =", ratio)
    assert ratio.free_symbols <= {beta} and ratio != 0
    kappa, e = sp.Poly(ratio * beta**20, beta).LC(), sp.Poly(ratio * beta**20, beta).degree() - 20
    assert sp.expand(ratio - kappa * beta**e) == 0

# ---------------------------------------------------------------- C
X = sp.Symbol("X")
s0 = {x: X}
assert sp.expand(2 * radial + trace + 4 * (13 * x * p - 5 * x**2 + h + 5 * b)) == 0
print("C 2 radial + trace = -4 (13XP - 5X^2 + h + 5B)")
pp = (5 * X**2 - h - 5 * b) / (13 * X)
D0 = lambda y, sp_: sp.together(sp.diff(y, X) * (h - X**2 + b) + sp.diff(y, b) * b * (pp - sp_))  # noqa: E731
Lsym = sp.Symbol("Ls")
c = sp.together(radial.subs({x: X, l: Lsym, p: pp, v: D0(pp, Lsym)}, simultaneous=True))
cL = sp.factor(sp.diff(c, Lsym))
print("C coefficient of L in the radial face:", cL)
assert sp.simplify(cL / ((40 * b - 7 * X**2 + 4 * h) / (13 * X))).free_symbols == set()
special = sp.factor(c.subs(b, (7 * X**2 - 4 * h) / 40))
print("C radial face on the pivot 40B = 7X^2 - 4h:", special)
assert sp.simplify(special / ((6265 * X**4 - 2168 * X**2 * h + 976 * h**2) / X**2)).free_symbols == set()
speed = sp.factor(sp.solve(c, Lsym)[0])
dl = sp.factor(D0(speed, speed))
m = sp.factor(mixed.subs({x: X, l: speed, p: pp, u: dl, v: D0(pp, speed)}, simultaneous=True))
interior = sp.factor(m.subs(b, 0))
target = (13230 * X**8 - 19775 * X**6 * h + 12712 * X**4 * h**2 - 1844 * X**2 * h**3 + 672 * h**4) / \
    (X**2 * (-7 * X**2 + 4 * h)**2)
print("C mixed face at b = 0:", interior)
assert sp.simplify(interior / target).free_symbols == set()
print("time %.1f s" % (time.time() - t0))
print("EXIT 0")
