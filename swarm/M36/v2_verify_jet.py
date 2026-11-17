"""M36 v2: INDEPENDENT verification of a stored jet (JSON from refine.py) straight from guide Definition 4.1, with
dictionary polynomials in mpmath (no use of jetsys): Delta chi = 0 exactly, [div u]_d = [[u, grad chi]]_d = 0 (d <= L-2),
[u.grad chi - 1]_d = 0 (d <= L-1); then the invariants at the point: B(0), u(0), grad F(0), W(0) = det(grad F, grad G, B),
strain S(0), second jet (P, T, u11, u12, u21) in M32's normal form.
usage: v2_verify_jet.py jet.json"""
import sys, json
import mpmath as mp
d = json.load(open(sys.argv[1]))
L = d['L']; mp.mp.dps = d['dps']
key = lambda s: tuple(int(v) for v in s.split(','))
chi = {key(k): mp.mpf(v) for k, v in d['chi'].items()}
u = [{key(k): mp.mpf(v) for k, v in comp.items()} for comp in d['u']]
assert max(sum(m) for m in chi) <= L and max(sum(m) for c in u for m in c) <= L - 1


def diff(f, i):
    out = {}
    for m, c in f.items():
        if m[i]:
            mm = list(m); mm[i] -= 1
            out[tuple(mm)] = out.get(tuple(mm), 0) + c * m[i]
    return out


def mul(f, g, dmax):
    out = {}
    for m, c in f.items():
        for n, e in g.items():
            if sum(m) + sum(n) <= dmax:
                k = (m[0] + n[0], m[1] + n[1], m[2] + n[2])
                out[k] = out.get(k, 0) + c * e
    return out


def addp(*fs, sign=None):
    out = {}
    for j, f in enumerate(fs):
        s = 1 if sign is None else sign[j]
        for m, c in f.items():
            out[m] = out.get(m, 0) + s * c
    return out


mx = lambda f: max([abs(c) for c in f.values()] + [mp.mpf(0)])
B = [diff(chi, i) for i in range(3)]
lap = addp(*[diff(B[i], i) for i in range(3)])
div = addp(*[diff(u[i], i) for i in range(3)])
br = []
for i in range(3):
    t = {}
    for k in range(3):
        t = addp(t, mul(u[k], diff(B[i], k), L - 2), mul(B[k], diff(u[i], k), L - 2), sign=[1, 1, -1])
    br.append(t)
dot = addp(*[mul(u[i], B[i], L - 1) for i in range(3)])
dot[(0, 0, 0)] = dot.get((0, 0, 0), 0) - 1
print('stage %d jet, %d digits' % (L, mp.mp.dps))
print('max |coeff|:  Laplace chi %s | div u (deg<=%d) %s | bracket (deg<=%d) %s | u.B - 1 (deg<=%d) %s'
      % (mp.nstr(mx(lap), 3), L - 2, mp.nstr(mx(div), 3), L - 2, mp.nstr(max(mx(b) for b in br), 3), L - 1, mp.nstr(mx(dot), 3)))
print('size of the jet: max |chi coeff| %s, max |u coeff| %s' % (mp.nstr(mx(chi), 3), mp.nstr(max(mx(c) for c in u), 3)))
at0 = lambda f: f.get((0, 0, 0), mp.mpf(0))
B0 = [at0(b) for b in B]; u0 = [at0(c) for c in u]
F = addp(*[mul(B[i], B[i], 4) for i in range(3)])
gF = [diff(F, i) for i in range(3)]
G = addp(*[mul(B[i], gF[i], 3) for i in range(3)])
gF0 = [at0(g) for g in gF]; gG0 = [at0(diff(G, i)) for i in range(3)]
W0 = mp.det(mp.matrix([gF0, gG0, B0]))
Du = [[at0(diff(u[i], j)) for j in range(3)] for i in range(3)]
H = [[at0(diff(B[i], j)) for j in range(3)] for i in range(3)]
Sm = [[(Du[i][j] + Du[j][i]) / 2 for j in range(3)] for i in range(3)]
ns = lambda v: mp.nstr(v, 12)
print('B(0) =', [ns(v) for v in B0], ' u(0) =', [ns(v) for v in u0], ' grad F(0) =', [ns(v) for v in gF0])
print('Hess chi(0) =', [[ns(v) for v in row] for row in H])
print('grad u(0)   =', [[ns(v) for v in row] for row in Du])
print('second jet: P = %s, T = %s, u11 = %s, u12 = %s, u21 = %s' % (ns(H[1][1]), ns(-H[0][1]), ns(Du[0][0]), ns(Du[0][1]), ns(Du[1][0])))
print('W(0) = det(grad F, grad G, B) = %s   [-4 (T + u12) = %s]' % (ns(W0), ns(-4 * (-H[0][1] + Du[0][1]))))
print('strain S(0): s1 = S_xx = %s, s2 = S_xy = %s, |S B| = %s' % (ns(Sm[0][0]), ns(Sm[0][1]), mp.nstr(mp.norm(mp.matrix(Sm) * mp.matrix(B0)), 3)))
# Hess_perp psi at the point, from grad psi = B x u (first derivatives of the cross product at 0)
cr = [addp(mul(B[1], u[2], 1), mul(B[2], u[1], 1), sign=[1, -1]), addp(mul(B[2], u[0], 1), mul(B[0], u[2], 1), sign=[1, -1]),
      addp(mul(B[0], u[1], 1), mul(B[1], u[0], 1), sign=[1, -1])]
Hp = [[at0(diff(cr[i], j)) for j in range(2)] for i in range(2)]
detQ = Hp[0][0] * Hp[1][1] - Hp[0][1] * Hp[1][0]
print('Hess_perp psi(0) = %s, det = %s  [-(T+u12)(T+u21) - (P+u11)^2 = %s]: %s type'
      % ([[ns(v) for v in row] for row in Hp], ns(detQ), ns(-(-H[0][1] + Du[0][1]) * (-H[0][1] + Du[1][0]) - (H[1][1] + Du[0][0]) ** 2),
         'ELLIPTIC' if detQ > 0 else 'hyperbolic'))
# sigma-oddness (half-turn about e_x): size of the part that vanishes on invariant jets
odd = max([abs(c) for m, c in chi.items() if (m[1] + m[2]) % 2 == 0] + [abs(c) for m, c in u[0].items() if (m[1] + m[2]) % 2 == 0]
          + [abs(c) for k in (1, 2) for m, c in u[k].items() if (m[1] + m[2]) % 2 == 1])
print('largest coefficient that would vanish on a half-turn-invariant jet: %s' % mp.nstr(odd, 5))
