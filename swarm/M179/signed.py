"""Signed chart rows from M23's general rows by a differential ring map (independent of X87's derive()).

Signed chart (X87 reduced_faces.py conventions, re-implemented): p = l + x = P/nu, tt = z + 1/k^2 = T/nu,
R = p + Js tt, q = p - Js tt, F = q R = p^2 + tt^2, s = x - Js/k^2, Js^2 = -1.
Coordinates: k, ki = 1/k, s, R_j = D^j R / nu^j, Ri = 1/R, F_j = D^j F / nu^j.  D s from Riccati.

phi: (k0, k1, L, P_j, T_j) -> signed ring, P0 -> nu p, T0 -> nu tt, k1 -> D k, P_{j+1} -> D(phi P_j), ... .
Pass 1 (F-jets free): Q2 = a F2 + rest, a = 4 nu^4/3 expected.  Pass 2: reduced derivation D'' F1 = nu F2sol,
F2sol = -rest/a.  phi'' is a differential ring map, so phi''(row) is the row computed with the reduced derivation.
C32red = phi''(C32); num = R^m C32red with m = max power of Ri.
"""
from flint import fmpq_mpoly_ctx, Ordering, fmpq


def build(E, Q2, C32, jmax=6, fmax=5):
    cn = list(E.cnames)
    Rn = [f"R{j}" for j in range(jmax + 1)]
    Fn = [f"F{j}" for j in range(fmax + 1)]
    names = ["k", "ki", "nu", "ni", "Js", "s", "Ri"] + Rn + Fn + cn
    S = fmpq_mpoly_ctx.get(names, Ordering.lex)
    g = dict(zip(names, S.gens()))
    k, ki, nu, ni, Js, s, Ri = (g[n] for n in ("k", "ki", "nu", "ni", "Js", "s", "Ri"))
    R0, F0 = g["R0"], g["F0"]
    rels = [k * ki - 1, nu * ni - 1, R0 * Ri - 1, Js * Js + 1]

    def red(p):
        while True:
            p0 = p
            for r in rels:
                p = divmod(p, r)[1]
            if p == p0:
                return p

    q = F0 * Ri
    p = red((R0 + q) / 2)
    tt = red(Js * (q - R0) / 2)
    x = red(s + Js * ki * ki)
    z = red(tt - ki * ki)
    ell = red(p - x)
    dtab = {"k": red(nu * k * ell), "ki": red(-nu * ki * ell), "Ri": red(-nu * Ri * Ri * g["R1"]),
            "s": red(nu * (1 + x * x + ki ** 4 + 2 * ki * ki * z) + 2 * nu * Js * ki * ki * ell)}
    for j in range(jmax):
        dtab[f"R{j}"] = nu * g[f"R{j + 1}"]
    for j in range(fmax):
        dtab[f"F{j}"] = nu * g[f"F{j + 1}"]
    idx = {n: i for i, n in enumerate(names)}

    def D(f, tab):
        out = S.constant(0)
        dg = f.degrees()
        for n, dv in tab.items():
            if dg[idx[n]] > 0:
                if n in (f"R{jmax}", f"F{fmax}"):
                    raise RuntimeError("signed jet order exhausted")
                out = out + f.derivative(idx[n]) * dv
        if dg[idx[f"R{jmax}"]] > 0 or dg[idx[f"F{fmax}"]] > 0:
            raise RuntimeError("signed jet order exhausted")
        return red(out)

    # check: D tt from the ring equals the Riccati-consistent derivative of z + ki^2 (identity of the chart)
    def images(tab):
        im = {"k0": k, "L": ki, "nu": nu, "nui": ni, "u": S.constant(0), "v": S.constant(0),
              "k1": tab["k"] * 1}
        im["k1"] = red(nu * k * ell)
        P, T = red(nu * p), red(nu * tt)
        for j in range(E.kmax + 1):
            im[f"P{j}"], im[f"T{j}"] = P, T
            if j < E.kmax:
                try:
                    P, T = D(P, tab), D(T, tab)
                except RuntimeError:
                    P = T = None
                    for jj in range(j + 1, E.kmax + 1):
                        im[f"P{jj}"] = im[f"T{jj}"] = None
                    break
        for c in cn:
            im[c] = g[c]
        return im

    def apply(row, im):
        dg = row.degrees()
        imgs = []
        for n, gen in zip(E.names, E.ctx.gens()):
            v = im[n]
            if v is None:
                assert dg[E.idx[n]] <= 0, ("needs jet", n)
                v = S.constant(0)
            imgs.append(v)
        return red(row.compose(*imgs, ctx=S))

    im1 = images(dtab)
    Q2s = apply(Q2, im1)
    iF2 = idx["F2"]
    dg = Q2s.degrees()
    assert dg[iF2] == 1 and all(dg[idx[f"F{j}"]] <= 0 for j in range(3, fmax + 1)), dg
    a = Q2s.coefficient_of(iF2, 1)
    assert a == red(fmpq(4, 3) * nu ** 4), a
    rest = red(Q2s - a * g["F2"])
    F2sol = red(-fmpq(3, 4) * ni ** 4 * rest)
    tab2 = dict(dtab)
    tab2["F1"] = red(nu * F2sol)
    im2 = images(tab2)
    assert apply(Q2, im2) == 0
    C32s = apply(C32, im2)
    dg = C32s.degrees()
    assert all(dg[idx[f"F{j}"]] <= 0 for j in range(2, fmax + 1))
    m = max(dg[idx["Ri"]], 0)
    num = red(C32s * R0 ** m)
    assert num.degrees()[idx["Ri"]] <= 0
    info = dict(Q2_signed_terms=len(Q2s), rest_terms=len(rest), C32red_terms=len(C32s), Ri_power=m,
                num_terms=len(num), highest_R=max(j for j in range(jmax + 1) if num.degrees()[idx[f"R{j}"]] > 0),
                dC32_dR3=str(red(C32s.derivative(idx["R3"]))) if C32s.degrees()[idx["R3"]] > 0 else "0")
    return S, num, Q2s, info


def jets(ch, st):
    """normalized series of the signed coordinates in the fast chart (weights k 1, ki -1, s 0, R_j j+1, F_j j+2)."""
    Js, nu = ch.g["Js"], st.nu
    x, ell, z = st.x, st.ell, st.z
    out = {"k": (1, ch.S([1])), "ki": (-1, ch.S([1]))}
    out["s"] = (0, ch.add(x, ch.scale(ch.tpow(2), -Js)))
    R = ch.add(ch.add(ell, ch.shift(x, 1)), ch.scale(ch.add(ch.shift(z, 1), ch.tpow(3)), Js))
    for j in range(7):
        out[f"R{j}"] = (j + 1, R)
        R = ch.add(ch.scale(R, j + 1), ch.E(R))
        R = ch.mul(ell, R)
    p = ch.add(ell, ch.shift(x, 1))
    w = ch.shift(ch.add(z, ch.tpow(2)), 1)
    F = ch.add(ch.mul(p, p), ch.mul(w, w))
    out["F0"] = (2, F)
    out["F1"] = (3, ch.mul(ell, ch.add(ch.scale(F, 2), ch.E(F))))
    return out
