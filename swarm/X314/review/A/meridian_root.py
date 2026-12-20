"""Check of the root-following step in meridian.md §2 (Proposition 12), lines 44-58.

Setting: r(t,y)=r_*+rho(t)cos(theta(t)+m y), a=m rho rho', identity (1): (r a)' = d(y) a^2 + [H(y)F(t)+G(y)] r^2.
At a (complex) root y(t) of r: d = r_t/a, d_y = (r_ty a + r_y a_t)/a^2. Follow the root and compute the resulting
condition. The lane writes  r_tt + r_t r_ty / r_y = 0 ; here the total derivative is taken with the chain rule.
"""
import sympy as sp

t, y = sp.symbols('t y')
m, rs = sp.symbols('m r_star', nonzero=True)
rho = sp.Function('rho')(t)
th = sp.Function('theta')(t)
r = rs + rho * sp.cos(th + m * y)
a = m * rho * sp.diff(rho, t)
ys = sp.Function('Y')(t)          # the root y(t), r(t, Y(t)) = 0
rt, ry = sp.diff(r, t), sp.diff(r, y)
# d along the root:  d(Y(t)) = r_t(t,Y(t))/a(t)
d_on_root = (rt / a).subs(y, ys)
lhs = sp.diff(d_on_root, t)                     # total derivative of the right side
Ydot = (-rt / ry).subs(y, ys)                   # implicit differentiation of r(t,Y(t))=0
lhs = lhs.subs(sp.Derivative(ys, t), Ydot)
dy = ((sp.diff(rt, y) * a + ry * sp.diff(a, t)) / a**2).subs(y, ys)
rhs = dy * Ydot                                  # d/dt d(Y(t)) = d_y(Y) * Y'
cond = sp.simplify((lhs - rhs) * a)
rtt = sp.diff(r, t, 2).subs(y, ys)
print('a*(chain-rule derivative - d_y*Ydot) - r_tt  =', sp.simplify(cond - rtt))
lane = (sp.diff(r, t, 2) + rt * sp.diff(rt, y) / ry).subs(y, ys)
print('lane expression minus correct condition (r_tt) =', sp.simplify(lane - rtt))
print('so the correct condition at a root is r_tt = 0; lane formula has the extra term r_t r_ty / r_y')
