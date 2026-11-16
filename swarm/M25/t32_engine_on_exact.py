"""End-to-end check of the pointwise engine on an exact solution (all arithmetic mod p, power series in x - X0).
Exact stellarator-symmetric axisymmetric vacuum field with Killing witness (as in t24_exact_check.py):
    chi = d atan2(y,x) + c1 z + c2 (z^3 - 3/2 R^2 z) + c3 (z^5 - 5 R^2 z^3 + 15/8 R^4 z),   R^2 = x^2 + y^2.
On l:  c_1(x) = d/x - i (c1 - 3/2 c2 x^2 + 15/8 c3 x^4),   c_3(x) = (1/24)(-2d/x^3 + i (15 c2 - 105/2 c3 x^2)).
From these the jets of k, h, g, a at X0 (Lemma 3), normalised to k0 = 1.
 (A) all jets of (k, h, a, g) numeric: the engine may only solve for gamma_5, gamma_7, ...; every other equation of every
     nominal stage <= L must vanish identically (tests T and D through normal level L - 4 on an exact solution).
 (B) zero-strain mode with the jets of k, h, g of stage >= 3 symbolic: all conditions vanish at the solution's jets."""
import sys
from math import factorial
from pjet import *
from slice import dedupe
L = int(sys.argv[1]) if len(sys.argv) > 1 else 11
p = 65521
I = sqrtm1(p)
inv = lambda v: pow(v % p, -1, p)
d_, c1_, c2_, c3_ = 2, inv(3), (-2 * inv(5)) % p, inv(7)
X0 = 3 * inv(2) % p
n = L + 2
def mul(a, b): 
    out = [0] * n
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if i + j < n: out[i + j] = (out[i + j] + x * y) % p
    return out
def sinv(a):
    b = [inv(a[0])] + [0] * (n - 1)
    for m in range(1, n):
        s = sum(a[j] * b[m - j] for j in range(1, m + 1)) % p
        b[m] = (-s * b[0]) % p
    return b
def add(a, b, s=1): return [(x + s * y) % p for x, y in zip(a, b)]
def sc(a, s): return [(x * s) % p for x in a]
def der(a): return [(a[i] * i) % p for i in range(1, n)] + [0]
xs = [X0, 1] + [0] * (n - 2)                 # x = X0 + t
xi = sinv(xs)
x2 = mul(xs, xs); x4 = mul(x2, x2); xi3 = mul(mul(xi, xi), xi)
fz = add(add([c1_] + [0] * (n - 1), sc(x2, -3 * inv(2) * c2_)), sc(x4, 15 * inv(8) * c3_))
C1 = add(sc(xi, d_), sc(fz, -I)); C1b = add(sc(xi, d_), sc(fz, I))
im3 = add([15 * c2_ % p] + [0] * (n - 1), sc(x2, -105 * inv(2) * c3_))
C3 = sc(add(sc(xi3, -2 * d_), sc(im3, I)), inv(24)); C3b = sc(add(sc(xi3, -2 * d_), sc(im3, -I)), inv(24))
lam = mul(der(C1), sinv(C1)); lamb = mul(der(C1b), sinv(C1b))
k = sc(add(lam, lamb), inv(2)); h = sc(add(lam, lamb, -1), inv(2 * I))
C1i = sinv(C1); C1bi = sinv(C1b)
gam = mul(mul(C3, C1b), mul(C1i, C1i)); gamb = mul(mul(C3b, C1), mul(C1bi, C1bi))
re = sc(add(gam, gamb), inv(2)); im = sc(add(gam, gamb, -1), inv(2 * I))
g = sc(add(add(sc(im, 24), sc(mul(k, h), 6)), der(h), -1), inv(2))
a = mul(add(add(add(sc(mul(k, k), -5), sc(mul(h, h), -3)), sc(der(k), 3)), sc(re, -24)), sinv(sc(g, 2)))
# strain check: 4ks = 2(ka)' + 4kh - 4(k^2+h^2)a - (1+a^2)g
s4k = add(add(add(sc(der(mul(k, a)), 2), sc(mul(k, h), 4)), sc(mul(add(mul(k, k), mul(h, h)), a), -4)), mul(add([1] + [0] * (n - 1), mul(a, a)), g), -1)
print('strain series 4ks (first %d coefficients, must vanish):' % (n - 3), s4k[:n - 3])
k0 = k[0]
jets = {}
for j in range(L):
    jets['k%d' % j] = k[j] * factorial(j) * inv(pow(k0, j + 1, p)) % p
    jets['h%d' % j] = h[j] * factorial(j) * inv(pow(k0, j + 1, p)) % p
    jets['g%d' % j] = g[j] * factorial(j) * inv(pow(k0, j + 2, p)) % p
    jets['a%d' % j] = a[j] * factorial(j) * inv(pow(k0, j, p)) % p
assert jets['k0'] == 1
print('normalised jets: h0 = %d, a0 = %d, g0 = %d' % (jets['h0'], jets['a0'], jets['g0']))
ok = True
# (A) everything numeric
E = Eng(p, L, {nm: v for nm, v in jets.items() if jet_stage(nm) <= L}, [], verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
    bad = [f for st, f in E.conditions if not f.is_zero()]
    print('(A) nominal stage %2d: solved so far %d gamma jets; non-zero leftover equations: %d; pending: %s' % (w, sum(1 for q in E.val if q[0] in 'GK'), len(bad), E.pending))
    ok = ok and not bad and not E.pending
# (B) zero-strain mode, symbolic core
L2 = min(L, 9)
core = ['k1', 'h1', 'g1', 'k2', 'h2', 'g2', 'k3', 'h3']
E = Eng(p, L2, {'k0': 1, 'h0': jets['h0'], 'a0': jets['a0'], 'g0': jets['g0']}, core, verbose=False)
E.strain_zero = True
for w in range(5, L2 + 1):
    E.solve_stage(w)
    E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
    vals = [jets.get(nm, 0) for nm in E.names]
    bad = sum(1 for st, f in E.conditions if int(f(*vals)) % p != 0)
    solved_ok = all(int(E.val[nm](*vals)) % p == jets[nm] for nm in jets if nm in E.val and nm != 'k0' and jet_stage(nm) <= w)
    print('(B) nominal stage %d: %d conditions, %d violated at the exact solution; solved jets reproduce the solution: %s' % (w, len(E.conditions), bad, solved_ok))
    ok = ok and bad == 0 and solved_ok
print('ALL OK' if ok else 'FAILED')
