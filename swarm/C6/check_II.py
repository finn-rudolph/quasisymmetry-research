"""Exact check (rational arithmetic) of the second-fundamental-form formulas of normal_form.md in their general form,
on a random polynomial map x(p,s,t) (no constraint imposed):
  x_p = N0 n + alpha x_s + beta x_t,  h = [[U,F],[F,G]], V = x_p.x_s, W = x_p.x_t
  2 N0 L = 2V_s - U_p - alpha U_s + beta U_t - 2 beta F_s
  2 N0 M = V_t + W_s - F_p - alpha U_t - beta G_s
  2 N0 N = 2W_t - G_p - beta G_t + alpha G_s - 2 alpha F_t
With G_s = 0, F = C(p), W_s = C' - D, W_t = b_p + P, N0 = Delta^{-1/2} these are the l, m, n of normal_form.md."""
import sympy as sp, random
random.seed(3)
p, s, t = sp.symbols('p s t')
mons = [p**i * s**j * t**k for i in range(3) for j in range(3) for k in range(3) if i + j + k <= 3]
x = sp.Matrix([sum(sp.Rational(random.randint(-5, 5), random.randint(1, 4)) * m for m in mons) for _ in range(3)])
x += sp.Matrix([p, s, t])
xp, xs, xt = x.diff(p), x.diff(s), x.diff(t)
U, F, G, V, W = xs.dot(xs), xs.dot(xt), xt.dot(xt), xp.dot(xs), xp.dot(xt)
Dl = U * G - F**2
al, be = (G * V - F * W) / Dl, (U * W - F * V) / Dl
nn = xs.cross(xt)                      # sqrt(Dl) * unit normal (orientation of n = x_s x x_t / |.|)
N0sq = xp.dot(nn)                      # N0 * sqrt(Dl)
L, M, N = [x.diff(a, c).dot(nn) for a, c in ((s, s), (s, t), (t, t))]   # sqrt(Dl) * II
rhs = [2 * V.diff(s) - U.diff(p) - al * U.diff(s) + be * U.diff(t) - 2 * be * F.diff(s),
       V.diff(t) + W.diff(s) - F.diff(p) - al * U.diff(t) - be * G.diff(s),
       2 * W.diff(t) - G.diff(p) - be * G.diff(t) + al * G.diff(s) - 2 * al * F.diff(t)]
pt = {p: sp.Rational(1, 3), s: sp.Rational(-2, 5), t: sp.Rational(3, 7)}
for nm, II, r in zip('LMN', (L, M, N), rhs):
    # 2 N0 II = rhs  <=>  2 (N0 sqrtDl)(sqrtDl II) = rhs * Dl ; sign: n here is x_s x x_t, in the notes n = grad p/|grad p|
    val = (2 * N0sq * II - r * Dl).subs(pt)
    val2 = (2 * N0sq * II + r * Dl).subs(pt)
    print(nm, ': 2 N0 II - rhs =', sp.nsimplify(val), '   (other sign:', sp.N(val2, 5), ')')
