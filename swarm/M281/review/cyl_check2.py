"""Referee re-derivation of the screw-pinch condition (*) of M281 linear.md Sec. 3 (independent of the lane's algebra).
Covariant strain (L_W g)_{ij} = W^k d_k g_ij + g_kj d_i W^k + g_ik d_j W^k in (r, theta, z), metric diag(1, r^2, 1),
contravariant W = (u, v/r, w) e^{i(m theta + k z)}, b = (0, s/r, c) with s = sin a(r), c = cos a(r), ap = a'(r).
r-derivatives by the chain rule (s' = c ap, c' = -s ap).  No global simplify (the lane's sympy attempt timed out)."""
import sympy as sp, random, mpmath as mp
r, m, k = sp.symbols('r m k')
s, c, ap = sp.symbols('s c ap')
U, U1, V, V1, Wz, W1 = sp.symbols('U U1 V V1 Wz W1')
I = sp.I
def D(expr):   # total r-derivative of an expression in r, s, c, U, V, Wz (first derivatives only)
    return (sp.diff(expr, r) + sp.diff(expr, s) * c * ap - sp.diff(expr, c) * s * ap
            + sp.diff(expr, U) * U1 + sp.diff(expr, V) * V1 + sp.diff(expr, Wz) * W1)
g = sp.diag(1, r**2, 1)
Wc = [U, V / r, Wz]                      # contravariant amplitudes (common factor e^{i(m th + k z)} dropped)
der = [D, lambda f: I * m * f, lambda f: I * k * f]      # d_r, d_theta, d_z acting on W^k e^{...}
dg = [lambda f: sp.diff(f, r), lambda f: 0 * f, lambda f: 0 * f]  # derivatives of the metric
b = [0, s / r, c]
L = [[sum(Wc[q] * dg[q](g[i, j]) for q in range(3)) + sum(g[q, j] * der[i](Wc[q]) for q in range(3))
      + sum(g[i, q] * der[j](Wc[q]) for q in range(3)) for j in range(3)] for i in range(3)]
sig = [sp.expand(sum(L[i][j] * b[j] for j in range(3))) for i in range(3)]
div = sp.expand(D(r * Wc[0]) / r + I * m * Wc[1] + I * k * Wc[2])
print("tangential rows contain U1,V1,W1:", [sig[i].has(U1) or sig[i].has(V1) or sig[i].has(W1) for i in (1, 2)])
sol = sp.solve([sig[1], sig[2]], [V, Wz], dict=True)[0]
kp = m * s / r + k * c
dv = sp.simplify(sol[V] - I * s * (m * s / r + 2 * k * c) * U / (r * kp**2))
dw = sp.simplify(sol[Wz] - (-I * k * s**2 * U / (r * kp**2)))
print("v, w minus lane formulas (should be 0 0):", dv, dw)
av, aw = sp.together(sol[V] / U), sp.together(sol[Wz] / U)
sub = {V: av * U, Wz: aw * U, V1: D(av) * U + av * U1, W1: D(aw) * U + aw * U1}
divs = sp.expand(div.subs(sub))
alpha = sp.together(sp.solve(divs, U1)[0] / U)
rad = sp.together(sig[0].subs(sub).subs(U1, alpha * U) / U)
num = sp.numer(rad)
# numeric tests at random points with s = sin a, c = cos a
def ev(expr, vals):
    return complex(sp.N(expr.subs(vals), 30))
def star(mv, kv, rv, a):
    rho = kv * rv * mp.cos(a) / mp.sin(a)
    return (mv + rho)**4 - (mv + 2 * rho)**2 - (kv * rv)**2
random.seed(1)
print("alpha + k^2/(r kpar^2) at random points:")
for _ in range(3):
    mv, kv, rv, a = random.randint(-3, 3), random.uniform(0.3, 2), random.uniform(0.2, 1), random.uniform(0.1, 1.4)
    vals = {m: mv, k: kv, r: rv, s: mp.sin(a), c: mp.cos(a), ap: random.uniform(-2, 2)}
    print("  ", abs(ev(alpha + k**2 / (r * kp**2), vals)))
print("radial residual R(m,k,r,a,a') / (*) at random points, two values of a' each:")
for _ in range(5):
    mv, kv, rv, a = random.randint(-3, 3), random.uniform(0.3, 2), random.uniform(0.2, 1), random.uniform(0.1, 1.4)
    base = {m: mv, k: kv, r: rv, s: mp.sin(a), c: mp.cos(a)}
    r1 = ev(rad, {**base, ap: 0.7}); r2 = ev(rad, {**base, ap: -1.9}); st = complex(star(mv, kv, rv, a))
    print(f"   m={mv} k={kv:.3f} r={rv:.3f} a={a:.3f}: R(a'=0.7)={r1:.6e} R(a'=-1.9)={r2:.6e} (*)={st:.6e} ratio={r1/st:.6e}"
          f" ratio*r^2*kpar^2/k^2={r1/st*complex(sp.N(((r**2)*kp**2/k**2).subs(base))) :.6e}")
# on an exceptional profile: choose rho root of (*) and a = acot(rho/(k r)); the residual must vanish
print("radial residual at roots of (*):")
for (mv, kv, rv, guess) in [(2, 1, 0.5, 0.5), (0, 2, 0.4, 2.0), (3, 1, 0.7, -1.0)]:
    rho = mp.findroot(lambda x: (mv + x)**4 - (mv + 2 * x)**2 - (kv * rv)**2, guess)
    a = mp.acot(rho / (kv * rv))
    print(f"   m={mv} k={kv} r={rv}: |R| = {abs(ev(rad, {m: mv, k: kv, r: rv, s: mp.sin(a), c: mp.cos(a), ap: 0.3})):.2e}")
# exact factor: numerator of R versus s^4 (*) = (m s + k r c)^4 - s^2 (m s + 2 k r c)^2 - k^2 r^2 s^4, modulo s^2 + c^2 = 1
num = sp.expand(sp.numer(sp.together(rad)))
den = sp.factor(sp.denom(sp.together(rad)))
print("a' in numerator:", num.has(ap))
starp = sp.expand((m * s + k * r * c)**4 - s**2 * (m * s + 2 * k * r * c)**2 - k**2 * r**2 * s**4)
G = sp.groebner([s**2 + c**2 - 1], s, c, m, k, r, order='lex')
q_, rem = sp.reduced(num, [starp], s, c, m, k, r)
rem = G.reduce(sp.expand(rem))[1]
print("numerator = q * s^4(*) + rem, rem mod (s^2+c^2-1) =", sp.simplify(rem))
qq = sp.expand(q_[0]); print("quotient q =", sp.factor(sp.expand(qq.subs(c**2, 1 - s**2))), "| q has I only as overall factor:", sp.expand(qq / sp.I).has(sp.I) is False)
print("denominator =", den)
