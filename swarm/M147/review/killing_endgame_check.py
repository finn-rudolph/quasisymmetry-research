"""Referee of M147: Lemma 6 (h_F = x' + |a|^2 - 2 omega tau t) against M126 Lemma 6.1(i) (h_F = 4|Q~|^2 - tau0^2),
on Killing data built directly in a Bishop frame (not from X88's field):
K = k0 e^{i tau0 s}, Q = q e^{2 i tau0 s}, g := K' + 2 conj(K) Q  (M126 Thm 3(a)); (L2)'s second equation defines h_F.
Run: SW_MEM_GB=1 swarm/sw run M147 swarm/M147/review/killing_endgame_check.py"""
import sympy as sp
s, k0, tau0, qr, qi = sp.symbols('s kappa0 tau0 q_r q_i', real=True)
I = sp.I
q = qr + I*qi
K = k0*sp.exp(I*tau0*s); Kc = k0*sp.exp(-I*tau0*s)
Q = q*sp.exp(2*I*tau0*s); Qc = sp.conjugate(q)*sp.exp(-2*I*tau0*s)
g = sp.diff(K, s) + 2*Kc*Q
gc = sp.diff(Kc, s) + 2*K*Qc
hF = sp.simplify((sp.diff(g, s) + 2*gc*Q)/K)          # (L2): g' = h_F K - 2 gb Q
assert sp.simplify(sp.diff(hF, s)) == 0
ok1 = sp.simplify(hF - (4*(qr**2 + qi**2) - tau0**2)) == 0   # M126 Lemma 6.1(i)
w0 = sp.simplify(4*sp.im(sp.expand(Kc*g)))
ok2 = sp.simplify(w0 - 4*k0**2*(tau0 + 2*qi)) == 0
om = w0/4; t = 1/k0**2
a = sp.simplify(g/K); c = sp.simplify(Q*Kc/K)
x, y = sp.re(a), sp.im(a)
tau_chart = sp.simplify(sp.im(a - 2*c))
ok3 = sp.simplify(y - om*t) == 0 and sp.simplify(tau_chart - tau0) == 0
lemma6 = sp.simplify(x**2 + y**2 - 2*om*tau0*t)          # x' = 0 for constant data
ok4 = sp.simplify(lemma6 - hF) == 0
at_circle = sp.simplify(hF.subs(tau0, 0))
print("h_F from (L2) on Killing data:", hF)
print("M126 Lemma 6.1(i) h_F = 4|Q~|^2 - tau0^2:", ok1, "; w0 = 4 kappa0^2 (tau0 + 2 Im Q~):", ok2)
print("chart: Im a = omega t and Im(a - 2c) = tau0:", ok3, "; Lemma 6 with x' = 0 equals h_F:", ok4)
print("at tau0 = 0: h_F =", at_circle, "(> 0 since w0 = 8 kappa0^2 Im Q~ != 0)")
assert ok1 and ok2 and ok3 and ok4
print("KILLING ENDGAME CROSS-CHECK PASSED")
