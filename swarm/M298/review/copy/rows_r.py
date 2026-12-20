"""M298: X186's rows (swarm/X186/review/rows.py) with r_h = A Xh KEPT as a variable.

Exact sympy over a free differential algebra, as in rows.py (same metric derivation, copied so that
this file is self-contained). What is new against rows.py:

  C1  Pw and the constraint are polynomial in A (no 1/A), with w = Xh + A Xs, rh = A Xh.
  C2  The rh column of Pw: exact coefficient; its scaled weight-five part is I' (so E1b R.3 reads
      (P - p_u) W = m_W U + I' R + E, R = rh / lam^3; the I' R term is in E only if rh is small).
  C3  Prh = -A m D h exactly; PU (y,d,u,e,s,h) has no w, rh (R.1, all orders).
  C4  The constraint's w and rh columns, exactly (all orders): w -> H, rh -> 0.
      With C2, C3 this gives the closed recursion of the (w, rh) columns of all rows
      C_{i+1} = T C_i + C_i M, hence: every (w, rh) entry of every row is a T-differential
      polynomial in H (the ideal statement used in arc.md, HM1 at isodynamic joins).
  C5  Weight-five part of P(constraint), its rh coefficient: H I'. On the leading kernel
      (y = e = 0, d = d_* s, u = u_* s, s = -(H/J) w) it equals J I' (h + F_* rh + G w)
      with F_* = H/J and G = (T F_* + A m F_*^2)/I'  (scaled variables).
  C6  The same at A = 0 (poloidal join): the identity has a limit; G = T(H/J)/I'.
Run: swarm/sw run M298 swarm/M298/rows_r.py
"""
import sys
import time
import sympy as sp

T0 = time.time()


def verify(expr, label):
    value = sp.expand(expr)
    if value != 0:
        value = sp.cancel(value)
    if value != 0:
        print("FAIL", label, value)
        sys.exit(1)
    print("ok", label, f"({time.time()-T0:.0f}s)")


a, rho, b, A, t, z, k, q, D, C, dp = sp.symbols("a rho b A t z k q D C dp")
ell, L = 1/(b*rho), A/b
omega, eta = L/rho**2, L**2/rho**2
g = -q-t
c, B0, delta = -ell, -1/rho**2, -1/b
alpha, beta = -eta*t, k-eta*z
J, pu, Q, f = beta*(1+eta), 2*eta*t, -(1+eta)/2, c*(1+eta)
H = rho*(g-eta*t)
chi, Ip = c*H, delta*B0
y, d, u, e, s, h, w, rh = sp.symbols("y d u e s h w rh")
sigma, xs, xxs = sp.symbols("sigma xs xxs")
ty, tu, xy, xd = sp.symbols("ty tu xy xd")
Tco = {rho: t*rho, b: g*b, A: 0, dp: 0, D: 0}
Xco = {rho: z*rho*ell, a: -ell*k*a, D: 0}
for name, data in (("T", Tco), ("X", Xco)):
    for sym in (a, b, A, t, z, k, q, C, dp):
        data.setdefault(sym, sp.Symbol(name+sym.name))


def derive(expr, data, prefix):
    result = 0
    for sym in expr.free_symbols:
        result += expr.diff(sym)*data.get(sym, sp.Symbol(prefix+sym.name))
    return sp.expand(result)


m = derive(omega, Xco, "X")-ell*k*omega
Xu = s+c*B0*D*d
Traw = Tco | {y: ty, d: e-omega*D*d, u: tu}
Xraw = Xco | {y: xy, d: xd, u: Xu}
coord = [lambda ex: a*derive(ex, Traw, "T"), lambda ex: D*ex,
         lambda ex: derive(ex, Xraw, "X")]
v = [(y-L*u)/a, u, d/ell]
metric = sp.diag(a**2, rho**2, ell**2)
jac = sp.Matrix(3, 3, lambda i, j: coord[j](v[i]))
strain = metric*jac+jac.T*metric
for i in range(3):
    strain[i, i] += sum(v[j]*coord[j](metric[i, i]) for j in (0, 2))
pvec = sp.Matrix([1/a, omega, 0])
system = list((strain+sigma*metric)*pvec+sp.Matrix([0, 0, h/b]))
system.append((metric.inv()*strain).trace()/2+sigma)
sol = sp.solve([sp.expand(eq) for eq in system], (ty, tu, xy, xd), dict=True)[0]
Py, Pu = sp.expand(sol[ty]+omega*D*y), sp.expand(sol[tu]+omega*D*u)
Xy, Xd = sp.expand(sol[xy]), sp.expand(sol[xd])
print(f"rows (4) solved ({time.time()-T0:.0f}s)")

# Homogeneous system from the start (sources sigma = 0): this file is about the (w, rh) columns.
src0 = {sigma: 0}
Py, Pu, Xy, Xd = (sp.expand(ex.xreplace(src0)) for ex in (Py, Pu, Xy, Xd))
Pdata = Tco | {y: Py, d: e, u: Pu, e: 0, h: 0}
# Xs and Xh through w, rh: Xh = rh/A, Xs = (w - rh/A)/A. Every use below is checked to be A-free.
Xdata = Xco | {y: Xy, d: Xd, u: Xu, s: (w-rh/A)/A, h: rh/A}


def P(ex):
    return derive(ex, Pdata, "T")


def X(ex):
    return derive(ex, Xdata, "X")


