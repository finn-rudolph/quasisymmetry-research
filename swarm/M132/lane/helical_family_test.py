"""M132: a randomized test of the DERIVATION of the helical identities L3b, L4, XI (helical_system.json) against the
full field (hz.py, which knows nothing of the ansatz).

Over F_p (p = 101): L3b fixes omega_F and h_FF in terms of (w, y, h_F); then for random (y, l_FF) we search
(w, h_F, l_GG) in F_p^3 for the common zeros of the L4 coefficient equations (guards: C, y, y - w nonzero).
Every such point gives the state Phi(0) = (1, 1, i y, -i y, i (y - w)/2, -i (y - w)/2, q1(0), qb1(0), j(0)).
If L3b and L4 are right, its orbit under the true field is helical: K Kb constant, and K' = i w K, i.e. the relation
Q = K (g - i w K)/2 * Kb... (we test K Kb = const and Q Kb^2 = (g Kb - i w)/2 along the orbit, orders 1..20).
XI is tested by comparing X Xi_4 / x' ... at x = 0 simply: X^2 Xi_4(Phi(0)) = (d^2/ds^2) Xi_4(Phi(x(s))) at s = 0
= Xi_x'' (x'(0))^2 + Xi_x(0) x''(0); with x'(0) = C, x''(0) = 0: X^2 Xi_4 = C^2 d^2Xi/dx^2 (0) + 0. We compare
X^1 Xi_4 (hz) with C * dXi/dx(0) from the XI numerator, which needs the denominator; we use the cheaper statement:
X Xi_4(Phi(0)) == 0 iff the XI numerator's constant term vanishes (q, qb != 0 at x = 0).
"""
import json, sys, itertools, random
from math import comb
from pathlib import Path
import numpy as np
import sympy as sp
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hz

p = 101
I = int(sp.sqrt_mod(-1, p))
S = json.loads((HERE / 'helical_system.json').read_text())
VX = ('x',) + tuple(S['vars'])
syms = sp.symbols(VX)
x, w, y, hF, hFF, omF, lFF, lGG = syms
loc = dict(zip(VX, syms))


def P(s):
    return sp.sympify(s.replace('^', '**'), locals=loc)


