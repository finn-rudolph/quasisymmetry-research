"""Referee check (X76 REVIEW, addendum 2026-12-04): the factor a(p) in Theorem A_p's conclusion u_o = a(p) K.

Prediction (X76 REVIEW verdict 7, identity (5)): a(p) = C(p) exp(-int D(p)/C(p) dp) up to a constant factor.
Theorem A_p defines its Killing field as v = u_o / a(p) in two equivalent ways:
  - M26 Lemma P1 (`swarm/M26/stellarator_vacuum.tex` l. 1723): a'/a = (C' - D)/C;
  - M134 `theorem_Ap.md` step 7 with `line_formulas.md` Sec. 1: psi = Psi(p), Psi' = 1/C, l(psi) = D, u = u_o/C,
    c(psi) = exp(int l dpsi), v = c(psi) u, so a = C / c(psi(p)).
Checks:
  A1 a := C exp(-int_{p0}^p D/C) solves Lemma P1's ODE (generic analytic C, D).
  A2 Lemma P1's strain: with S_{u_o} B = (C' - D)/2 grad p, v = u_o/a(p) has S_v B = 0 exactly for that ODE.
  A3 M134 route on concrete profiles (C = 1 + p^2, D = p^3 + 2): Psi = atan p, inverted, l(psi) = D(tan psi),
     c(psi) = exp(int_0^psi l), C / c(Psi(p)) equals C exp(-int_0^p D/C) (independent change of variables).
  A4 (AX_p) normalization (statements/AXp.md 4.2, c(t) = exp int_0^t l): with u = u_o/C, v = c(psi) u = u_o / a.
  A5 X76 identity (5), D = (1/tau) d(tau C)/dp, is equivalent to (tau a)' = 0: the field u_o/a has a constant period
     on a regular shell, i.e. A_p's Killing field is a constant multiple of X76's K = tau u_o.
  B  the explicit Grad-Shafranov family of `axisym_family.py` (p = -c q - q^2/2, F = sqrt(F0^2 - 8 q), C = p'(q) F,
     D = F'(q), u_o = p'(q) R0 by its check A5a): a = F0 p'(q), so u_o / a = R0 / F0 is Killing, and with
     tau = 1/(c + q) (period of p'(q) R0 over 2 pi) tau a = -F0 is constant.
Exit 0 iff all pass; 3 otherwise.
"""
import sys
import sympy as sp

ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)


p, p0, s, t, psi = sp.symbols('p p0 s t psi', real=True)
Cf, Df = sp.Function('C'), sp.Function('D')
C, D = Cf(p), Df(p)
I = sp.Integral(Df(s) / Cf(s), (s, p0, p))
a = C * sp.exp(-I)

# A1
lhs = sp.diff(a, p) / a
check("A1 a = C exp(-int D/C) solves a'/a = (C' - D)/C", sp.simplify(lhs - (sp.diff(C, p) - D) / C) == 0)

# A2 S_v B = (1/a) S_{u_o} B + (1/2)(u_o (grad(1/a).B) + grad(1/a) (u_o.B)), B.grad p = 0, u_o.B = C:
#    coefficient of grad p
coef = (sp.diff(C, p) - D) / (2 * a) + sp.Rational(1, 2) * sp.diff(1 / a, p) * C
check("A2 S_v B = 0 for v = u_o/a(p)", sp.simplify(coef) == 0)

# A3 concrete profiles, M134's route through psi
Cc = 1 + p**2
Dc = p**3 + 2
Psi = sp.integrate(1 / Cc, (p, 0, p))                     # atan(p)
check("A3a Psi = atan(p)", sp.simplify(Psi - sp.atan(p)) == 0)
l_of_psi = Dc.subs(p, sp.tan(psi))                         # l(psi) = D(p(psi)), p = tan psi
c_of_psi = sp.exp(sp.integrate(l_of_psi.subs(psi, t), (t, 0, psi)))
a_m134 = Cc / c_of_psi.subs(psi, sp.atan(p))
a_x76 = Cc * sp.exp(-sp.integrate(Dc / Cc, (p, 0, p)))
diff = sp.simplify(sp.expand_log(sp.log(a_m134) - sp.log(a_x76), force=True))
num = [abs(sp.N((a_m134 - a_x76).subs(p, x0), 30)) for x0 in (sp.Rational(-7, 5), sp.Rational(1, 3), 2)]
check("A3b C/c(Psi(p)) = C exp(-int_0^p D/C) (symbolic log difference %s; at 3 points max %s)"
      % (diff, sp.N(max(num), 5)), diff == 0 and max(num) < sp.Float('1e-25'))

