"""Referee's own check of X84 slope_projection.md (fast spin over the (t,x) projection).

Rows from eng.py (own dictionary). Chart: w = 1/(t y), E = w D, s_j = S_j w^-(j+1), y_j = Y_j t^-1 w^-(j+1),
S_0 = a, S_1 = U, S_2 = V, Y_0 = 1, Y_1 = P. Layers (I, K): monomial scale t^I w^K.
Part 1: joint minimal layers of C3, H30, W30, H40 and the lower hull of the trace W11 + 4 t y C3 (own normalization;
equals t times the lane's W11 + 4 y C3).
Part 2 (lambda > 2): w = B t^2, weights a,P,U,V,B = 1,1,2,3,4. Field built here from the definitions:
  E t = t G, G = 2(a - w x); H = E log w = -G - P; E B = B (H - 2G); E x = 2 b + w (hF - x^2 - b^2 t^2);
  E S_j = S_{j+1} + (j+1) H S_j;  E Y_j = Y_{j+1} - (P - j H) Y_j.
Y_2 from C3, S_3 from the trace (after Y_3 = E Y_2 + (P - 2H) Y_2). Truncation at weight WMAX.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import eng
from flint import fmpq, fmpq_mpoly_ctx

WMAX = 6
rows = eng.rows()
EG = eng.G

# ---------- s,y jet ring ----------
SN = ["t", "x", "b"] + eng.PROF + [f"s{k}" for k in range(eng.JM)] + [f"y{k}" for k in range(eng.JM)]
SR = fmpq_mpoly_ctx.get(tuple(SN))
SG = dict(zip(SN, SR.gens()))
img = []
for n in eng.NAMES:
    if n[0] in "cd" and n[1:].isdigit():
        k = n[1:]
        img.append((SG["s" + k] + SG["y" + k]) * fmpq(1, 2) if n[0] == "c" else (SG["s" + k] - SG["y" + k]) * fmpq(1, 2))
    else:
        img.append(SG[n])


def to_sy(p):
    return p.compose(*img)


SY = {k: to_sy(v[0]) for k, v in rows.items()}
SY["trace"] = SY["W11"] + 4 * SG["t"] * SG["y0"] * SY["C3"]
IS = {n: i for i, n in enumerate(SN)}


def layers(p):
    out = {}
    for e, c in p.terms():
        m = [e[IS[f"s{j}"]] for j in range(eng.JM)]
        n = [e[IS[f"y{j}"]] for j in range(eng.JM)]
        I = e[0] - sum(n)
        K = -sum((j + 1) * (m[j] + n[j]) for j in range(eng.JM))
        out.setdefault((I, K), []).append((e, c))
    return out


# ---------- chart ring ----------
CN = ["t", "x", "b"] + eng.PROF + ["a", "P", "U", "V", "B", "Y2s", "S3s"]
CR = fmpq_mpoly_ctx.get(tuple(CN))
CG = dict(zip(CN, CR.gens()))
IC = {n: i for i, n in enumerate(CN)}
WT = {"a": 1, "P": 1, "U": 2, "V": 3, "B": 4}
ct, cx, cb, ca, cP, cU, cV, cB = (CG[k] for k in ("t", "x", "b", "a", "P", "U", "V", "B"))
ZERO, ONE = CR.constant(0), CR.constant(1)


def weight(e):
    return sum(w * e[IC[k]] for k, w in WT.items())


def trunc(f, wmax=WMAX):
    return CR.from_dict({e: c for e, c in f.terms() if weight(e) <= wmax})


def lowest(f):
    ws = [weight(e) for e, c in f.terms()]
    if not ws:
        return None, ZERO
    m = min(ws)
    return m, CR.from_dict({e: c for e, c in f.terms() if weight(e) == m})


w = cB * ct**2
Gf = 2 * (ca - w * cx)
Hf = -Gf - cP


class Field:
    def __init__(self, Y2, S3):
        self.Y2, self.S3 = Y2, S3
        self.f = {"t": ct * Gf, "x": 2 * cb + w * (CG["hF"] - cx**2 - cb**2 * ct**2),
                  "B": cB * (Hf - 2 * Gf), "a": cU + ca * Hf, "U": cV + 2 * Hf * cU,
                  "P": Y2 + Hf * cP - cP**2, "V": S3 + 3 * Hf * cV}

    def E(self, g):
        out = ZERO
        for k, v in self.f.items():
            d = g.derivative(IC[k])
            if d != 0:
                out += d * v
        for k in ("Y2s", "S3s"):
            assert g.derivative(IC[k]) == 0
        return trunc(out)


def jets(field, nmax):
    S = {0: ca, 1: cU, 2: cV}
    Y = {0: ONE, 1: cP}
    if field.Y2 is not None:
        Y[2] = field.Y2
    if field.S3 is not None:
        S[3] = field.S3
    for j in range(3, nmax):
        if j in S and j + 1 not in S:
            S[j + 1] = trunc(field.E(S[j]) - (j + 1) * Hf * S[j])
    for j in range(2, nmax):
        if j in Y and j + 1 not in Y:
            Y[j + 1] = trunc(field.E(Y[j]) + (cP - j * Hf) * Y[j])
    return S, Y


def scaled(key, S, Y, norm):
    """normalized row in the chart: divide by t^I0 w^K0 (norm), w = B t^2"""
    I0, K0 = norm
    out = ZERO
    for e, c in SY[key].terms():
        m = [e[IS[f"s{j}"]] for j in range(eng.JM)]
        n = [e[IS[f"y{j}"]] for j in range(eng.JM)]
        I = e[0] - sum(n)
        K = -sum((j + 1) * (m[j] + n[j]) for j in range(eng.JM))
        dk, di = K - K0, I - I0 + 2 * (K - K0)
        assert dk >= 0 and di >= 0, (key, I, K)
        mon = CR.constant(c) * ct**di * cB**dk * cx**e[1] * cb**e[2]
        for k, p in enumerate(eng.PROF):
            mon *= CG[p]**e[3 + k]
        for j in range(eng.JM):
            if m[j]:
                mon = trunc(mon * S[j]**m[j])
            if n[j]:
                mon = trunc(mon * Y[j]**n[j])
        out += mon
    return trunc(out)


def main():
    print("Part 1: layers (I,K)")
    norms = {}
    for key in ("C3", "H30", "W30", "H40", "W31", "H41", "trace"):
        L = layers(SY[key])
        Imin = min(i for i, k in L); Kmin = min(k for i, k in L)
        print(key, "joint min", (Imin, Kmin), "in support:", (Imin, Kmin) in L)
        if key == "trace":
            hull = sorted(L)
            print("  trace layers with i+2k<=-9:", sorted(p for p in L if p[0] + 2 * p[1] <= -9),
                  " min i", Imin, "min k", Kmin, " all i+2k>=-9:", all(p[0] + 2 * p[1] >= -9 for p in L))
            lo = CR.constant(0)
            print("  (-1,-4) layer terms:", L.get((-1, -4)))
            norms[key] = (1, -5)
        else:
            norms[key] = (Imin, Kmin)
    # residue forms at the joint minimum, Y2 kept symbolic
    sym = Field(CG["Y2s"], CG["S3s"])
    S = {0: ca, 1: cU, 2: cV, 3: CG["S3s"]}
    Y = {0: ONE, 1: cP, 2: CG["Y2s"]}
    C3 = scaled("C3", S, Y, norms["C3"])
    m, low = lowest(C3)
    print("C3 lowest weight", m)
    # residue = setting t = 0, B = 0 (layer (I0,K0) only)
    def residue(f):
        return CR.from_dict({e: c for e, c in f.terms() if e[IC["t"]] == 0 and e[IC["B"]] == 0})
    print("C3 residue:", residue(C3))
    dY2 = C3.derivative(IC["Y2s"])
    print("coefficient of Y2 in normalized C3:", dY2)
    assert dY2.is_constant()
    kY = fmpq(dY2.leading_coefficient())
    Y2 = trunc((C3 - dY2 * CG["Y2s"]) * (-1 / kY))
    assert Y2.derivative(IC["S3s"]) == 0 and Y2.derivative(IC["Y2s"]) == 0
    print("Y2 lowest weight", lowest(Y2)[0], " weight<=2 part:", CR.from_dict({e: c for e, c in Y2.terms() if weight(e) <= 2}))
    f1 = Field(Y2, CG["S3s"])
    Y3 = trunc(f1.E(Y2) + (cP - 2 * Hf) * Y2)
    S1 = {0: ca, 1: cU, 2: cV, 3: CG["S3s"]}
    Y1 = {0: ONE, 1: cP, 2: Y2, 3: Y3}
    tr = scaled("trace", S1, Y1, (1, -5))
    cS3 = tr.derivative(IC["S3s"])
    assert cS3.derivative(IC["S3s"]) == 0
    print("coefficient of S3 in trace:", cS3)
    rest = trunc(tr - cS3 * CG["S3s"])
    # invert cS3 = c0 (1 - q), q of positive weight
    const = CR.from_dict({e: c for e, c in cS3.terms() if weight(e) == 0})
    assert const.is_constant(), const
    k0 = fmpq(const.leading_coefficient())
    q = trunc(1 - cS3 * (1 / k0))
    inv = ONE; pw = ONE
    for _ in range(WMAX):
        pw = trunc(pw * q)
        inv += pw
    S3 = trunc(-rest * inv * (1 / k0))
    print("S3 lowest weight", lowest(S3)[0])
    F = Field(Y2, S3)
    S, Y = jets(F, eng.JM)
    # consistency: C3 and trace vanish in the computed field
    for key, nm in (("C3", norms["C3"]), ("trace", (1, -5))):
        print(key, "in computed field (should be 0 to weight", WMAX, "):", scaled(key, S, Y, nm) == 0)
    rowsC = {}
    for key in ("H30", "W30", "H40"):
        rowsC[key] = scaled(key, S, Y, norms[key])
        m, low = lowest(rowsC[key])
        print(key, "lowest weight", m, ":", low)
    m, low = lowest(rowsC["W30"] + 3 * rowsC["H30"])
    print("W30+3H30 lowest", m, low)
    sub0 = {"a": 0, "P": 0, "U": 0}
    def at(f, d):
        gens = list(CR.gens())
        for k, v in d.items():
            gens[IC[k]] = CR.constant(v)
        return f.compose(*gens)
    E1 = F.E(rowsC["H30"]); E2 = F.E(E1)
    m1, l1 = lowest(E1); m2, l2 = lowest(E2)
    print("E H30 lowest weight", m1, "; its form at a=P=U=0:", at(l1, sub0))
    print("E^2 H30 lowest weight", m2, "; its form at a=P=U=V=0:", at(l2, {**sub0, "V": 0}))
    # also the weight-3 form of E H30 at a=P=U=0 must be read from the full weight-3 layer
    l13 = CR.from_dict({e: c for e, c in E1.terms() if weight(e) == 3})
    l24 = CR.from_dict({e: c for e, c in E2.terms() if weight(e) == 4})
    print("weight-3 layer of E H30 at a=P=U=0:", at(l13, sub0))
    print("weight-4 layer of E^2 H30 at a=P=U=V=0:", at(l24, {**sub0, "V": 0}))
    print("filtration: E raises no weight below: Y2 wt", lowest(Y2)[0], "S3 wt", lowest(S3)[0])
    print("complete")


if __name__ == "__main__":
    main()
