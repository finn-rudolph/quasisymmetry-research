Last updated 2026-11-18 23:50 by M40 (Claude Fable 5.2)

# M40 notes: the re-centring mechanism behind (AX)(i) and (ii-a)

Status: working (23:50). Engine, slice tests, line g0 = 6 (chart B decided, chart A by census), theorem.md done; plane censuses running; real question next. Started 21:37. Read rules, brief, PRIOR_ART, panel, M32 `theorem.md` Sec. 4, M37 Lemma H / Prop. T, the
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
- 22:50 `m40_red.reduce_ff`: fraction-free elimination on a chart (unit and parameter pivots, guards recorded and
  divided out).
- 23:10 E_q on the line g0 = 6 (`t7_Eq.py`, runs/t7_0_6_1_0_p32003.json; CLAIM mod 32003): chart B (s = 0, q = 0,
  e3_2 != 0; there u_y'' = -(16h + g) e3_2 / 3) with h0 = tt symbolic reduces to 4 equations in (e3_2, e4_3, e4_4, tt),
  guards tt (tt - 15/2)(tt - 2)(tt + 3/2); the solution set is 336 points (tt, jet) in ONE Galois orbit; the
  polynomial of tt is irreducible of degree 336. So (R_B) FAILS at stage 9 at 336 values of h0 on this line (none in
  F_32003, none in F_101), and E_q is a curve in the (h, g)-plane.
- 23:20 `m40_ext10.py`, `t8_ext10.py`: pointwise stage-10 test at a stage-9 point (the 12 even stage-10 conditions
  are affine in 5 free + 7 level-9 coordinates; rank A = 7, rank [A|b] = 8 = no extension). (1,6,1): none of 535
  points extends; (1,6,0): none of 338. `t9_Eq_ext10.py`: at the generic point of the 336-point orbit of E_q the jet
  does NOT extend to stage 10 (rank 7 against 8). So chart B is empty at stage 10 on the whole line g0 = 6 off the
  four guard values: the K7 pattern (stage 9 fails at isolated parameters, stage 10 holds). CLAIM mod 32003.
- 23:40 `theorem.md` written (Lemma 1, Theorem 2, (R), Theorem 3, case table, heuristic count).
- 23:45 Background (single thread each): census of (R) on the plane s = 0, all (h, g) in F_53^2
  (runs/census_planeIIa_p53.*) and on the plane h = 1, all (g, s) in F_53^2 (runs/census_planeI_h1_p53.*). Restart
  with the same command lines (points already in the .jsonl are skipped); report with `census_report.py FILE`.

## Dead ends

- Chart B on the line with constant pivots only: 14 equations in 14 unknowns + tt; msolve 1.9 GB after 250 s, killed.
- Kernel form of (R_A) at the slice (1,6,0) (`t10_kerform.py`: invariant equations unreduced + C w + c_P - c_u = 0 +
  zz q = 1; 57 polynomials, 61 variables, degree <= 4): msolve SIGSEGV after 53 s at 2.1 GB. With M32's `--ker` (> 2 GB)
  this closes determinant-free Groebner forms of (R_A); the pointwise form (m40_slice.py) is the usable one. So a
  whole-line decision of chart A needs symbolic stage 10 or E_det as a finite set, neither available locally.

## Next steps

1. Real question: float engine (vj Stage with p = None, kernel bases lifted to Q), real invariant stage-9 jets at
   (1, 6, 1), sign of det M along real parameter paths, any zero confirmed.
2. Slices at two primes on the special planes ((ii-a): g = h, g = 3h, h = 0, 8h + g = 0; (i): h = s, 4h + 5g = 0,
   g = 2h, 2h + s = 0); second prime for the line results (65521).
3. Read the census files (census_report.py); at every point that fails (R): stage 10 by t8_ext10.py.
4. result.md; fix in theorem.md the sentence on "9 of the 12 invariant stage-10 conditions" (own count from K28).
