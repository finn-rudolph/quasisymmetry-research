"""
Levels 3 and 4 of the near-axis quasisymmetry hierarchy, in the differential ring localised at K, Kb.

Generators: K0, Kb0, g0, gb0, u0 = 1/K0, ub0 = 1/Kb0, Q_j, Qb_j.
Constants : hF, hFF, omF = d_F log w, omG = d_G log w   (level 3)
            hFFF, lFF, lFG, lGG = second derivatives of log w  (level 4)
Relations used (from d_F(G/w) + d_G(h/w) = 0):  hFG = hF omG, hGG = omF,
            hFFG = hFF omG + 2 hF lFG,  hFGG = lFF + hFG omG + hF lGG,  hGGG = 2 lFG + hGG omG.

level3_data(): c = Kb^2 C (polynomial), the single level-3 constraint C3 (= |K|^2 x (z zb coefficient of E2)).
level4_data(): octupole O, and the level-4 residuals  (W2 z zb), (H3 zb^3), (H3 z zb^2)  with C, O eliminated.

Run: python3 code/level4.py
"""
import dalg, nearaxis
from dalg import P, S, I, Fraction
from nearaxis import build, Wseries, split

names = ('hF', 'hFF', 'omF', 'omG', 'hFFF', 'lFF', 'lFG', 'lGG')
hF, hFF, omF, omG, hFFF, lFF, lFG, lGG = (P.var(n) for n in names)
K, Kb, g, gb, u, ub = (P.var(n) for n in ('K0', 'Kb0', 'g0', 'gb0', 'u0', 'ub0'))
Q, Qb = P.var('Q0'), P.var('Qb0')
dalg.INV_PAIRS = [('K0', 'u0'), ('Kb0', 'ub0')]


def rule(v):
    if v == 'K0':
        return g - 2 * Kb * Q
    if v == 'Kb0':
        return gb - 2 * K * Qb
    if v == 'g0':
        return hF * K - 2 * gb * Q
    if v == 'gb0':
        return hF * Kb - 2 * g * Qb
    if v == 'u0':
        return -(u * u) * (g - 2 * Kb * Q)
    if v == 'ub0':
        return -(ub * ub) * (gb - 2 * K * Qb)
    base, j = split(v)
    if base in ('Q', 'Qb', 'C', 'Cb', 'O', 'Ob'):
        return P.var(f'{base}{j + 1}')
    return P()


CM = {'K0': 'Kb0', 'Kb0': 'K0', 'g0': 'gb0', 'gb0': 'g0', 'u0': 'ub0', 'ub0': 'u0'}


class CMap(dict):
    def get(self, v, default=None):
        if v in CM:
            return CM[v]
        return nearaxis.conj_var(v)


cmap = CMap()


def cj(p):
    return p.conj(cmap)


def subsS(ser, mp):
    return S({k: w for k, w in ((k, v.subs(mp)) for k, v in ser.c.items()) if not w.is_zero()})


def jets_of(expr, base, n):
    """substitution map for base_j, (base b)_j, j = 0..n, where base_0 = expr"""
    mp = {}
    e = expr
    for j in range(n + 1):
        mp[f'{base}{j}'] = e
        mp[f'{base}b{j}'] = cj(e)
        e = e.D()
    return mp


def compute(N=3, verbose=True):
    dalg.set_derivation(rule)
    r = build(N)
    W = Wseries(r, N)
    F, G, H = r['F'], r['G'], r['H']
    w0 = (-2 * I) * (Kb * g - K * gb)
    assert (W.get(0, 0) - w0).is_zero() and w0.D().is_zero()
    F1, G1 = F.part(1), G.part(1)
    half = P.const(Fraction(1, 2))
    hFG, hGG = hF * omG, omF

    # ---------------- level 3
    EW1 = W.part(1) - (w0 * omF) * F1 - (w0 * omG) * G1
    ew01 = EW1.get(0, 1)
    a = ew01.coeff('C0', 1)
    rest = ew01.coeff('C0', 0)
    assert (a + 12 * I * Kb * Kb).is_zero() and (ew01 - a * P.var('C0') - rest).is_zero()
    c = (rest * (-I)) / 12                    # c = Kb^2 C
    Cexpr = c * ub * ub
    Cmap = jets_of(Cexpr, 'C', 3)
    dalg.set_order(2)
    E2 = H.part(2) - (hF * F.part(2) + (hFF * half) * (F1 * F1) + hFG * (F1 * G1) + (hGG * half) * (G1 * G1))
    E2s = subsS(E2, Cmap)
    C3 = (K * Kb) * E2s.get(1, 1)
    assert (C3 - cj(C3)).is_zero()
    assert (Kb * Kb * E2s.get(0, 2) - C3 * half).is_zero(), "zb^2 coefficient is not C3/(2 Kb^2)"
    out = dict(c=c, C3=C3, w0=w0, Cmap=Cmap, res=r, W=W)
    if N < 3:
        return out

    # ---------------- level 4
    dalg.set_order(3)
    Fs, Gs, Hs, Ws = (subsS(X, Cmap) for X in (F, G, H, W))
    F2, G2 = Fs.part(2), Gs.part(2)
    EW2 = Ws.part(2) - w0 * (omF * F2 + omG * G2 + ((lFF + omF * omF) * half) * (F1 * F1)
                             + (lFG + omF * omG) * (F1 * G1) + ((lGG + omG * omG) * half) * (G1 * G1))
    ew02 = EW2.get(0, 2)
    a = ew02.coeff('O0', 1)
    rest = ew02.coeff('O0', 0)
    assert (ew02 - a * P.var('O0') - rest).is_zero() and 'Ob0' not in ew02.vars()
    if verbose:
        print("coefficient of O0 in the zb^2 coefficient of the W-equation:", a)
    # a = const * I * Kb^2 ; solve
    k0 = a.coeff('I', 1).coeff('Kb0', 2)
    assert (a - k0 * I * Kb * Kb).is_zero()
    kc = list(k0.d.values())[0]
    Oexpr = (rest * I) / kc * ub * ub        # O = -rest/(kc i Kb^2) = i rest /(kc Kb^2)
    Omap = jets_of(Oexpr, 'O', 2)
    hFFG = hFF * omG + 2 * hF * lFG
    hFGG = lFF + hFG * omG + hF * lGG
    hGGG = 2 * lFG + hGG * omG
    sixth = P.const(Fraction(1, 6))
    E3 = Hs.part(3) - (hF * Fs.part(3) + hFF * (F1 * F2) + hFG * (F1 * G2 + F2 * G1) + hGG * (G1 * G2)
                       + (hFFF * sixth) * (F1 * F1 * F1) + (hFFG * half) * (F1 * F1 * G1)
                       + (hFGG * half) * (F1 * G1 * G1) + (hGGG * sixth) * (G1 * G1 * G1))
    E3s = subsS(E3, Omap)
    w11 = EW2.get(1, 1)
    assert 'O0' not in w11.vars() and 'Ob0' not in w11.vars()
    out.update(O=Oexpr, w11=w11, e03=E3s.get(0, 3), e12=E3s.get(1, 2), Fs=Fs, Gs=Gs, Hs=Hs)
    return out


if __name__ == '__main__':
    import time
    t0 = time.time()
    d = compute(3)
    print("time %.1fs" % (time.time() - t0))
    print("C3: %d terms" % d['C3'].nterms())
    for nm in ('w11', 'e03', 'e12'):
        print(nm, ': %d terms; vars:' % d[nm].nterms(), sorted(d[nm].vars()))