# A4 (AX_p) normalization: v = c(psi) u with u = u_o/C and c(psi(p)) = exp(int D/C dp) (A3's change of variables)
v_over_uo = sp.exp(I) / C
check("A4 c(psi) u = u_o / a", sp.simplify(v_over_uo - 1 / a) == 0)

# A5 identity (5) <=> (tau a)' = 0. tau is any positive function; (5) solved for tau': tau' = tau (D - C')/C.
tauf = sp.Function('tau')
tau = tauf(p)
id5 = sp.diff(tau * C, p) / tau - D                         # = 0 is identity (5)
dlog_tau_a = sp.diff(tau, p) / tau + sp.diff(a, p) / a      # (tau a)'/(tau a)
# dlog_tau_a = id5 / C identically, so (tau a)' = 0 <=> (5) where C != 0
check("A5 (log tau a)' = ((1/tau)(tau C)' - D)/C identically: (5) <=> tau a constant where C != 0",
      sp.simplify(dlog_tau_a - id5 / C) == 0)

# B the explicit family of axisym_family.py (flux variable q; dp = p'(q) dq)
q, c, F0, r = sp.symbols('q c F0 r', positive=True)
pq = -c * q - q**2 / 2
dpq = sp.diff(pq, q)
Fq = sp.sqrt(F0**2 - 8 * q)
Cq = dpq * Fq
Dq = sp.diff(Fq, q)
# int_0^q D/C dp = int_0^q D(r)/C(r) p'(r) dr
Iq = sp.integrate((Dq / Cq * dpq).subs(q, r), (r, 0, q))
aq = sp.simplify(Cq * sp.exp(-Iq))
# sympy's antiderivative passes through log of a negative number; on the family's domain F0^2 > 8 q the branch
# factors cancel: sqrt(8 q - F0^2) = i sqrt(F0^2 - 8 q). Check symbolically after that substitution and numerically.
aq_real = sp.simplify(aq.subs(sp.sqrt(-F0**2 + 8 * q), sp.I * sp.sqrt(F0**2 - 8 * q)))
pts = [{F0: 3, c: sp.Rational(1, 2), q: sp.Rational(1, 4)}, {F0: 5, c: 2, q: sp.Rational(3, 2)},
       {F0: sp.Rational(7, 3), c: sp.Rational(1, 10), q: sp.Rational(1, 7)}]
errB1 = max(abs(sp.N((aq - F0 * dpq).subs(P), 30)) for P in pts)
check("B1 a = F0 p'(q) on the family (sympy: %s; after the branch substitution: %s; numerical max error %s)"
      % (aq, aq_real, sp.N(errB1, 5)), sp.simplify(aq_real - F0 * dpq) == 0 and errB1 < sp.Float('1e-25'))
tau_q = 1 / (c + q)          # u_o = p'(q) R0 = -(c + q) R0, R0 of period 2 pi
errB2 = max(abs(sp.N((tau_q * aq + F0).subs(P), 30)) for P in pts)
check("B2 tau a = -F0 is constant", sp.simplify(tau_q * aq_real + F0) == 0 and errB2 < sp.Float('1e-25'))
# identity (5) on the family, in q: (1/tau) d(tau C)/dq / p'(q) = D
check("B3 identity (5) on the family for all c > 0", sp.simplify(sp.diff(tau_q * Cq, q) / dpq / tau_q - Dq) == 0)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 3)
