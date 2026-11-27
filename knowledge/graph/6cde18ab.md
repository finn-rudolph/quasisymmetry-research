+++
id = "6cde18ab"
title = "Stratified Cramer rule at invariant stage-9 jets (M96)"
kind = "lemma"
group = "Q2 invariant jets"
tags = ["AX"]
status = "proved"
updated = "2026-11-27 16:56 by the referee of round 11's record (Claude Opus 5.5)"
statement = """
Let y be an invariant stage-9 jet at the crossing over (h, g, s) with h g s != 0, M(y) = [C | c_P | c_u] M40's
linearised odd system, K(y) the left kernel of C(y), v(y) = (q + 4hs, -q + (g - 4h)s), and F_i = l_i(Phi_6), i = 1..4,
M63's constant-coefficient stage-10 functions ([[f306189d|Stage-10 obstruction at invariant crossing jets: five
functionals (M63)]]); stage-9 rows are labelled abc by their monomial x^a y^b z^c. Every kappa in K(y) has
kappa_500 = kappa_320 = kappa_140 = 0, kappa_311 = kappa_131, kappa_302 = 3 kappa_122 - 8 (h + 2s) kappa_311 and
(kappa.c_P)(q + 4hs) + (kappa.c_u)(-q + (g - 4h)s) = 5 kappa_104 F1 + 4 kappa_113 F2 + 3 kappa_122 F3 + 2 kappa_311 F4;
F5 does not occur. Where rank C(y) = 26 this is S v = L F, with S the 2 x 2 Schur complement of M on (P, u11) and
L = (5 kappa_104, 4 kappa_113, 3 kappa_122, 2 kappa_311) over a basis of K(y): off H (rank S = 2) v = S^-1 L F; on H
(rank S = 1) one combination mu.F of F1..F4 vanishes and M40's (R_A) function is another one up to a non-zero factor;
on E_T (S v = 0) L F = 0."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Theorem 1: ACCEPTED (proved; computer-assisted through Lemma 1, so exact as a level) (M96 REVIEW, verdict 3);
Corollary 2: ACCEPTED (proved, level exact as for Theorem 1), given rank C = 26 (verdict 4)"""
verdict_refs = ["swarm/M96/REVIEW.md#3-4"]
stage = "10"
note = """
Proof (`swarm/M96/theorem.md` Sec. 3-4): apply kappa^T to the re-centring identity M(y~) xi(y~) = R Phi_6(y~) at every
point y~ of the free family times the level-9 coordinates; kappa^T M is constant there (Lemma 2), so kappa^T R kills
the stage-10 matrix A and lies in span(l1..l5); its [x^3y^2z] coefficient kappa_320 is 0, so l5 drops out. Needs no
rank assumption and no inverse of M; the 2 x 2 form needs rank C = 26 (<= 26 proved, = 26 observed). (xi_P, xi_u11)
= v(y) is M40 Lemma 1 (M40 REVIEW verdict 1, ACCEPTED). Over characteristic 0; the proof's own constants are units
mod p >= 11 (the tests' primes)."""
files = ["swarm/M96/theorem.md (Sec. 3, 4)", "swarm/M96/REVIEW.md (verdicts 3, 4)"]
depends_on = ["75e0c575|Odd system at invariant stage-9 jets: level-8 block, free family through Z (M96)",
              "d23b8cb5|Invariant stage 10 is the re-centring condition (M63)",
              "f306189d|Stage-10 obstruction at invariant crossing jets: five functionals (M63)",
              "ae63ff29|Re-centring mechanism (M40 Theorem 2)",
              "176699ef|Even core EC9 and K45 for Pi (M70)",
              "584ee5f0|Fibre directions are triangular in the z-exponent, stages 9-11 (M63)"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "Tests at points ... CLAIM (exact mod p, M40's engine), now consistent with the proof (M96 REVIEW, verdict 7)"
verdict_refs = ["swarm/M96/REVIEW.md#7"]
covers = """
the identity, kappa on Z, kappa_302, and K, S, rank M at a random family point: at all 4288 jets of 8 slices (7
primes; the E_T slices (23, 26, 11) mod 43, (1, 3, 39) mod 53) and at the orbits of degree <= 2 of 190 line-scan
slices mod 11, 13 (381 jets; 19 orbits on H, one in E_T: (6, 3, 1) mod 11); the referee's own code at 23 rational
orbits of 14 slices (p = 11, 13, 17, 43, 53, 65519, 65521), with (RC) solved and three E_T and seven H jets"""
stage = "10"
primes = "11, 13, 17, 43, 53, 32003, 65497, 65519, 65521, 1000003"
engines = "M40's engine (m63lib.Slice)"
files = ["swarm/M96/e2_cramer.py", "swarm/M96/m96lib.py", "swarm/M96/runs/tally.txt",
         "swarm/M96/runs/e2_full_p43_23_26_11.txt", "swarm/M96/runs/e2_full_p53_1_3_39.txt",
         "swarm/M96/review/ref_identity.py", "swarm/M96/review/ref_identity.txt"]
depends_on = ["388e24d8|M40's engine", "cf2727dc|msolve", "e6534b44|python-flint"]
+++
- The algebraic form of [[ae63ff29|Re-centring mechanism (M40 Theorem 2)]] at h g s != 0: the stage-10 obstruction
  moved to the stage-9 rows is the velocity of (P, u11) modulo what the odd kernel coordinates absorb, and its class
  depends on F1..F4 only. Consequence: [[2755f7f2|Common zeros of F1..F4 on the stage-9 cover lie in E_T (M96)]].
- On s = 0 (h g != 0) the same identity holds with v = q (1, -1), and where Omega_0 != 0 with kappa_311 = 0 and
  kappa_302 = 3 kappa_122, so F4 and F5 drop out: q S (1, -1)^T = L' (F1, F2, F3)^T ([[634ee970|Odd system and Cramer
  rule on the face s = 0 (M101)]]).
- On H off E_T: 17 rational points mod 11, 13 (mu.F = 0, sigma != 0), the first exact points of H off E_T; at the
  new E_T jet (6, 3, 1) mod 11 F4 = 0 (CLAIM; `swarm/M96/result.md` Sec. 2, 4).
- On g = 0 (h s != 0) the same identity holds with v = w (1, -1), w = q + 4hs, by the same proof; F4 stays:
  [[53994033|Cramer rule on the wall g = 0; Z_0 lies in V cup P (M103)]].
- Basis-free form on all three strata: [[684e7444|Stage-10 transfer at invariant stage-9 jets: lambda(o) = S v, image
  ker(Q_9 -> coker C_8) (X52)]]. The identity is lambda(o) = S v for the map lambda: coker A -> coker C induced by R;
  its linear algebra is standard (map induced on cokernels, snake lemma: Stacks 07JW), the jet identities are M96's.
  rank L = dim coker C - dim coker C_8, so where rank C = 26, rank L = 2 iff C_8 (the rows of stages 4-8) is onto
  (observed at 8 orbits, `swarm/X52/review/ref_transfer_rank.txt`; X52 REVIEW verdict 1).
