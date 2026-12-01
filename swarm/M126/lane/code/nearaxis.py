"""
Near-axis expansion of a vacuum potential in Bishop (parallel-frame) coordinates.

Setting (see result.md, section "Near-axis hierarchy").  Gamma: curve with arclength s, unit tangent T,
parallel normal frame e1, e2 (e_j' = -kappa_j T), complex Bishop curvature K = kappa_1 + i kappa_2.
Point of the tube: x = gamma(s) + y1 e1 + y2 e2, z = y1 + i y2, zb = conj(z).
Euclidean metric: h^2 ds^2 + |dz|^2, h = 1 - rho, rho = (Kb z + K zb)/2.

Potential (normalised to |B| = 1 on the axis, axis a field line):
    chi = s + chi_2 + chi_3 + ... ,   chi_n homogeneous of degree n in (z, zb),
    harmonic part of chi_n:  (c_n zb^n + conj(c_n) z^n)/2,  c_2 = Q, c_3 = C, c_4 = O (octupole), ...
Laplace:  4 h chi_{z zb} - K chi_z - Kb chi_zb + d_s(chi_s / h) = 0.
Then  F = |grad chi|^2 = chi_s^2/h^2 + 4 chi_z chi_zb,
      B(f) = chi_s f_s / h^2 + 2 (chi_z f_zb + chi_zb f_z),   G = B(F),  H = B(G).

Generators of the differential ring:  K_j, Kb_j, Q_j, Qb_j, C_j, Cb_j, O_j, Ob_j  (j = order of d/ds),
all formally independent ("b" = formal conjugate).  Constants: anything else.
"""
import dalg
from dalg import P, S, I

JETS = ('K', 'Kb', 'Q', 'Qb', 'C', 'Cb', 'O', 'Ob')
CONJ_BASE = {'K': 'Kb', 'Kb': 'K', 'Q': 'Qb', 'Qb': 'Q', 'C': 'Cb', 'Cb': 'C', 'O': 'Ob', 'Ob': 'O'}


def split(v):
    """'Kb3' -> ('Kb', 3); constants -> (None, None)"""
    k = len(v)
    while k > 0 and v[k - 1].isdigit():
        k -= 1
    base, num = v[:k], v[k:]
    if base in JETS and num != '':
        return base, int(num)
    return None, None


def jet(base, j=0):
    return P.var(f'{base}{j}')


def raw_rule(v):
    base, j = split(v)
    if base is None:
        return P()
    return P.var(f'{base}{j + 1}')


def conj_var(v):
    base, j = split(v)
    if base is None:
        return v
    return f'{CONJ_BASE[base]}{j}'


class ConjMap(dict):
    def get(self, v, default=None):
        return conj_var(v)


CMAP = ConjMap()


def conj(p):
    return p.conj(CMAP)


def conjS(s):
    return S({(j, i): conj(v) for (i, j), v in s.c.items()})


def build(N, harmonic_names=('Q', 'C', 'O')):
    """Return chi-tilde (chi - s) to degree N+1 and F, G, H to degree N.  Uses the current derivation."""
    dalg.set_order(N + 1)
    K, Kb = jet('K'), jet('Kb')
    z, zb = S.mono(1, 0), S.mono(0, 1)
    rho = (Kb * z + K * zb) * P.const(dalg.Fraction(1, 2))
    # 1/h and 1/h^2 as truncated series
    one = S.mono(0, 0)
    hinv = one
    t = one
    for _ in range(N + 1):
        t = t * rho
        hinv = hinv + t
    hinv2 = hinv * hinv
    h = one - rho

    def lap(chit):
        chis = one + chit.ds()
        return 4 * (h * chit.dz().dzb()) - K * chit.dz() - Kb * chit.dzb() + (chis * hinv).ds()

    chit = S()
    for n in range(2, N + 2):
        R = lap(chit).part(n - 2)
        add = S()
        for (i, j), v in R.c.items():
            add = add + S.mono(i + 1, j + 1, v / (-4 * (i + 1) * (j + 1)))
        name = harmonic_names[n - 2]
        c, cb = jet(name), jet(name + 'b')
        add = add + S.mono(0, n, c / 2) + S.mono(n, 0, cb / 2)
        chit = chit + add
    res = lap(chit).upto(N - 1)
    assert not res.c, "Laplace residual not zero"

    dalg.set_order(N)
    chis = one + chit.ds()
    chiz, chizb = chit.dz(), chit.dzb()
    hinv2 = hinv2.upto(N)

    def Bop(f):
        return (chis * hinv2 * f.ds()).upto(N) + 2 * (chiz * f.dzb() + chizb * f.dz())

    F = (chis * chis * hinv2).upto(N) + 4 * (chiz * chizb)
    F = F.upto(N)
    G = Bop(F).upto(N)
    H = Bop(G).upto(N)
    return dict(chit=chit, F=F, G=G, H=H, Bop=Bop)


if __name__ == '__main__':
    dalg.set_derivation(raw_rule)
    r = build(2)
    F, G, H = r['F'], r['G'], r['H']
    print('F1:', F.part(1).c)
    print('G1:', G.part(1).c)
    print('F2:', F.part(2).c)
    print('#terms G2:', {k: v.nterms() for k, v in G.part(2).c.items()})
    print('#terms H2:', {k: v.nterms() for k, v in H.part(2).c.items()})
    # reality check: F, G, H are formally real
    for name, X in (('F', F), ('G', G), ('H', H)):
        d = X - conjS(X)
        assert not d.c, name
    print('formal reality of F, G, H: OK')


def Wseries(res, N):
    """W = det(grad F, grad G, grad chi) to degree N-1, from the output of build(N).
    W = (1/h) * d(F,G,chi)/d(y1,y2,s);  {A,B} := A_1 B_2 - A_2 B_1 = 2i (A_zb B_z - A_z B_zb)."""
    dalg.set_order(N)
    K, Kb = jet('K'), jet('Kb')
    one = S.mono(0, 0)
    rho = (Kb * S.mono(1, 0) + K * S.mono(0, 1)) * P.const(dalg.Fraction(1, 2))
    hinv = one
    t = one
    for _ in range(N):
        t = t * rho
        hinv = hinv + t
    F, G, chit = res['F'], res['G'], res['chit'].upto(N + 1)

    def br(A, B):
        return (2 * I) * (A.dzb() * B.dz() - A.dz() * B.dzb())

    # chi = s + chit: chi_s = 1 + chit_s ; {., chi} = {., chit}
    dalg.set_order(N + 1)
    brGchi = br(G, chit)
    brFchi = br(F, chit)
    dalg.set_order(N)
    W = hinv * (F.ds() * brGchi.upto(N) - G.ds() * brFchi.upto(N) + (one + chit.ds()) * br(F, G))
    return W.upto(N - 1)
