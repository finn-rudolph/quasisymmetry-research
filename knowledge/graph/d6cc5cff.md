+++
id = "d6cc5cff"
title = "F5 at the wall g = 0 of E_T(R): residue 2240 h s rho C on class 2, F5(y0) + 2240 h s rho c' on class 1 (M99)"
kind = "side result"
group = "Q2 E_T"
tags = ["AX", "real", "num"]
status = "open"
updated = "2026-11-27 16:07 by the referee of X51 (Claude Opus 5.5)"
statement = """
Along the half-arcs of E_T(R) into the wall g = 0 ([[b5b9aa4b|E_T(R) at the wall g = 0: two kinds of ends (M94)]]),
in M40's stage-9 model, with M63's F5 = 2240 h s l5o - Omega [x^3 z^3] = F5_0(y_lo; g) + L5(y_lo; g) . y_hi and the
chain vector k(g) = k0 - (30 g / kappa_6) k1 + 3 h g e8_3 ([[68342c39|Shear chain of M40's stage-9 model at g = 0
(M94)]]): (a) L5(y_lo; 0) . k0 = 0; (b) as g -> 0, (1/g) d_k(g) [row] of Phi_6 tends to 0 on every z-type row except
x^5 z (which no l_i reads) and x^3 y^2 z, where it tends to rho; so (1/g) L_i . k(g) -> 0 for i <= 4 and
(1/g) L5 . k(g) -> 2240 h s rho; (c) on the ends where the jet's pole has order 2 (class 2), lim g F5 = 2240 h s rho C
with C = lim g^2 e7_1; (d) on the ends at real (AX0) stage-9 jets y0 (class 1), F5 -> F5(y0) + 2240 h s rho c' with
c' = lim g e7_1, and F_i -> F_i(y0) for i <= 4."""

[[evidence]]
level = "numerical"
grade = "CLAIM"
verdict = """
k0 is invisible to F5 at g = 0 ... Numerical (to about 1e-70), ACCEPTED as numerical; as an identity in (y_lo; h, s)
it is CLAIM (verdict 1); the first-order footprint of the chain is one read row ... Numerical, ACCEPTED as numerical
(verdict 2); the residue formula, class 2 ... Accepted in outline as a derivation ...; numerical as a measurement
(verdict 3); class 1 ... Numerical, ACCEPTED as numerical (verdict 4) (M99 REVIEW)"""
verdict_refs = ["swarm/M99/REVIEW.md#1-4"]
covers = """
(a), (b) at every point of eight half-arcs (M99: 75293-, 63876-, 24712+, 38791+, 52560-, 50437+, 29225+; 36387- for
(a)) and at random low jets; (c) at four class-2 ends (M99) and, extrapolated to g = 0, at 75293- and 24712+ (the
referee); (d) at 52560- and 50437+ with the (AX0) jet followed to the end (the referee)"""
stage = "10 (functionals) on stage-9 jets"
engines = """
M94's tracker, lift and jetF.Jet9 (arb midpoints, 300 bits) for both routes; M99: least-squares kernel vector and the
15th condition delta; the referee: the exact k(g) of M94's ref_kg.py, C read off the arc, extrapolation to g = 0"""
note = """
Agreement: (c) 3e-11 and 4e-7 after extrapolation (5e-5..3e-3 at the smallest |g|, M99); (d) 1.8e-5 and 3.8e-6.
In M99's normalisation of the 15th (AX0) condition (lambda15 . w2 = 1) C = -delta, so Res F5 = -2240 h s rho delta.
rho != 0 at all ends measured; closed form rho = 3600 P5 / kappa_6 (M97, the next entry). Class 3 (36387-, pole 3) is
not covered: the low jet diverges there.
(c) follows from (a) and Proposition P once C exists (verdict 3, accepted in outline as a derivation)."""
files = ["swarm/M99/PRIOR_ART.md (Sec. 2, 3)", "swarm/M99/prior/res5.py", "swarm/M99/prior/res5_75293_minus.txt",
         "swarm/M99/prior/res5_24712_plus.txt", "swarm/M99/prior/res5_52560_minus.txt",
         "swarm/M99/review/ref99_res.py", "swarm/M99/review/ref99_res_75293_minus.txt",
         "swarm/M99/review/ref99_res_24712_plus.txt", "swarm/M99/review/ref99_res_52560_minus.txt",
         "swarm/M99/review/ref99_res_50437_plus.txt", "swarm/M99/review/ref99_reruns.txt"]
depends_on = ["68342c39|Shear chain of M40's stage-9 model at g = 0 (M94)",
              "ec538089|Escape of the stage-9 jet at the wall g = 0, (N) automatic on h s kappa_6 != 0 (M94, X52)",
              "f306189d|Stage-10 obstruction at invariant crossing jets: five functionals (M63)",
              "388e24d8|M40's engine", "e6534b44|python-flint"]

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
U35 as an identity: CLAIM (exact mod 65521 and 65519 with the same small integer coefficients; ... re-derived at
65497 ...) (M97 REVIEW, verdict 5)"""
verdict_refs = ["swarm/M97/REVIEW.md#5"]
covers = """
(a) and (b) on the stage-9 variety for every bounded low jet with kappa_6 != 0, as identities mod p, with
rho = 3600 P5 / kappa_6 at g = 0; with Proposition P they give (c) and (d) as formulas (C, c' not shown to exist)"""
stage = "10 rows on the stage-9 cover"
primes = "65521, 65519; 65497 at five random points"
engines = "M40's engine (M97's u35.py, u35b.py; the referee's ref_u35.py)"
note = "rho = 15.039 at the certified (AX0) jet of 52560- against M99's 15.019 at the arc's last point (K91's h-drift)."
files = ["swarm/M97/result.md (Sec. 3)", "swarm/M97/runs/u35_65521.txt", "swarm/M97/review/ref_u35_65497.txt",
         "swarm/M97/runs/ax0_qcheck.txt"]
depends_on = [
  "13108f34|The shear chain on the stage-10 rows: O(g^2) on the rows of F1..F4, 3600 g P5 on x^3 y^2 z (M97)",
  "ec538089|Escape of the stage-9 jet at the wall g = 0, (N) automatic on h s kappa_6 != 0 (M94, X52)"]
+++
- Reading: the pole of F5 is simple because k0 is invisible to all five l_i at g = 0 (it moves only SB's row x^5 z);
  only F5 sees the wall at leading order, through the one row x^3 y^2 z. So F5 measures the escape speed g e7_1, and
  near a class-1 end F5 = 0 fixes c' = -F5(y0)/(2240 h s rho): stage 10 at the wall is Z_0 (F1..F4 on (AX0)'s stage-9
  jets, `rounds/R11/IDEAS.md` I82) where rho != 0: [[bb37a100|Z_0 excludes near-failures of (i) at the wall g = 0 on
  h s kappa_6 P5 != 0, without (N) (M94, M97)]] (Proposition P's hypotheses hold where h s kappa_6 != 0).
  {rho = 0} and class 3 are the exceptional sets of that reduction.
- Why the first-order footprint is one row: [[13108f34|The shear chain on the stage-10 rows: O(g^2) on the rows of
  F1..F4, 3600 g P5 on x^3 y^2 z (M97)]] (exact mod p). Pitfall met here: compare an arc's
  limit with the (AX0) jet at the end, not at the last point's h (K91; `swarm/M99/REVIEW.md` Errors 1-2).
