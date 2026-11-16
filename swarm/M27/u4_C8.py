"""Umbilic line (h = 0 identically) over Q, levels 1 and 3 only.

Level 3 at h = 0: T11_re, T11_im, D11_re, D11_im (M25's exact polynomials, swarm/M25/runs/umbilic_sym.pkl) are linear in
(g3, k3, g2) = (g''', k''', g'').  Three g3-free combinations are linear in (k3, g2) with identically vanishing 3x3
determinant (M25 t35): k3 = Nk/Delta, g2 = Ng/Delta, and g3 = N3/(c3 Delta).  The flow X on (k0,k1,k2,g0,g1,a0,s0) is
    X k0 = k1, X k1 = k2, X k2 = Nk/Delta, X g0 = g1, X g1 = Ng/Delta, X a0 = N1/(2 k0), X s0 = S1/(2 k0^2 g0).
The compatibility  g3 = X(g2)  is a condition C8 on the phase space (it appears at nominal stage 8).
This script computes Delta, Nk, Ng, N3 and C8, with factorisations, and saves them."""
import pickle, time, sys
from flint import fmpq_mpoly_ctx, Ordering
t0 = time.time()
d = pickle.load(open('swarm/M25/runs/umbilic_sym.pkl', 'rb'))
names0 = d['names']
keep = ['k0', 'k1', 'k2', 'k3', 'g0', 'g1', 'g2', 'g3', 'a0', 's0']
ctx = fmpq_mpoly_ctx.get(keep, Ordering.degrevlex)
gens = dict(zip(keep, ctx.gens()))
ix = {n: i for i, n in enumerate(keep)}
sel = [names0.index(n) for n in keep]
def imp(dct):
    out = {}
    for m, c in dct.items():
        assert all(e == 0 for i, e in enumerate(m) if i not in sel)
        out[tuple(m[i] for i in sel)] = c
    return ctx.from_dict(out)
Tre, Tim, Dre, Dim, S1 = [imp(d[n]) for n in ('T11_re', 'T11_im', 'D11_re', 'D11_im', 'S1')]
k0, k1, k2, k3, g0, g1, g2, g3, a0, s0 = [gens[n] for n in keep]
units = [k0, g0, s0, a0, a0**2 + 1]
def strip(f):
    for u in units:
        while not f.is_zero():
            q, r = divmod(f, u)
            if r.is_zero():
                f = q
            else:
                break
    return f
def lin(f, v):
    a = f.derivative(ix[v]); assert a.derivative(ix[v]).is_zero()
    return a, f - a * gens[v]
def desc(f):
    c, fs = f.factor()
    return ' * '.join(('(%s)^%d' % (q, e)) if len(str(q)) < 60 else '[%d terms, deg %d]^%d' % (len(q), q.total_degree(), e) for q, e in fs)
# g3-free combinations
CA = strip(Tre * a0 + Tim)
CB = strip(Tre + Dre)
CC = strip(Dre - Dim * a0)
for nm, C in (('CA', CA), ('CB', CB), ('CC', CC)):
    assert C.derivative(ix['g3']).is_zero()
    print(nm, len(C), 'terms, total degree', C.total_degree(), flush=True)
rows = []
for C in (CA, CB, CC):
    A, r = lin(C, 'k3'); B, r = lin(r, 'g2')
    assert A.derivative(ix['g2']).is_zero() and B.derivative(ix['k3']).is_zero()
    rows.append((A, B, r))
(A1, B1, R1), (A2, B2, R2), (A3, B3, R3) = rows
det = A1 * (B2 * R3 - B3 * R2) - B1 * (A2 * R3 - A3 * R2) + R1 * (A2 * B3 - A3 * B2)
print('3x3 determinant identically zero:', det.is_zero(), flush=True)
best = None
for (i, j) in ((0, 1), (0, 2), (1, 2)):
    (Ai, Bi, Ri), (Aj, Bj, Rj) = rows[i], rows[j]
    m = Ai * Bj - Aj * Bi
    print('minor', i, j, ':', len(m), 'terms;', desc(m), flush=True)
    core = strip(m)
    if best is None or len(core) < best[0]:
        best = (len(core), i, j)
