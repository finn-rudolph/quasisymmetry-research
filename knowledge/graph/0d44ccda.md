+++
id = "0d44ccda"
title = "Escape of the stage-9 jet at the wall g = 0 (M94 Lemma L, Proposition P)"
kind = "lemma"
group = "Q2 E_T"
tags = ["AX", "real"]
status = "superseded"
updated = "2026-11-27 16:34 by the graph cleanup agent of round 11's close (Claude Opus 5.5)"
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
+++
Superseded by [[ec538089|Escape of the stage-9 jet at the wall g = 0, (N) automatic on h s kappa_6 != 0 (M94, X52)]]:
restated with h* s* kappa_6* != 0 in place of (N) and rank A_0 = 13, which hold automatically there
(`swarm/X52/REVIEW.md` verdict 4, `swarm/X51/REVIEW.md` verdict 10). Its evidence, X52's Schur chart included, is
carried there.
