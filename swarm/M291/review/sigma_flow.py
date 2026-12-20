"""Referee re-derivation (M291 identity (T)) by linear field-line kinematics, independent of the lane's Boozer
relations. Near the axis, transverse Frenet coordinates xi = (X, Y) obey xi' = M xi (' = d/dphi_B), with
M = l' (S + tau J) + (tr M / 2) I, S symmetric traceless (strain, free), J = [[0,1],[-1,0]] (a line parallel to
the tangent has X' = tau Y, Y' = -tau X), no other antisymmetric part in vacuum (zero axial current).
Invariant ellipses parametrised xi = r A (cos u, sin u), A = [[g, 0], [c sigma/g, c/g]], u' = iota - N + chi'.
Requiring the flow to map the parametrisation onto itself: A' + u' A J^T = M A (4 equations). Eliminate the strain
(p, q) and tr M; what remains must be the lane's equation sigma' + u'(g^4/c^2 + 1 + sigma^2) + 2 l' tau g^2/c = 0."""
import sympy as sp
ph = sp.symbols("phi")
g, c, sig, lp, tau, up, p, q, tr = [sp.Function(n)(ph) for n in ("g", "c", "sigma", "lp", "tau", "up", "p", "q", "tr")]
A = sp.Matrix([[g, 0], [c * sig / g, c / g]])
J = sp.Matrix([[0, 1], [-1, 0]])
M = lp * (sp.Matrix([[p, q], [q, -p]]) + tau * J) + tr / 2 * sp.eye(2)
R = sp.simplify(A.diff(ph) + up * A * J.T - M * A)
eqs = [sp.Eq(R[i, j], 0) for i in range(2) for j in range(2)]
sol = sp.solve(eqs, [p, q, tr, sp.Derivative(sig, ph)], dict=True)
print("solutions:", len(sol))
for s in sol:
    sigp = s[sp.Derivative(sig, ph)]
    lane = -up * (g ** 4 / c ** 2 + 1 + sig ** 2) - 2 * lp * tau * g ** 2 / c
    print("sigma' - lane form:", sp.simplify(sigp - lane))
    print("tr M =", sp.simplify(s[tr]), "  (should be c'/c, i.e. -B0'/B0 for c = Bbar/B0)")
