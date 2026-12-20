"""M301 referee: the sign of C = B.u on the needles forces V_{1,xy}(0) = 0 (normal section), which (R4) needs.

rank_one.md 2(d) derives (R4) from "every section Hessian of b at 0 is a multiple of lambda^2", i.e.
V_{1,xy}(0) = V_{1,yy}(0) = 0 for the waveform mode z = x + i V_1.  V_{1,yy}(0) = 0 follows from d >= 3.  The file
derives V_{1,xy}(0) = 0 from the strict sign of the Jacobian V_{1,y}, which rests on the homeomorphism claim of
2(b), step 6 (not established: the phase depends on the section).  Replacement argument:

  On the orbit disc (flux density sigma0 > 0 in the coordinates (x, y)), u = u^t d_t + ubar with
  ubar = (G_y d_x - G_x d_y)/sigma0 and u^t = -ubar(phi), phi = arg(z)/n  (u(b) = 0, b = f_g(t + phi)).
  With G = Psi(|z|^2):  ubar(arg z) = -2 Psi' V_{1,y} / sigma0, so  u^t = 2 Psi' V_{1,y} / (n sigma0).
  C = alpha(u) = u^t (tau_q/2pi) F + alpha(ubar), and alpha(ubar) = O(|xi|^2) when D is normal to Gamma at x0.
  With V_1 = a x y + O(y^3, x^2, ...), the level |z| = w meets y = 0 at x = +-w + O(w^2), where
  C = +- (2 Psi'(0) a w/(n sigma0)) (tau_q/2pi) B0^2 + O(w^2):  opposite signs unless a = 0.
  C has one sign on every T_i (reduction.md Theorem B(b)), so a = 0.

Checked here (exact, sympy): the formula u^t = 2 Psi' V_y/(n sigma0) for general V and Psi, with sigma0 = 1, and the
values of u^t at (+-w, 0) in the model V = a x y + y^3 + e x^2 (any e).
"""
import sympy as sp

ok = True
t, x, y, a, e, w = sp.symbols('t x y a e w', real=True)
for n in (1, 2, 3):
    V = sp.Function('V', real=True)(x, y)
    Psi = sp.Function('Psi')
    z2 = x**2 + V**2
    G = Psi(z2)
    phi = sp.atan2(V, x)/n
    ubar_phi = sp.diff(G, y)*sp.diff(phi, x) - sp.diff(G, x)*sp.diff(phi, y)
    expect = -2*sp.diff(Psi(sp.Symbol('s')), sp.Symbol('s')).subs(sp.Symbol('s'), z2)*sp.diff(V, y)/n
    r = sp.simplify(ubar_phi - expect) == 0
    # also through the waveform: b = 1 + Re(e^{int} z) + Re(e^{2int} z^2)/3, u^t = -ubar(b)/b_t
    b = 1 + sp.re(sp.exp(sp.I*n*t)*(x + sp.I*V)) + sp.re((sp.exp(sp.I*n*t)*(x + sp.I*V))**2)/3
    b = sp.expand(sp.expand_complex(b))
    ubar_b = sp.diff(G, y)*sp.diff(b, x) - sp.diff(G, x)*sp.diff(b, y)
    r2 = sp.simplify(ubar_b/sp.diff(b, t) - expect) == 0
    print(f"n={n}: ubar(phi) = -2 Psi' V_y / n : {r}    ubar(b)/b_t = ubar(phi) : {r2}")
    ok &= r and r2

# model with a mixed term
for n in (1, 3):
    Vm = a*x*y + y**3 + e*x**2
    z2 = x**2 + Vm**2
    G = z2                      # Psi = id
    phi = sp.atan2(Vm, x)/n
    ut = -(sp.diff(G, y)*sp.diff(phi, x) - sp.diff(G, x)*sp.diff(phi, y))
    ut = sp.simplify(ut)
    # crossing of the level |z|^2 = w^2 with y = 0: x^2 (1 + e^2 x^2) = w^2
    up = sp.series(ut.subs(y, 0).subs(x, w), w, 0, 2).removeO()
    um = sp.series(ut.subs(y, 0).subs(x, -w), w, 0, 2).removeO()
    print(f"n={n}: u^t = {sp.factor(ut)};  at (+w,0): {sp.simplify(up)} + O(w^2);  at (-w,0): {sp.simplify(um)} + O(w^2)")
    ok &= sp.simplify(up + um) == 0 and sp.simplify(up - 2*a*w/n) == 0
print("ALL OK" if ok else "FAILURE")
raise SystemExit(0 if ok else 3)
