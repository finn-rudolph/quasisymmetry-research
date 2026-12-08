"""M163 brief writer: check the elementary claims of Part B of statements/T_level5.md (exact, sympy).

1. Under level 2 (K' = g - 2 Kb Q, g' = hF K - 2 gb Q, and conjugates with independent bars), Q' = u Q, Qb' = v Qb,
   and delta = K gb - Kb g, the chart coordinates t, c, d, a satisfy the first four components of D:
   Dt = t(2(c+d-a) - dl t), Dc = c(u + sigma), Dd = d(v - sigma), Da = hF - a^2 - 2 dl t c, sigma = dl t + 2(c-d).
2. delta is constant along level 2; 2i(K gb - Kb g) = w0 gives delta = w0/(2i).
3. The jet recurrence: for r_j = Q^(j)/Q, r_(j+1) = r_j' + u r_j (j >= 1), and the same for s_j.
4. Real data (bars = conjugates, hF real): conj(a) = a + delta t, the torsion tau = Im(a - 2c) (from K'/K = a - 2c and
   K'/K = kappa'/kappa + i tau) equals (i/2) sigma, and 1/sqrt(t) = |K|.
5. The chart coordinates are invariant under K -> l K, Kb -> Kb/l, g -> l g, gb -> gb/l, Q -> l^2 Q, Qb -> Qb/l^2
   (the complexified constant frame rotation; for real data |l| = 1 and Q picks up the conjugate phase convention of
   chi_2 = (Q zetab^2 + Qb zeta^2)/2 with zeta -> zeta/l).
Run: swarm/sw run M163 swarm/M163/brief/check_partB.py
"""
import sys

import sympy as sp

s = sp.Symbol("s", real=True)
hF, l = sp.symbols("hF l")
K, Kb, g, gb, Q, Qb = [sp.Function(n)(s) for n in ("K", "Kb", "g", "gb", "Q", "Qb")]
u, v = sp.symbols("u v")

lvl2 = {
    K.diff(s): g - 2 * Kb * Q,
    Kb.diff(s): gb - 2 * K * Qb,
    g.diff(s): hF * K - 2 * gb * Q,
    gb.diff(s): hF * Kb - 2 * g * Qb,
    Q.diff(s): u * Q,
    Qb.diff(s): v * Qb,
}


def dd(expr):
    return sp.simplify(sp.diff(expr, s).subs(lvl2))


ok = True


def check(name, expr):
    global ok
    z = sp.simplify(sp.together(expr))
    print(f"{name}: {'0' if z == 0 else z}")
    ok &= z == 0


dl = K * gb - Kb * g
t, c, d, a = 1 / (K * Kb), Q * Kb / K, Qb * K / Kb, g / K
sigma = dl * t + 2 * (c - d)
check("1 Dt", dd(t) - t * (2 * (c + d - a) - dl * t))
check("1 Dc", dd(c) - c * (u + sigma))
check("1 Dd", dd(d) - d * (v - sigma))
check("1 Da", dd(a) - (hF - a ** 2 - 2 * dl * t * c))
check("2 D delta", dd(dl))
w0 = sp.Symbol("w0")
print("2 delta from 2i(K gb - Kb g) = w0:", sp.solve(sp.Eq(2 * sp.I * sp.Symbol("delta"), w0), sp.Symbol("delta")))

# 3. jets: Q^(j)/Q with Q a generic function
q = sp.Function("q")(s)
r = [None] + [q.diff(s, j) / q for j in range(1, 7)]
for j in range(1, 6):
    check(f"3 r_{j + 1} = r_{j}' + u r_{j}", r[j + 1] - (sp.diff(r[j], s) + r[1] * r[j]))

# 4. real data: K = kappa e^{i Theta}, g = x0 + i y0 arbitrary complex, Q arbitrary complex
kap, Th, gr, gi, qr, qi, kp, thp = sp.symbols("kappa Theta gr gi qr qi kp thp", real=True)
Kr = kap * sp.exp(sp.I * Th)
gR = gr + sp.I * gi
QR = qr + sp.I * qi
sub = {K: Kr, Kb: sp.conjugate(Kr), g: gR, gb: sp.conjugate(gR), Q: QR, Qb: sp.conjugate(QR)}
aR, tR, cR, dR, dlR = [sp.expand_complex(x.subs(sub)) for x in (a, t, c, d, dl)]
check("4 conj(a) - (a + dl t)", sp.expand_complex(sp.conjugate(aR) - (aR + dlR * tR)))
check("4 d - conj(c)", sp.expand_complex(dR - sp.conjugate(cR)))
check("4 delta + conj(delta) (delta imaginary)", sp.expand_complex(dlR + sp.conjugate(dlR)))
check("4 t - 1/kappa^2", tR - 1 / kap ** 2)
# K'/K = a - 2c by level 2; for K = kappa e^{i Theta}: K'/K = kappa'/kappa + i Theta', so tau = Theta' = Im(a - 2c)
check("4 K'/K - (a - 2c)", dd(K) / K - (a - 2 * c))
tau = sp.im(sp.expand_complex(aR - 2 * cR))
sigR = sp.expand_complex(dlR * tR + 2 * (cR - dR))
check("4 tau - (i/2) sigma", sp.expand_complex(tau - sp.I / 2 * sigR))

# 5. rotation invariance
rot = {K: l * K, Kb: Kb / l, g: l * g, gb: gb / l, Q: l ** 2 * Q, Qb: Qb / l ** 2}
for name, x in (("t", t), ("c", c), ("d", d), ("a", a), ("delta", dl)):
    check(f"5 {name} invariant", x.subs(rot, simultaneous=True) - x)

print("ALL OK" if ok else "FAILED")
sys.exit(0 if ok else 3)