_, i, j = best
(Ai, Bi, Ri), (Aj, Bj, Rj) = rows[i], rows[j]
m = Ai * Bj - Aj * Bi
Nk = -(Ri * Bj - Rj * Bi)        # k3 = Nk/m
Ng = -(Ai * Rj - Aj * Ri)        # g2 = Ng/m
# cancel common content of (m, Nk, Ng)
G = m.gcd(Nk).gcd(Ng)
m, Nk, Ng = [divmod(f, G)[0] for f in (m, Nk, Ng)]
print('common factor removed:', desc(G))
print('Delta:', len(m), 'terms, degree', m.total_degree(), ':', desc(m))
print('Nk:', len(Nk), 'terms, degree', Nk.total_degree(), ' Ng:', len(Ng), 'terms, degree', Ng.total_degree(), '(%.1fs)' % (time.time() - t0), flush=True)
Delta = m
# g3 from T11_re: aT g3 + bT k3 + cT g2 + rT = 0
aT, r = lin(Tre, 'g3'); bT, r = lin(r, 'k3'); cT, rT = lin(r, 'g2')
N3 = -(bT * Nk + cT * Ng + rT * Delta)          # g3 = N3/(aT Delta)
G3 = N3.gcd(aT * Delta)
print('gcd(N3, aT*Delta):', desc(G3))
N3r, den3 = divmod(N3, G3)[0], divmod(aT * Delta, G3)[0]
print('g3 = N3r/den3: N3r', len(N3r), 'terms; den3 =', desc(den3), '(%.1fs)' % (time.time() - t0), flush=True)
# flow
N1 = 4 * k0 * s0 - 2 * k1 * a0 + 4 * k0**2 * a0 + (1 + a0**2) * g0
def Xdot(f):
    """numerator of X(f) over the denominator 2 k0^2 g0 Delta, f a polynomial on the phase space"""
    D = lambda v: f.derivative(ix[v])
    return (2 * k0**2 * g0 * Delta * (D('k0') * k1 + D('k1') * k2 + D('g0') * g1)
            + 2 * k0**2 * g0 * (D('k2') * Nk + D('g1') * Ng) + k0 * g0 * Delta * D('a0') * N1 + Delta * D('s0') * S1)
XNg = Xdot(Ng); XDl = Xdot(Delta)
print('Xdot(Ng)', len(XNg), 'Xdot(Delta)', len(XDl), '(%.1fs)' % (time.time() - t0), flush=True)
# X(g2) = (XNg*Delta - Ng*XDl)/(2 k0^2 g0 Delta^3);   g3 = N3r/den3
num = XNg * Delta - Ng * XDl
print('numerator of X(g2):', len(num), 'terms (%.1fs)' % (time.time() - t0), flush=True)
C8 = N3r * (2 * k0**2 * g0 * Delta**3) - num * den3
print('C8 raw:', len(C8), 'terms, degree', C8.total_degree(), '(%.1fs)' % (time.time() - t0), flush=True)
# remove powers of Delta and units
C8s = strip(C8)
while True:
    q, r = divmod(C8s, Delta)
    if r.is_zero():
        C8s = q
    else:
        break
print('C8 stripped:', len(C8s), 'terms, degree', C8s.total_degree(), 'degrees', dict(zip(keep, C8s.degrees())), '(%.1fs)' % (time.time() - t0), flush=True)
pickle.dump({'names': keep, 'Delta': Delta.to_dict(), 'Nk': Nk.to_dict(), 'Ng': Ng.to_dict(), 'N3r': N3r.to_dict(), 'den3': den3.to_dict(),
             'S1': S1.to_dict(), 'C8': C8s.to_dict()}, open('swarm/M27/runs/umb_C8.pkl', 'wb'))
t1 = time.time()
c, fs = C8s.factor()
print('C8 factorisation (%.1fs): const %s' % (time.time() - t1, c))
for q, e in fs:
    dg = dict(zip(keep, q.degrees()))
    print('   factor^%d: %s' % (e, str(q) if len(str(q)) < 400 else '%d terms, total degree %d, degrees %s' % (len(q), q.total_degree(), {n: dg[n] for n in keep if dg[n]})))