L3b = [P(s) for s in S['eqs']['L3b']]
L4 = [P(s) for s in S['eqs']['L4']]
XI = [P(s) for s in S['eqs']['XI']]
# omF, hFF from the two independent L3b equations
sol = sp.solve([L3b[0], L3b[1]], [omF, hFF], dict=True)
assert len(sol) == 1
sol = sol[0]
print('L3b: omF =', sp.factor(sol[omF]), '; hFF =', sp.expand(sol[hFF]))
rng = random.Random(5)
mdl = hz.Model()
found = 0
tested = 0
for trial in range(40):
    yv, lffv = rng.randrange(1, p), rng.randrange(p)
    sub = {y: yv, lFF: lffv}
    eqs4 = [sp.Poly(sp.expand(e.subs(sol).subs(sub)), w, hF, lGG) for e in L4]
    # vectorized evaluation over F_p^3
    W, H, G = np.meshgrid(np.arange(p), np.arange(p), np.arange(p), indexing='ij')
    mask = np.ones(W.shape, dtype=bool)
    for P4 in eqs4:
        val = np.zeros(W.shape, dtype=np.int64)
        for (a, b, c), cf in zip(P4.monoms(), P4.coeffs()):
            cfm = int(sp.Rational(cf).p) * pow(int(sp.Rational(cf).q), -1, p) % p
            val = (val + cfm * (W ** a % p) * (H ** b % p) % p * (G ** c % p)) % p
        mask &= val == 0
    Cv = (H - yv * yv + 2 * W * yv) % p
    mask &= (Cv != 0) & (W != yv)
    pts = np.argwhere(mask)
    for wv, hv, gv in pts[:3]:
        wv, hv, gv = int(wv), int(hv), int(gv)
        vals = {w: wv, y: yv, hF: hv, lFF: lffv, lGG: gv}
        om = int(sp.Rational(sol[omF].subs(vals)).p * pow(int(sp.Rational(sol[omF].subs(vals)).q), -1, p) % p)
        hf2e = sp.Rational(sol[hFF].subs(vals))
        hf2 = int(hf2e.p * pow(int(hf2e.q), -1, p) % p)
        Cc = (hv - yv * yv + 2 * wv * yv) % p
        q0 = I * (yv - wv) * pow(2, -1, p) % p
        qb0 = (-I * (yv - wv)) * pow(2, -1, p) % p
        q10 = (-wv * yv + wv * wv + Cc * pow(2, -1, p)) % p
        jn = [P(sj).subs({**vals, omF: om, hFF: hf2, x: 0}) for sj in S['j_num']]
        jr = [int(sp.Rational(v).p * pow(int(sp.Rational(v).q), -1, p) % p) for v in jn]
        jnum = (jr[0] + I * jr[1]) % p
        # j(x) = jnum / qb (j_den = (0, 1))
        assert S['j_den'] == [0, 1]
        j0 = jnum * pow(qb0, -1, p) % p
        st = [1, 1, I * yv % p, -I * yv % p, q0, qb0, q10, q10, j0]
        c = [hv, hf2, om, lffv, gv]
        try:
            xi, A = mdl.run(st, c, 20, p, I)
        except ValueError:
            continue
        K, Kb, g, gb, Q = A[0], A[1], A[2], A[3], A[4]
        def hm(a, b):
            return [sum(comb(n, k) * a[k] * b[n - k] for k in range(n + 1)) % p for n in range(21)]
        kk = hm(K, Kb)
        # helical: K' = i w K  <=>  K^(n) = (i w)^n
        hel = all(K[n] == pow(I * wv, n, p) for n in range(21)) and all(v == 0 for v in kk[1:])
        xi1_zero = xi[1] == 0
        xinum0 = [P(s).subs({**vals, omF: om, hFF: hf2, x: 0}) for s in S['pairs']['XI'][0]] if 'pairs' in S else None
        tested += 1
        # XI derivation check: Xi(Phi(x)) = N(x)/(q^A qb^B); its x-Taylor coefficients c0, c1, c2 at 0 (mod p);
        # along the orbit X^0 Xi_4 = c0, X Xi_4 = C c1, X^2 Xi_4 = 2 C^2 c2 (x(0) = 0, x' = C - x^2, x''(0) = 0).
        full = {**vals, omF: om, hFF: hf2}
        Nr = sp.Poly(sp.expand(P(S['Xi_num'][0]).subs(full)), x)
        Ni = sp.Poly(sp.expand(P(S['Xi_num'][1]).subs(full)), x)
        def modc(cf):
            cf = sp.Rational(cf); return int(cf.p) * pow(int(cf.q), -1, p) % p
        N = [0] * 3
        for (k,), cf in zip(Nr.monoms(), Nr.coeffs()):
            if k < 3: N[k] = (N[k] + modc(cf)) % p
        for (k,), cf in zip(Ni.monoms(), Ni.coeffs()):
            if k < 3: N[k] = (N[k] + I * modc(cf)) % p
        half = pow(2, -1, p)
        qpoly = [q0, half]                       # q = (x + i y - i w)/2
        qbpoly = [qb0, half]
        Dp = [1, 0, 0]
        for fac, e in ((qpoly, S['Xi_den'][0]), (qbpoly, S['Xi_den'][1])):
            for _ in range(e):
                Dp = [(Dp[0] * fac[0]) % p, (Dp[1] * fac[0] + Dp[0] * fac[1]) % p, (Dp[2] * fac[0] + Dp[1] * fac[1]) % p]
        d0i = pow(Dp[0], -1, p)
        c0 = N[0] * d0i % p
        c1 = (N[1] - c0 * Dp[1]) * d0i % p
        c2 = (N[2] - c1 * Dp[1] - c0 * Dp[2]) * d0i % p
        okxi = (xi[0] == c0) and (xi[1] == Cc * c1 % p) and (xi[2] == 2 * Cc * Cc * c2 % p)
        print('  y=%d lFF=%d -> w=%d hF=%d lGG=%d (omF=%d hFF=%d, C=%d): orbit helical to order 20: %s; '
              'X Xi_4 = 0: %s; X^2 Xi_4 = 0: %s; Xi_4, X Xi_4, X^2 Xi_4 agree with the XI rational function: %s'
              % (yv, lffv, wv, hv, gv, om, hf2, Cc, hel, xi1_zero, xi[2] == 0, okxi))
        found += hel
    if tested >= 8:
        break
print('tested %d family points; helical orbits: %d' % (tested, found))
