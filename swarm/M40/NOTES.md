Last updated 2026-11-18 22:52 by M40 (Claude Fable 5.2)

# M40 notes: the re-centring mechanism behind (AX)(i) and (ii-a)

Status: working (22:52). Engine and slice tests done; line and census running; theorem.md not yet written. Started 21:37. Read rules, brief, PRIOR_ART, panel, M32 `theorem.md` Sec. 4, M37 Lemma H / Prop. T, the
exporters (`swarm/M32/gx7_export_sym.py`, `gx10_lin.py`, `swarm/M37/gb1_export_base.py`), M31 `slices.py` / `qexp.py`.

## Plan (order of work)

1. Own exporter `m40_export.py` (copy of M32's gx7 with (T, u12, u21) affine in one line parameter `tt`, exports
   q = d_xx u_z(0), u_y''(0), d_xz u_x(0)); reduction script `m40_red.py` (invariant system, M = [C | c_P | c_u],
   det M or minors, Singular/msolve files). Reproduce the checker's slices (1, 6, 0), (2, -4, 0).
2. K40 leg: eliminant of nr2 over the 338 non-symmetric stage-9 points in M31's `slices.py` against q/2 in gx7.
3. Line g0 = 6, s0 = 0, h0 = tt: (a) sat(inv + q, Lsym); (b) E_det on the line.
4. `theorem.md`: unified statement (velocity of (Re z, Im z') at the crossing is g (s, q - (g - 4h) s)); reduced
   statement (R) as an implication; case table (K33).
5. Slices at two primes incl. special planes; sizes with symbolic parameters.
6. Real question: det M at the 55 real points of (1, 6, 1), real paths.
7. Pitchfork picture (time-boxed 2 h).

## Facts fixed while reading (for theorem.md)

- Re-centring vector at an invariant jet over (h, g, s): odd, second-jet part (dP, du11) = (q + 4hs, -q + (g - 4h)s),
  q = d_xx u_z(0) (Astra; checker confirmed mod 32003). Derivation: d_x (S B)_x = 0 at 0 gives d_xz u_x = -q - 2hs;
  d/dl (n.S n) = d_z S_xx + 2 tau s2, tau = g/2 - h.
- In M37's coordinates (Re z, Im z') = (P + s1, 2 y s1), y = -g/2: velocity along the axis at the crossing is
  g (s, q - (g - 4h) s): zero iff s = 0 and q = 0 (g != 0). So (i) and the nr2 half of (ii-a) are the two components.
- The ni2 half of (ii-a) is a stage-9 statement (R1): s = 0, q = 0 => u_y''(0) = 0.
- Dimension count (heuristic): det M = 0 on V_9^ns is one condition (curve in the (h, g)-plane for (ii-a), surface for
  (i)); the prescribed-velocity test (Prop. T: v in pi(ker M)) is two conditions (points for (ii-a), a curve for (i)).

## Done

- 22:05 `m40_engine.py`: model of the invariant stage-9 jets and of the linearised odd system (first order in the odd
  directions, exact mod p, second jet affine in named parameters). Validated at random points against M16's residual
  and Jacobian (`Model.validate`). 0.2 s per slice after 7 s of set-up. q = -2 e3_3 - 4s, u_y'' = 2 e3_1,
  d_xz u_x = 2 e3_3 + 2s (so d_xz u_x + q = -2hs at h = 1: Astra's identity).
- 22:15 `m40_point.py`, `m40_slice.py`: pointwise test of (R): msolve parametrisation of the invariant points, then at
  every Galois orbit (generic point in F_p[theta]/phi) rank C, rank M, dim pi(ker M), and whether the prescribed
  velocity v = (q + 4hs, -q + (g - 4h)s) lies in pi(ker M). 1.5-2 s per slice. CLAIM mod 32003: (1,6,1) 535 points,
  (1,-2,3/2) 536, (1,6,0) and (2,-4,0): chart A (q != 0) 338 points, chart B (q = 0, u_y'' != 0) empty; rank M = 28
  = rank C + 2 at every point (transversally rigid); PASS. Reproduces M32 and the checker without any determinant.
- 22:20 K40 leg (`t4_k40.py`): at (1, 6, 0) mod 32003 the univariate polynomial of nr2 over the 338 non-symmetric
  stage-9 points of M31's engine (Singular, text from M31's writer) equals the product of (X - q/2) over this
  engine's 338 points (squarefree parts equal, degree 338; control with q -> -q fails). So nr2 = q/2. exact mod p.
- 22:25 `x1_velocity_check.py` (sympy, exact, general 3-jet with second jet of symmetric type): P'(0) = q + 4hs,
  s1'(0) = -q + (g - 4h)s, d_xz u_x = -q - 2hs, tau = g/2 - h, kappa' = 0, |B|' = 0. ALL OK.
- 22:30 Census on the line g0 = 6, s0 = 0 over all h0 in F_101 (`m40_census.py`, `census_report.py`, 141 s):
  338 points on 90 slices (337 at h0 = 6 [g = h] and 6 other values, 331 at h0 = 2 [g = 3h], 332, 335 once; none at
  h0 = 0); chart B empty everywhere; RANK DROPS at h0 = 62 and h0 = 82: one F_101-rational jet each with rank C = 26,
  rank M = 27 (dim pi(ker M) = 1), and v NOT in pi(ker M). So det M = 0 does occur on non-symmetric invariant jets
  (E_det is not empty on the line), and there the prescribed-velocity test still excludes the extension. No slice
  fails (R). CLAIM (one small prime).
- 22:50 `m40_red.reduce_ff`: fraction-free elimination on a chart (unit and parameter pivots, guards recorded).
  Chart B on the line g0 = 6 with h0 = tt symbolic: 7 equations in 6 unknowns + tt, guards tt and three more
  (run in progress; `t6_chartB.py`). With constant pivots only: 14 equations in 14 unknowns, msolve > 1.9 GB (dead).

## Dead ends

(none yet)

## Next steps

Step 1 of the plan.
