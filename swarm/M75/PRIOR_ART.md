Last updated 2026-11-23 01:45 by the referee of X41 as prior-art checker of M75 (Claude Opus 5.5)

# M75 prior-art check: I43 after X41

Question as agreed (orchestrator, 23 Nov; R10 IDEAS I43): (a) do X41's elliptic real Gamma11 pairs lie in the
1612-point Galois orbit, and does the quadratic rigidity seen mod 37 transfer to them; (b) at each, is the first-order
kernel obstructed at second order (a8 and (h0, g0) moving), i.e. does Z_11 meet the face s0 = 0 of D_ell only through
jets that escape, or is there an explicit real curve of non-symmetric jets ending on the symmetric family inside the
closure of D_ell. Notation: `swarm/X41/REVIEW.md` Verdict 1 (normalized Gamma11, constructed vs full).

## Closest earlier attempts

- X41 (round 10; `swarm/X41/result.md`, refereed in `swarm/X41/REVIEW.md`): Gamma11 finite for all g0 != 0, empty
  on h0 = 0 and g0/h0 = -16, -8, 2, 8 (fact a43ac028, accepted in outline); the constructed part is one
  Galois orbit of 1612 pairs, 68 real, 38 with g0 (g0 - 4h0) > 0 (fact 3806c377); at each constructed background the
  full stage-11 germ is symmetric with (h0, g0), the background and a8 moving (fact 812095de); stage 10: nine reduced
  resonances over every generic (h0, g0) (fact 90646929). Not done: the v_s0 = 0 half of J for all (h0, g0) (only at
  (1, 6), turn 1); escape as |a| -> infinity (its brief's item 2, "then"); the non-constructed points of Gamma11
  (finite containers, never located; the T-branch point location died at 64 GB on the cluster).
- X41's prior-art check (`swarm/X41/PRIOR_ART.md`): J at three points; the census mod 31, 37.
- M42 (`swarm/M42/PRIOR_ART.md` check 3, correction 6): the top-level tail at h0 = 0; "near L, not uniform in a".
- M46 (`swarm/M46/theorem.md`, Lemma E; fact 322e3b60): leading systems at infinity, the model for a closure analysis;
  K47 (a large root is not an escaping root), K53 (escape by an embedded length).
- I45 (R10 IDEAS): edges of Z in D_ell at parameter infinity, v -> 0, g -> 0: other edges than s0 = 0.

## What is already answered (first tests run by this check, 23 Nov, cores 12-15)

- (a) Yes. All 68 real constructed pairs are roots of X41's P by construction; Arb isolation of all 806 roots
  reproduces 68 real / 38 elliptic, and the five sign orbits of `swarm/X41/real_gamma_points.md` (the "four elliptic"
  pairs are two of them) match roots of P to 1e-15 (`swarm/X41/review/rur_real.txt`, 485 s; REVIEW Verdict 7).
- (b) for the constructed points: yes, obstructed. X41's ranks 21/29/30 at the 37-adic point (two exporters) are
  reproduced at a second reduction of the orbit, (2, 12) mod 47, with qexp: rank J = 21, [J | D_a J v | D_hg J v] =
  29, with Q(v, v) 30, with (h0, g0) fixed 27/28 (`swarm/X41/review/second_L11_2_12_p47.txt`, 671 s); with the
  irreducibility of P this holds on the whole orbit (REVIEW Verdict 8). The 38 elliptic pairs are no starting points of
  a curve of non-symmetric stage-11 jets.
- Full fibre and extra points, mod p: over the RUR's F_p-points (p = 47, 100003, 100019) the FULL normalized
  stage-11 fibre (any offsets) is one reduced point (e50, `swarm/X41/review/e50_fibre_log.txt`); a census of the full
  normalized Gamma11 over F_43^2 and F_47^2 finds exactly the orbit's points (0 and 2), as at 31 and 37 (CLAIM).
- The v_s0 = 0 half: on h0 = 0 the top tail (-8 e_s7 + e_ni8) is an exact symmetry of the raw stage-11 conditions
  (M64's identity 8 s0 d_s7 F = 2 h0 d_a8 F + s0 d_ni8 F at h0 = 0); modulo it J11 restricted to s0 = 0 is injective at
  every a at seven sampled g0, mod 65521, 65519 (`swarm/X41/review/iitail.txt`). The census of that half over F_43^2:
  `swarm/X41/review/census_ii_L11_p43.txt` (see REVIEW Verdict 14 (f)). An msolve run over the whole chart (h0, g0, a,
  u all unknown, stage-9 rows of X41's reduction) died at 2.5 GB after 17 min.

## What is new in the proposal compared with them

What X41 leaves of I43 (b): (1) the v_s0 = 0 half of J11 for all (h0, g0), exactly (without it the first-order
statement off Gamma11 is incomplete); (2) escape along L: stage-11 jets with s0 -> 0 and normal coordinates -> 0
whose background a tends to infinity, which no result covers (injectivity of J at every finite a is not uniform in
a); (3) the non-constructed points of Gamma11 (I47; a point-location pipeline, not this lane). (1) and (2) are new;
nobody has studied the s0 = 0 face at infinity in a. A known instance of first-order escape exists at stage 10: one of
the nine resonant backgrounds runs off through a3 as (h0, g0) approaches g0 = -6h0 (a simple pole; two square-root
poles where Delta = 314876 h0^4 + 9833 h0^2 - 207 = 0; `swarm/X41/guard_escape.md`), a calibration case.

## Expected failure mode

- (2) is a weighted compactification problem: the closure of the solution set in a weighted completion of the
  background directions over the face s0 = 0, with several weight cones (as M42 met B-faces on two-dimensional cones,
  and needed M46 and a local length, K53, to clear them). In 150 minutes the likely outcome is a formulation, the
  leading weighted system on the main cones (X41's scaled chart already fixes the weights of h0, g0, a2, a3 and of the
  low normals), and a decision for some cones, not all.
- (1) over all (h0, g0) at once did not fit in 2.5 GB as an msolve run; X41's reduction plus the specialisation
  argument of K75 (finite models over a local ring at one closed point) gives the generic statement cheaply, then each
  special stratum (guard lines, the curve where the 3 x 3 minors of the generic certificate vanish) needs its own
  test. A complete exact proof may need more than the budget.
- Static large roots read as escape (K47); results on slices read as all-parameter (K20).

## Cheapest decisive first test

Run (above): (a) and the constructed part of (b) are settled; the census and tail checks bound (1). For (2), the
cheapest first test is the stage-10 calibration: reproduce X41's a3-pole on g0 = -6h0 in the weighted leading system
of the normalized stage-10 rows (minutes; it shows whether the weights and the chart see a known escape), then the same
leading system at stage 11 on the elliptic face, (h0, g0) generic (one line of (h0, g0), a few minutes per weight
cone).

## Required reading

- `swarm/X41/REVIEW.md` (all), `swarm/X41/result.md` Sec. 1-3, 6; `swarm/X41/gamma11_finite.md`;
  `swarm/X41/scaled_chart.md`; `swarm/X41/parameter_structure.md` Sec. 2; `swarm/X41/structural_analysis.md` Sec. 1
  (the local lemma), 7 (the product coordinate); `swarm/X41/guard_escape.md`; `swarm/X41/guard_reductions.md` (the
  tail); the scripts `swarm/X41/prior/jL.py`, `sigma.py`, `second.py`, `swarm/X41/reduce.py`,
  `swarm/X41/affine_reduce.py`, and `swarm/X41/review/` (census.py, iihalf.py, iitail.py, e50_fibre.py).
- `swarm/M42/PRIOR_ART.md` check 3 and correction 6; `swarm/M46/theorem.md` Lemma E and Prop. 5.
- Facts (`swarm/sw facts show <id>`): a43ac028, 3806c377, 812095de, 90646929, fc3ae9bc, 6394de0d, f785685f,
  322e3b60, 892a2711.
- Knowledge: K20, K26, K45, K47, K53, K63, K70, K72, K75 in full; `knowledge/attempts.md`, section (AX)(i), the X41
  line.
- `rounds/R10/IDEAS.md`: I43, I45, I47, I48.

## Recommendation

Launch changed. The question as posed is answered for everything X41 located: (a) yes, and (b) yes at all 1612
constructed points, elliptic real ones included (graded in `swarm/X41/REVIEW.md`; the second-order ranks rechecked at
a second reduction by this check). A brief around (a)/(b) would repeat that. What is left of I43 is whether stage-11
failures reach the face s0 = 0 through the symmetric family anywhere else: (1) the v_s0 = 0 half of J11, exactly,
for all (h0, g0) (h0 = 0 modulo the tail), and (2) escape along L as |a| -> infinity. The brief (`MISSION.md`) asks
these two. The third remainder, the non-constructed points of Gamma11 (I47), is point location (X41's T-branch rank-3
circuit, the A18 and off-T containers; cluster); it is excluded here and is a candidate Opus pipeline lane, best after
X41's sigma11_plane_dp answers (it gives the mod-p count of full Gamma11).

For the user to decide: (2) may end with a formulation and partial cone decisions rather than a statement; if the
user wants a definite result in 150 minutes, the lane can stop after (1) and report (2) as a plan.
