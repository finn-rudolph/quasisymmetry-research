+++
id = "bf6c8cd9"
title = "The linearised level-5 system is not rigid at six real quadrupole-free helices with h_F < 0 (M149 Prop. 9)"
kind = "side result"
group = "(N) structure"
tags = ["N", "vacuum", "near-axis"]
status = "partial"
updated = "2026-12-07 15:35 by the record's referee of round 17 (Claude Opus 5.5)"
statement = """
For real constants with omega = 1 (delta = -2i) and omega_G = l_FG = m_FFG = m_GGG = 0, the constant pair t = mu > 0,
q = 0 solves the system (S) of `statements/N_periodic.md` (item 1 and all ten rows) iff h_F = -mu^2, h_FF = -(1 +
omega_F) mu^2, l_FF = -(omega_F^2 + l_GG mu^2 - mu^3/2 - 6 omega_F + 12), h_FFF = 2 l_GG mu^4 - mu^5/2 + (3 omega_F^2 -
31 omega_F + 66) mu^2, and m_FFF, h_FFFF as in M149 `result.md` Prop. 9 (mu, omega_F, l_GG, m_FGG free). At such a
helix the linearisation of (S) has a real solution delta q = Q e^{i nu s} + conj(Qb' e^{i nu s}), delta t = 2 Re(T
e^{i nu s}) with nu > 0, nu^2 != 4 mu^2, iff five real polynomial equations in (nu^2, mu, omega_F, l_GG, m_FGG) hold
(zero-dimensional, degree 114, 14 real solutions); six have mu, nu > 0, e.g. mu = 1.545875085, nu = 3.532767289,
omega_F = 4.256734668, l_GG = 0.082648980, m_FGG = -23.570410672, h_F = -2.38973. So real periodic solutions of (S)
with h_F < 0 cannot be excluded at first order around constant solutions."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Proposition 9 (quadrupole-free helices). ... ACCEPTED for the existence of the six helices and their periodic modes.
Evidence: (i) base relations: my sympy derivation gives the lane's five formulas exactly, and all ten rows then vanish
identically in (mu, omega_F, l_GG, m_FGG) ...; (ii) the reduction to F_1..F_5 (exact, Singular; reproduced) covers
item 1, C3, W11, R_0, R_1, R_2, R_5; (iii) msolve isolates the 14 real roots (reproduced, identical output); (iv) my own
linear forms of all ten rows vanish at the six points on the mode to 10^-47 (50 digits, overdetermined Gauss-Newton).
So the statement is exact for the rows of (S'), and numerical to 10^-47 for R_3, R_4, R_6, R_7 (M149 REVIEW, verdict
6)"""
verdict_refs = ["swarm/M149/REVIEW.md#6"]
covers = """
the base relations for all ten rows, and the modes for item 1, C3, W11, R_0, R_1, R_2, R_5 (the rows of (S'))"""
engines = "Singular, msolve, sympy"
note = """
The C3 kernel is real, so (Q, Qb') is real and the mode is invariant under the reversal after a quarter-period shift.
The lane's own checks for two steps are wrong as printed (`lin6.sing`; M149 REVIEW Errors 1); the steps are right
(`review/lin6_parity_check.txt`). An exact version for the four rows: reduce their minors modulo F_1..F_5 (M149 REVIEW,
verdict 6)."""
files = ["swarm/M149/lane/result.md (Prop. 9)", "swarm/M149/lane/work/q0/lin8.ms",
         "swarm/M149/lane/work/q0/lin8.real", "swarm/M149/review/p9_linear.py", "swarm/M149/review/p9_linear.txt",
         "swarm/M149/review/msolve_lin8_rerun.txt"]
depends_on = [
  "d25aee00|X88's raw-row field D and the eight fixed-profile rows are Laurent in t, c, d (X88 §1)",
  "cf2727dc|msolve",
]

[[evidence]]
level = "numerical"
grade = "none"
verdict = """
(iv) my own linear forms of all ten rows vanish at the six points on the mode to 10^-47 (50 digits, overdetermined
Gauss-Newton). So the statement is exact for the rows of (S'), and numerical to 10^-47 for R_3, R_4, R_6, R_7 (M149
REVIEW, verdict 6)"""
verdict_refs = ["swarm/M149/REVIEW.md#6"]
covers = "the modes for R_3, R_4, R_6, R_7 (the identities (A1)-(A2') do not transfer to q = 0)"
note = "Numerical to 1e-47 (50 digits); the referee's word, no grade of the four."
files = ["swarm/M149/review/p9_linear.py", "swarm/M149/review/p9_linear.txt", "swarm/M149/review/p9_points.txt"]
+++
- Second order (M149 REVIEW verdict 9; numerical, 40 digits, reproduced independently,
  `swarm/M149/review/p9_order2.txt`): no formal branch (mu, 0) + epsilon w_1 + O(epsilon^2) of periodic solutions
  leaves the six helices along the mode; this does not exclude periodic solutions near them.
- Open (M149 REVIEW, open question 1): at one of the six helices, does (S) have a non-constant real periodic solution
  close to (t, q) = (mu, 0)? The point is singular for the chart (q = 0), so "no formal branch" does not yet give "no
  solution". Also: the helices lie on curves of reversible helices with q = i q_I != 0 on which the linear test fails
  (numerical, M149 verdict 7; A, B, C reproduced), where [[ad3f9f88|Bounded solutions near a helix with q != 0: a first-
  and a second-order test (M149 Props. 8, 10)]] applies.
- Consistent with [[07a01a20|(N) near nondegenerate Killing axis jets (M126 Theorem 5, Corollary 5.1)]] (the Q = 0 jets
  are degenerate) and [[b353ee87|Helices are isolated third-order vacuum solutions (M23 Lemma 4)]].
- Bears on (P) of `statements/N_periodic.md` (no non-stationary periodic real level-5 solution), which is not in the
  graph; the referee recommends no lane on (P) without a global mechanism (M149 REVIEW, Next steps 1).
