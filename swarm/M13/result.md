# M13 result: the QA floor against the radius (numerical, float64, CLAIM level)

Question (open item 3, continues M5): exact vacuum fields near the DESC precise-QA vacuum field reach a Boozer
breaking of ~1e-7 in rho <= .3 and then stall (M5). Is that floor a near-axis (Garren-Boozer) obstruction, i.e.
F ~ rho_max^k, or a feature of the basin, the representation or the optimiser?

Answer: a near-axis obstruction, in the basin of the precise-QA field: FOURTH order for rho_max >= .075, plus a
small THIRD-order (Garren-Boozer) term in the m = 1 harmonic that takes over below rho ~ .03. The optima for
different rho_max are rescaled copies of each other: at matched x = rho/rho_max the harmonics m = 0, 2, 4 scale as
rho_max^(3.8..4.2) over the whole range .3 -> .0375; m = 1 scales as rho_max^(3.8..4.1) from .15 to .075 and as
rho_max^(2.9..3.1) at every x from .075 to .0375. The floor falls ~2300x from rho_max = .3 to .0375; it is not set
by the representation (K 200 -> 400 lowers it 4-11%).

## Method
- Fields: B = G grad(phi) + grad(chi), chi from point sources outside the DESC boundary (L1 `vac.py`): exactly
  curl- and divergence-free, stellarator symmetric. K = 200 (or 400) orthonormal source modes.
- Objective (M5 `boz3.py`): rms of the non-symmetric part of |B| along 6 field lines started at distances
  rho_i Delta from the ACTUAL magnetic axis (rho_i = rho_max i/6, Delta = outboard axis-boundary distance at
  phi = 0), Boozer time phi_B = Phi/G, symmetric harmonics m iota (m <= 8) fitted with iota per line; LM with
  the exact tangent-linear Jacobian incl. axis motion. "Total" F = sqrt(sum over the 6 lines of (rms/B00)^2).
- Warm-start continuation in rho_max from M5's rho <= .3 optimum B2 (`B2_end.npz`): .3 -> .15 -> .075 -> .0375.
  Each run to a stall (lin-floor ratio ~.7, < 1% over the last 3-4 iterations).
- Validation (`spec3.py`): signed Boozer cosine amplitudes on 7-18 INDEPENDENT axis-relative lines (interleaved and
  outside), 40-60 transits, NSTEP 2x the optimisation (sine parts <= 4e-12, as stellarator symmetry requires).

## Floors (K = 200; total over the 6 optimisation lines; per-line values in NOTES.md)
| rho_max | run (file) | NSTEP | its | F (optimiser) | validated rms per line (inside / at rho_max) |
|---|---|---|---|---|---|
| .3    | M5 B2 (`B2_end.npz`)        | 128 | 80 | 2.47e-7 | 0.84-1.3e-7 / 2.4e-7 (`spec_B2b.jsonl`) |
| .15   | W15+W15b (`W15b_end.npz`)   | 192 | 8  | 1.854e-8 | 5.8e-9-1.0e-8 / 1.7e-8 (`spec_W15b.jsonl`) |
| .075  | W075 (`W075_end.npz`)       | 256 | 27 | 1.262e-9 | 5.6e-10-9.0e-10 / 1.34e-9 (`spec_W075end.jsonl`) |
| .0375 | W0375 (`W0375_end.npz`)     | 512 | 39 | 1.054e-10 | 4.3-5.8e-11 / 9.4e-11 (`spec_W0375end.jsonl`, NSTEP 1024) |
K = 400 continuations: .3: 2.47e-7 -> 2.37e-7 (M5), .075: 1.262e-9 -> 1.121e-9 (`bz3_QA_W075K4.txt`); their
linear-model floors are 5x lower, the nonlinear steps are blocked by curvature (M5's local-minimum test at .3).

Exponents of the total: 3.74 (.3 -> .15), 3.88 (.15 -> .075), 3.58 (.075 -> .0375). Exponents of the m >= 1 part at matched x
(`mscale.py`): B2 -> W15b 3.79-4.09 (x = .25-1), 3.96-4.41 (x = 1.17-1.67, outside); W15b -> W075 3.83-4.13
(x = .08-1), 3.93-4.25 (x = 1.17-2). Per m (W15b -> W075): m1 3.8-4.1, m2 3.8-4.0, m3 4.0-4.2, m4 3.7-4.2,
m5 4.0. The stall profiles over the 6 lines have the same shape at every rho_max (normalised: B2 .33 .24 .29
.38 .36 .69, W15b .31 .22 .29 .41 .38 .68). The residual's edge content is always (4,4), (4,2) (m = 4 starts at
order rho^4 and cannot be compensated by lower orders); m = 3 is never among the top modes.
W075 -> W0375 (validated at 2x NSTEP each): m0 3.9-4.1, m2 3.9-4.2, m4 3.8-4.0, m5 4.4-4.5, but m1 2.9-3.1 at
every x up to 1.33 (same m=1 profile shape, amplitude ratio exactly 8): a third-order m = 1 term, compensated by
rho^1 content; the signed modes match one to one, e.g. (1,-2) W075 +1.3e-10/+1.7e-10/-2.5e-10 vs 8 x W0375
+1.2e-10/+1.5e-10/-2.3e-10 at x = .25/.583/1, (1,3) and (1,2) likewise), with edge amplitude ~4e-11 at
rho = .0375 (c3 ~ 8e-7 rho^3) against the fourth-order content
(m0, m2, m4 ~5e-11 there: c4 ~ 2.5-4e-5 rho^4). Crossover rho* = c3/c4 ~ .03.

