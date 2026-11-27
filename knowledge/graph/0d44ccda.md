+++
id = "0d44ccda"
title = "Escape of the stage-9 jet at the wall g = 0 (M94 Lemma L, Proposition P)"
kind = "lemma"
group = "Q2 E_T"
tags = ["AX", "real"]
status = "superseded"
updated = "2026-11-27 16:07 by the referee of X51 (Claude Opus 5.5)"
statement = """
Notation of [[68342c39|Shear chain of M40's stage-9 model at g = 0 (M94)]]. Let (y(t), h(t), g(t), s(t)), 0 < t <= t0,
be continuous real zeros of the reduced model with g(t) != 0, g(t) -> 0, (h, s) -> (h*, s*), y_lo(t) -> y_lo*, and
rank A = 14 along the curve; put A_0 = A(y_lo*; h*, 0, s*). (a) Along a subsequence the left kernels of A(t) converge
to a 14-dimensional space L* inside the left kernel of A_0, and l . F_0(y_lo*; h*, 0, s*) = 0 for every l in L*.
Where rank A_0 = 13 the left kernel of A_0 has dimension 15, and its 15 conditions together say that y_lo* is the low
part of an (AX0) stage-9 jet over (h*, s*) (a real zero of F at g = 0). (b) If moreover kappa_6(y_lo*) != 0,
rank A_0 = 13 and the smallest singular value sigma of A satisfies sigma >= c g^2 (c > 0) along the curve, then
sigma is of exact order g^2 and y_hi = -(delta / sigma) v + O(1), where delta is the left singular vector of sigma
applied to F_0, and v = k0 - (30 g / kappa_6) k1 + 3 h g e8_3 + O(g^2) is its right singular vector up to
normalisation. If delta stays away from 0, y_hi has exact order g^-2 along k0 and e6_2 exact order g^-1; if
delta = O(g), y_hi = O(g^-1) along k0, e6_2 stays bounded, and y_lo* is the low part of an (AX0) stage-9 jet."""

[[evidence]]
level = "exact"
grade = "accepted in outline"
verdict = """
Lemma L and its Corollary ... ACCEPTED (proved) (verdict 5); Proposition P ... Accepted in outline (proved under its
hypotheses (N), rank A_0 = 13 and kappa_6 != 0) (verdict 6) (M94 REVIEW)"""
verdict_refs = ["swarm/M94/REVIEW.md#5-6"]
stage = "9"
note = """
Level exact: a proof (Lemma L elementary; Proposition P a singular-value argument) on the exact identities of the
shear-chain fact. (a) is M94's Lemma L (limits of left kernels of a constant-rank family) and its Corollary. (b) is
Proposition P with the referee's precisions: orders are two-sided bounds (sigma ~ g^2 from (N) and kappa_6 A(g) k(g) =
O(g^2), exact in [[68342c39|Shear chain of M40's stage-9 model at g = 0 (M94)]]); the right singular vector is
k(g)/|k(g)| + O(g^2) because sigma_13 stays bounded below. Not proved: limits of g^2 e7_1, g e7_1 (the leading
constants), and the converse "an (AX0) limit forces order <= 1" (delta may tend to 0 more slowly than g). (N) is an
assumption; on every resolved arc sigma_13/sigma_1 is 2e-5..2e-2 and the predicted ratios g e6_2/(g^2 e7_1) ->
-30/kappa_6, e7_2/e6_2, e8_4/e6_2, e8_3/e7_1 hold to 3-4 digits on four class-2 arcs (numerical, verdict 7). kappa_6 =
30 g'(x0) (CLAIM), so the hypothesis kappa_6 != 0 is M34's simple zero g_1 != 0. An (AX0) stage-9 jet here is a real
zero of the model at g = 0 (M34: (AX0)'s normal form is (AX)'s at g = 0)."""
files = ["swarm/M94/theorem.md (Sec. 2-3)", "swarm/M94/review/ref_kg.txt", "swarm/M94/review/ref_lead.py",
         "swarm/M94/review/ref_lead.txt", "swarm/M94/classify2_70.txt"]
depends_on = ["68342c39|Shear chain of M40's stage-9 model at g = 0 (M94)"]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
The shear wall: a 13-column Schur chart ... ACCEPTED (proved; elementary), given 68342c39 (X52 REVIEW, verdict 4)"""
verdict_refs = ["swarm/X52/REVIEW.md#4"]
covers = "(b), by a second proof that also gives the limit of g^2 e7_1"
stage = "9"
note = """
X52 `mechanism.md` Sec. 4: with kappa_6 a unit and rank A_0 = 13, write y_hi = J x + t k(g) (J the 13 coordinate
columns other than e7_1, t = e7_1) and eliminate x on a non-zero 13-minor: g^2 t r(g) = -bbar(g) with r regular, and
A [J | k(g)] is equivalent to diag(B, g^2 rbar) under bounded invertible factors. So (N) is equivalent to r(0) != 0
along a convergent arc, g^2 e7_1 -> -bbar_i(0)/r_i(0) (any i with r_i(0) != 0), bbar(0) = 0 iff y_lo* is the low part
of an (AX0) stage-9 jet, and Lemma L's limit is the annihilator of the 13 wall columns and r(0). The real version of
X45's two-link chart (`swarm/X45/theorem.md`). The limit of g e7_1 on class 1 still needs a first-order limit of
bbar(g)/g."""
files = ["swarm/X52/mechanism.md (Sec. 4)", "swarm/X52/REVIEW.md (verdict 4)"]
depends_on = ["68342c39|Shear chain of M40's stage-9 model at g = 0 (M94)"]
+++
- Superseded by [[ec538089|Escape of the stage-9 jet at the wall g = 0, (N) automatic on h s kappa_6 != 0 (M94, X52)]]:
  restated with h* s* kappa_6* != 0 in place of (N) and rank A_0 = 13 (`swarm/X51/REVIEW.md` verdict 10).
- (N) and rank A_0 = 13 are automatic where h* s* kappa_6(y_lo*) != 0 (the referee of X52's finding,
  `swarm/X52/REVIEW.md` verdict 4; exact through X45's residual, no grade of its own): A k(g) = -30 g^2 D / kappa_6
  with X45's divided column D = (A k1 - kappa_6 e_401)/g, and X45's exact Bareiss run gives D's Schur residual modulo
  [A_s | e_401] the constant 60 on row (8, (1, 2, 1)) (`swarm/X45/rank.txt`: 1696708289769976627200000 h^3 s^3 over
  the 13-th pivot 28278471496166277120000 h^3 s^3), so r(0) != 0 identically there. Checked with M56's Q-model through
  M94's referee's reader at 12 random rational points (rank [A(0) J | rho0] = 14; sigma_min(A(g))/g^2 tends to a
  non-zero constant; `swarm/X52/review/ref_N_automatic.txt`). So on h* s* kappa_6* != 0, (b) needs only a convergent
  bounded low jet; a restatement without (N) is the orchestrator's call (X52 REVIEW, Open ends).

Observed on E_T(R): [[b5b9aa4b|E_T(R) at the wall g = 0: two kinds of ends (M94)]]. Class 1 (delta = O(g)) ends at
real (AX0) stage-9 jets: [[6aa2ca0d|(AX0)(i) fails at stage 9 (exceptional curve)]].