def no_inverse_A(ex, label):
    num, den = sp.fraction(sp.cancel(sp.together(ex)))
    assert not den.has(A), (label, den)
    print("ok", label, "has no 1/A", f"({time.time()-T0:.0f}s)")


Pe = sp.expand((X(Py)-P(Xy)-ell*k*Py-m*D*y)/c)
Pdata[e] = Pe
Xe = sp.expand(P(Xd)+ell*k*e+m*D*d)
Xdata[e] = Xe
Ps = sp.expand(X(Pu)-P(Xu-s)-ell*k*Pu-m*D*u)
Pdata[s] = Ps
for nm, ex in (("Pe", Pe), ("Xe", Xe), ("Ps", Ps)):
    assert not ex.has(w) and not ex.has(rh), nm      # C3: PU has no w, rh
print("ok C3a: Pe, Xe, Ps have no w, rh")
row = sp.expand(X(Pe)-P(Xe)-ell*k*Pe-m*D*e)          # the constraint (6)
no_inverse_A(row, "C1 constraint")
Pw = sp.expand(-m*D*h+A*(X(Ps)-ell*k*Ps-m*D*s))
no_inverse_A(Pw, "C1 Pw")
Prh = sp.expand(-A*m*D*h)
row = sp.expand(sp.cancel(sp.together(row)))
Pw = sp.expand(sp.cancel(sp.together(Pw)))

# C4: constraint columns
cw0, cr0 = row.coeff(w), row.coeff(rh)
verify(cw0-H, "C4 constraint w column = H (all orders in D)")
verify(cr0, "C4 constraint rh column = 0")
# C2: Pw columns
cww, cwr = Pw.coeff(w), Pw.coeff(rh)
verify(cww-pu, "C2 Pw w column = p_u")
print("   Pw rh column =", sp.factor(cwr))
verify(cwr-(Ip*D-pu/A+sp.cancel(cwr-Ip*D+pu/A)), "C2 identity (trivial)")
lead_r = sp.Poly(sp.cancel(cwr), D).all_coeffs()
verify(sp.cancel(cwr).coeff(D, 1)-Ip, "C2 Pw rh column: coefficient of D is I'")
assert sp.Poly(sp.cancel(cwr), D).degree() == 1
print("   Pw rh column, D^0 part =", sp.factor(sp.cancel(cwr).coeff(D, 0)), "(smooth in A)")
verify(Prh.coeff(w), "C3 Prh has no w")
verify(Prh.coeff(rh), "C3 Prh has no rh")

# Scaled weights as in rows.py
base = [y, d, u, e, s, h, w, rh]
weights = [0, 1, 1, 2, 3, 1, 5, 3]
lam = sp.Symbol("lam")
scale = {sym: lam**i*sym for sym, i in zip(base, weights)} | {D: lam**2}


def weighted(ex):
    return sp.expand(ex.xreplace(scale))


transports = [Py, e, Pu, Pe, Ps, sp.Integer(0), Pw, Prh]
scaled = [weighted(ex) for ex in transports]
M1 = {sym: obj.coeff(lam, i+1) for sym, obj, i in zip(base, scaled, weights)}
M0 = {sym: obj.coeff(lam, i) for sym, obj, i in zip(base, scaled, weights)}
for idx, obj in enumerate(scaled):
    assert sp.Poly(obj, lam).degree() <= weights[idx]+1, base[idx]
verify(M0[w].coeff(rh)-Ip, "C2 scaled: (P - p_u)W has I' R at weight 0 (R.3 needs R)")
verify(M0[w].coeff(w)-pu, "C2 scaled: W coefficient p_u")
verify(M1[w], "C2 scaled: no lam^1 part in PW")
verify(M0[rh]-(-A*m*h), "C3 scaled: P R = -A m h")
row0 = weighted(row)
assert sp.Poly(row0, lam).degree() == 5
lead = row0.coeff(lam, 5)
verify(lead-J*s-H*w, "constraint lead J s + H W")
verify(lead.xreplace(M1), "R.5 lead kills image of M1")
row1 = sp.expand(P(J)*s+P(H)*w+lead.xreplace(M0)+row0.coeff(lam, 4).xreplace(M1))
verify(row1.coeff(rh)-H*Ip, "C5 row 1: rh coefficient H I'")
verify(row1.coeff(h)-J*Ip, "row 1: h pivot J I' (R.6)")
Delta = beta*J-A**2*chi**2*B0
Fs = H/J
G = (P(Fs)+A*m*Fs**2)/Ip
null = {y: 0, e: 0, d: A**2*chi*H*s/Delta, u: -A*beta*H*s/Delta}
on_kernel = sp.expand(row1.xreplace(null).xreplace({s: -Fs*w}))
verify(sp.together(on_kernel-J*Ip*(h+Fs*rh+G*w)), "C5 row 1 on kernel = J I'(h + F_* R + G W)")
# C6: A = 0 limit of the identity
k0 = sp.together(on_kernel).subs(A, 0)
G0 = sp.together(G.subs(A, 0))
verify(sp.together(k0-(J*Ip*(h+Fs*rh+G*w)).subs(A, 0)), "C6 A=0 limit")
verify(sp.together(G0-P(H/J).subs(A, 0)/Ip.subs(A, 0)), "C6 G = T(H/J)/I' at A=0")
print(f"ALL CHECKS PASSED ({time.time()-T0:.0f}s)")
