"""
Level-2 and level-3 near-axis quasisymmetry equations in the reduced differential ring.

Generators: K0 (=K), g0 (=g := K' + 2 Kb Q), their formal conjugates Kb0, gb0, multipoles Q_j, C_j (and conj),
constants hF, hFF, hFG, hGG.  Level-2 equations are used as the derivation rule:
     K' = g - 2 Kb Q,      g' = hF K - 2 gb Q          (and conjugates).
Level 3:  E2 := H_2 - ( hF F_2 + hFF/2 F_1^2 + hFG F_1 G_1 + hGG/2 G_1^2 ) = 0   (degree-2 part of H - h(F,G)).

Run: python3 level3.py
"""
import dalg, nearaxis
from dalg import P, S, I
from nearaxis import build, conj, conjS, split

hF, hFF, hFG, hGG = (P.var(n) for n in ('hF', 'hFF', 'hFG', 'hGG'))
K, Kb, g, gb = (P.var(n) for n in ('K0', 'Kb0', 'g0', 'gb0'))
Q, Qb = P.var('Q0'), P.var('Qb0')


def rule(v):
    if v == 'K0':
        return g - 2 * Kb * Q
    if v == 'Kb0':
        return gb - 2 * K * Qb
    if v == 'g0':
        return hF * K - 2 * gb * Q
    if v == 'gb0':
        return hF * Kb - 2 * g * Qb
    base, j = split(v)
    if base in ('Q', 'Qb', 'C', 'Cb', 'O', 'Ob'):
        return P.var(f'{base}{j + 1}')
    return P()


CM = {'K0': 'Kb0', 'Kb0': 'K0', 'g0': 'gb0', 'gb0': 'g0'}


class CMap(dict):
    def get(self, v, default=None):
        if v in CM:
            return CM[v]
        return nearaxis.conj_var(v)


cmap = CMap()


def cj(p):
    return p.conj(cmap)


def level3():
    dalg.set_derivation(rule)
    r = build(2)
    F, G, H = r['F'], r['G'], r['H']
    F1, G1 = F.part(1), G.part(1)
    E1 = H.part(1) - hF * F1
    assert not E1.c, "level-2 equation not identically satisfied"
    dalg.set_order(2)
    half = P.const(dalg.Fraction(1, 2))
    E2 = H.part(2) - (hF * F.part(2) + (hFF * half) * (F1 * F1) + hFG * (F1 * G1) + (hGG * half) * (G1 * G1))
    return r, E2


if __name__ == '__main__':
    r, E2 = level3()
    print("G1 coefficient of zb:", r['G'].get(0, 1))
    e11, e02, e20 = E2.get(1, 1), E2.get(0, 2), E2.get(2, 0)
    assert (e11 - cj(e11)).is_zero() and (e20 - cj(e02)).is_zero()
    print("\nE2 coefficient of z zb  (real; %d terms):\n" % e11.nterms(), e11)
    print("\nE2 coefficient of zb^2 (complex; %d terms):\n" % e02.nterms(), e02)
    print("\nvariables in e11:", sorted(e11.vars()))
    print("variables in e02:", sorted(e02.vars()))
