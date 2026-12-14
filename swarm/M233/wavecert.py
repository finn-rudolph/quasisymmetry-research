"""M233: linear_combination certificates closing RankSlice.row_identities from RankSlice.row_jets.

Atoms (values at the point): kk = k, gg = 1/k, xx = L0, yy = y, ss = s, ff = f 2, V0..V3 (jets of
V = 2y - ((x' + K/4) y - y' x)/r) and E. Derivation rules, exactly those proved in Lean on {r > 0}:
    Dk = k x,  Dg = -g x,  Dx = (2y - V) y - k^2/4,  Dy = (V - 2y) x,  Ds = -1 - 2 y g^2,
    Df = -(1/2) g^4 n20(f1 = 0),  DV_i = V_{i+1}.
Goals (G = lhs - rhs) with K = k^2, m = -s, (K^-1)^2 = g^4:
    G1 = 6 K (4 (Phi - S''))                           - n32,
    G2 = 3 K (8 (Psi - S' - T') + 2 m (4 (Phi - S''))) - n31.
Each G = e (kk gg - 1) + q (E - (xx^2 + yy^2 + kk^2/4)); prints e, q in Lean syntax to wavecert.txt.
Run from the repository root:  swarm/sw run M233 swarm/M233/wavecert.py
"""
import sys
sys.path.insert(0, 'swarm/M233')
import sympy as sp
import rowcheck as rc

M = rc.Model('size')
R = M.run()
sub0 = {rc.d3s: 0, rc.es: 0, rc.js: 0}
kk, gg, xx, yy, ss, ff, E = sp.symbols('kk gg xx yy ss ff E')
V = sp.symbols('V0:6')
I, P, a3 = rc.I, rc.P, rc.a3
H = {key: rc.HH[key] for key in rc.HH}
H04, H13, H22, H31 = H[(0, 4)], H[(1, 3)], H[(2, 2)], H[(3, 1)]
k0 = M.k
X = [sp.Symbol(f'x{i}') for i in range(5)]
Y = [sp.Symbol(f'y{i}') for i in range(5)]
F = [sp.Symbol(f'fa{i}') for i in range(5)]
s0 = M.s


def poly_of(key, c):
    e = sp.expand(R[key].subs(sub0) * c * k0 ** 2)
    n, d = sp.fraction(sp.together(e))
    assert d == 1
    return sp.expand(n)


n20, n31, n32 = poly_of((2, 0), 1), poly_of((3, 1), 3), poly_of((3, 2), 6)

rules = {}


def Dc(e):
    e = sp.sympify(e)
    out = 0
    for sym in e.free_symbols:
        if sym in rules:
            out += sp.diff(e, sym) * rules[sym]
    return sp.expand(out)


rules[kk] = kk * xx
rules[gg] = -gg * xx
rules[xx] = (2 * yy - V[0]) * yy - kk ** 2 / 4
rules[yy] = (V[0] - 2 * yy) * xx
rules[ss] = -1 - 2 * yy * gg ** 2
for i in range(5):
    rules[V[i]] = V[i + 1]
x1 = Dc(xx)
y1 = Dc(yy)
y2 = Dc(y1)
base = {k0: kk, X[0]: xx, X[1]: x1, Y[0]: yy, Y[1]: y1, Y[2]: y2, F[0]: ff, F[1]: 0}
rules[ff] = sp.expand(-sp.Rational(1, 2) * gg ** 4 * n20.xreplace(base))
xs, ys, fs = [xx], [yy], [ff]
for i in range(4):
    xs.append(Dc(xs[-1]))
    ys.append(Dc(ys[-1]))
    fs.append(Dc(fs[-1]))
jets = {k0: kk, s0: ss}
for i in range(5):
    jets[X[i]] = xs[i]
    jets[Y[i]] = ys[i]
    jets[F[i]] = fs[i]

S = sp.expand(xx * ys[1] - yy * xs[1] + (E + xx ** 2 + yy ** 2) * yy)
S1 = Dc(S)
S2 = Dc(S1)
gc, lam, C = 2 * E ** 2 - 2 * I ** 2 * E, 2 * I, 2 * I - P
Gm = gc + kk ** 4 / 16 - (xs[1] - 2 * yy ** 2) ** 2 - (ys[1] + 2 * xx * yy) ** 2 - lam * S
T = sp.expand(Gm * gg ** 2 - C * yy + ss * S1)
T1 = Dc(T)
m = -ss
K = kk ** 2
Phi = K * (H22 / 2 + 2 * (3 * H13 / 4) * m + 3 * H04 * (m ** 2 + gg ** 4))
Psi = K * (3 * H31 / 4 + 2 * (H22 / 2) * m + 3 * H13 / 4 * (m ** 2 + gg ** 4))
G1 = sp.expand(6 * K * (4 * (Phi - S2)) - n32.xreplace(jets))
G2 = sp.expand(3 * K * (8 * (Psi - S1 - T1) + 2 * m * (4 * (Phi - S2))) - n31.xreplace(jets))

Ener = xx ** 2 + yy ** 2 + kk ** 2 / 4
names = {kk: 'kk', gg: 'gg', xx: 'xx', yy: 'yy', ss: 'ss', ff: 'ff', E: 'E', I: 'd.c.I', P: 'd.c.P',
         a3: 'd.c.a₃', H04: '(d.c.higher 0 4)', H13: '(d.c.higher 1 3)', H22: '(d.c.higher 2 2)',
         H31: '(d.c.higher 3 1)'}
for i in range(6):
    names[V[i]] = f'V{i}'


def lean(e):
    e = sp.expand(e)
    if e == 0:
        return '0'
    gens = sorted(e.free_symbols, key=lambda s: names[s])
    Pl = sp.Poly(e, *gens)
    parts = []
    for mon, c in Pl.terms():
        c = sp.Rational(c)
        fac = [names[g] + (f' ^ {n}' if n > 1 else '') for g, n in zip(gens, mon) if n > 0]
        mag = abs(c)
        cs = '' if mag == 1 and fac else (f'{mag.p}' if mag.q == 1 else f'({mag.p} / {mag.q})')
        body = ' * '.join(([cs] if cs else []) + fac)
        parts.append(('-' if c < 0 else '+', body))
    out = ('-' if parts[0][0] == '-' else '') + parts[0][1]
    for sg, b in parts[1:]:
        out += f' {sg} {b}'
    return out, len(parts)


out = []
for name, G in (('G1', G1), ('G2', G2)):
    G0 = sp.expand(G.subs(E, Ener))
    q, rq = sp.div(sp.expand(G - G0), E - Ener, E)
    assert sp.expand(rq) == 0
    e, re = sp.div(G0, kk * gg - 1, gg, kk)
    assert sp.expand(re) == 0, 'not divisible by kk gg - 1'
    assert sp.expand(G - e * (kk * gg - 1) - q * (E - Ener)) == 0
    el, ne = lean(e) if e != 0 else ('0', 0)
    ql, nq = lean(q) if q != 0 else ('0', 0)
    print(f'{name}: {len(sp.Add.make_args(G))} terms; e {ne} terms, q {nq} terms', flush=True)
    out.append(f'-- {name}\n-- e:\n{el}\n-- q:\n{ql}\n')
open('swarm/M233/wavecert.txt', 'w').write('\n'.join(out))
print('written swarm/M233/wavecert.txt')
