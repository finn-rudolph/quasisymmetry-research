+++
id = "b400eeac"
title = "Transverse divisors give ordinary Puiseux ends: polar divisors of a level-5 closure are invariant (X75)"
kind = "lemma"
group = "(T) tree"
tags = ["N", "vacuum", "near-axis"]
status = "proved"
part_of = "29f45d4d|Restrictions on a transcendental level-5 closure (X75, X78)"
updated = "2026-12-11 by the graph merge of round 20 (Claude Opus 5.5)"
statement = """
Fix complex constants. Let S be an irreducible D-invariant subvariety of the guarded chart K Kb Q Qb w_0 != 0 with D
not identically 0 on S, on which the rows of levels <= 5 hold in C(S) and k = K Kb is not constant. Then every prime
divisor of S over k = infinity, on a smooth proper model on which k is a morphism, is invariant for the saturated
foliation of D. So the closure of a moving level-5 orbit has no transverse divisor over k = infinity."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
"Transverse divisors give ordinary Puiseux ends" (orbit_closure.md, last section): ACCEPTED ... Grade. The reduction:
ACCEPTED, for prime divisors over k = infinity, at all constants (so h_F != 0 as X84 needs, and h_F = 0 too) (X75
REVIEW, addendum 2026-12-05)"""
verdict_refs = ["swarm/X75/REVIEW.md#Addendum 2026-12-05"]
note = """
A proof check (the review grades it proved | ACCEPTED); level exact because its inputs are exact. On a transverse
divisor a general leaf is a holomorphic disc on which every function is a convergent Puiseux series in k^(-1/N) and
D = l k d/dk, l not identically 0: the setting of M137's pole classification (the pole part of [[58f63063|Level 5:
zeros and poles of the curvature on an algebraic non-Killing orbit (X73)]]), whose exclusions of alternatives 1-3 are
local ([[c398917b|(R5) for algebraic orbits (X75)]]; arclength.md without its last paragraph). A transverse divisor
over k = 0 gives only the zero restrictions of [[58f63063|Level 5: zeros and poles of the curvature on an algebraic
non-Killing orbit (X73)]] (C). Precision for the formal version in (d) of the whole: a curve of stationary states inside
S along which k varies is invariant with D = 0 on it and escapes the argument."""
files = ["swarm/X75/orbit_closure.md (last section)", "swarm/X75/arclength.md"]
depends_on = [
  "58f63063|Level 5: zeros and poles of the curvature on an algebraic non-Killing orbit (X73)",
  "c398917b|(R5) for algebraic orbits (X75)",
]

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Theorem B_N, the form (N) uses (§6). Statement. delta != 0, h_F arbitrary. S is as in Lemma T, and nu is a place of
F' extending nu_0. Then nu l >= 0 or nu Dx <= nu l. ... The composition T -> L, L' -> cell (ii) -> A -> I -> "2X^2 =
h_F with X transcendental" is correct. Every link is ACCEPTED except item 5. ... delta != 0 enters only through cell
(ii); h_F != 0 is not used (M176 REVIEW, verdict 6); Theorem B_N (§7). Statement. M176 REVIEW §1 item 5, "cell (ii)
for germs" at delta != 0 and K algebraically closed, is item 1 above. Grade: ACCEPTED. M176's germ (Lemma L over
kappa-bar, ord psi(t) = nu(t) > 0, psi(x) bounded with transcendental residue, ord psi(l) < 0) satisfies item 1's
hypotheses. ... All other links are ACCEPTED (T, L, A, I). So Theorem B_N is ACCEPTED, at delta != 0 and every h_F
(X116 REVIEW, verdict 7)"""
verdict_refs = ["swarm/M176/REVIEW.md#6. Theorem B_N", "swarm/M176/REVIEW.md#Relation to the graph",
                "swarm/X116/REVIEW.md#7. Theorem B_N", "swarm/X116/REVIEW.md#Relation to the graph"]
covers = """
the place form (N) uses, on X88's chart at delta != 0 and every h_F: S irreducible, D-invariant, R_0..R_3 in I(S), D
!= 0 on S, dim S = 2 with t and x = a + delta t/2 algebraically independent; every place nu of a finite extension of
C(S) extending the t-adic valuation of C(t, x) has nu(l) >= 0 or nu(Dx) <= nu(l): entry II of [[0e11e0c0|No invariant
surface at h_F != 0 (X84)]] (i) does not occur"""
note = """
M176 Theorem B_N (`swarm/M176/b400eeac_place.md` §6). Proof: by Lemma T a place with nu(l) < nu(Dx) is transversal;
the formal leaf (clause L) gives a germ over an algebraic closure of the residue field; on it x is bounded and nu(l)
< 0, so the germ is in cell (ii) on germs (X116's field-only proof, M176's item 5); Lemma A gives the canonical chart
and Lemma I 2 x_0^2 = h_F, while x_0 = X is transcendental: a contradiction. No model, foliation, holomorphic disc or
completion. Theorem B in general (all places, every dimension; the place form of the whole statement) is CLAIM (M176
REVIEW verdict 7): the germ forms of alternatives 1 and 3 are not examined. Level exact: Lemmas A, I and cell (ii)
on germs are computations (29da3975)."""
files = ["swarm/M176/b400eeac_place.md (§§2-6)", "swarm/M176/REVIEW.md", "swarm/X116/result.md (§7)",
         "swarm/X116/REVIEW.md"]
depends_on = [
  "4900edb6|The place lemma, clause L (the formal leaf) and Lemma T (the exact shift at a (t, x)-place) (M176)",
  "29da3975|Type-(ii) poles on formal germs: cell (ii), the chart normal form, 2 x_0^2 = h_F (M176 Lemmas A, I)",
  "b3997828|The place lemma: weighted leading forms at a place of a differential function field (M152, M155)",
]
+++
Input of [[0e11e0c0|No invariant surface at h_F != 0 (X84)]] (the strictly dominant Dt/t case).
- Lean: `QS.NoTransversalTX` is Theorem B_N with the guard of M176 REVIEW §2 item 3 (register); proved in Lean at
  commit ab192fe (X127 REVIEW, evidence line: `QS.GermTypeIIFirst`, `QS.NoTransversalTX`, check passed), with
  `QS.GermCellII` proved in Lean from X116's proof.