## Caveats
- One basin: every optimum descends from precise QA through L1/M5's path (~1.05% field change). A clean start
  at rho_max = .15 from the precise-QA field (`bz3_QA_C15.txt`) drops 1.5e-4 -> 1.8e-6 in one step, then crawls
  (2.9e-7 after 80 iterations, 0.5%/step, still in active descent at 0.35% field change): not converged, so it
  neither confirms nor contradicts basin independence.
- Stall levels are uncertain by ~10-20% (W075 fell 22% between it 4 and its stall at it 26); the per-m exponents
  at matched x are more robust than the totals.
- Integration error: the RK4 error of the traced |B| is an ORDER-0 (on-axis, m = 0) bias, ~4e-10 in (0,1) at
  NSTEP 256 (measured: W075_end at 256 vs 512), ~h^4. Each optimiser cancels it with true m = 0 content, which
  then shows up in validation at higher NSTEP; it is why m = 0 scales with a lower exponent (3.1-4.0) and the
  totals with 3.7-3.9. The m >= 1 content is unaffected.
- Float64 only; nothing here is an exact solution.

## QH (partial, not converged)
M5's H1 field (rho <= .5) holds on 7 independent lines: rms <= 2.1e-5 for rho <= .45 (precise-QH vacuum field
2-4e-4), with removable m = 0/1 content near the axis. Warm starts from it: rho_max .125 (7 its) 4.7e-7, rho_max
.0625 (3 its) 5.9e-8 (totals; ratio 7.95), both still descending. The rho_max .125 optimum (validated,
`spec_QW125.jsonl`) carries m = 1 and, at the edge, m = 3 content (~1.5e-4 rho^3): odd orders, i.e. a third-order
(Garren-Boozer) breaking about 200x larger per rho^3 than QA's. Tentative: QH stalls were not reached.

## Reading
The floor is a near-axis (Garren-Boozer type) obstruction, not a representation or optimiser floor: quasisymmetry
is reached through second order, the third-order breaking survives only in m = 1 and only at a small level
(~8e-7 rho^3), and the fourth-order breaking (~3e-5 rho^4, m = 0, 2, 4) dominates the floor for rho_max >= .05.
So F(rho_max) ~ rho_max^4 in the range that matters for finite volumes and ~rho_max^3 asymptotically. This fits
the near-axis results of P2 / M3 / M10 qualitatively (fourth order obstructed; third order nearly, here not
exactly, solvable). It is one basin (precise QA, ~1% field change); other basins may have smaller c3 or c4.
