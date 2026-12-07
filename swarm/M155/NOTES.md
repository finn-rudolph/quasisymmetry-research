STATUS 16:30 | now: M155-a done (sync, handback) | since last: check.py closes X1 (dilations need rho weight 0 in first-exponent charts), X2 (fe branch ends exponent_identity/unit/open), X3/X4 (leading symbols not constants, not shared); referee probes in controls_m155.py; texts corrected (result.md errors 1-3 with M157's reading, alt3 fe stratum/case_split + generator, lemma l.102, FORMAT §3); reruns: 12/12 PASS, controls_m155 67/67, M152 controls 83/83 (work/*.txt); INBOX: none

# M155 notes

## Plan (09:40)
- Checker `check.py` (format "M155/1"; still reads "M152/1"): (a) items 1-3 of M152 REVIEW 2nd addendum;
  (b) chart option `jets: twisted` -- the checker itself builds c_[j], d_[j], u, v, r_j, s_j, eta, ci, di, ti from
  c, d, t with formal denominators (no division by a series with symbolic/zero leading coefficient);
  (c) a first-exponent chart (dual part t^rho) and a step that recomputes k x k minors and checks a stored lift of
  g(rho) plus "no root of g in Q_{>0} minus Z".
- Certificates for row 1, bounded spin R=1, R=2 (w0 free): first exponent + finite test (N=3).
- A fork computes compact closing data for the finite systems from the brief's fin_*.txt (cores 9-11).

## Facts found
- R=2 with w0 FREE: the first-exponent elimination also gives rho(rho-1)(2rho+1) (0.6 s; work/ind_R2w.*).

## Facts found (10:25)
- Square-root spin (q = t^(1/2), Wt = q w -> W): eliminant in (rho, W), R=2: <(W^2-1)(rho-2)(rho-3),
  (rho-3)(5rho-3)(rho-2)^2, (rho-2)(W^2-1)(16W^2-1)(5W^2-1)>; R=4/3: <rho-3, W^2-1>. So W^2 = 1 <-> X75's Z^2 = 4
  (r = 3/5), and the full row set kills X75's r = 3/2 (Z^2 = 1) and the quadratic roots: with the minors of rows
  {R0,R1,C3,W11,Da} only, the factors (4r^2-8r+7), (6r^2-10r+3), (2r-3) of X75's g reappear (gen/sqrt_lift.py).
  W^2 = 1 branch keeps 3/5 even with all 180 minors: semigroup <1, 3/5> there.
- Singular lift over all 188 generators: > 1.5 GB (killed); over the minors of 5-6 rows: seconds.

## Done (09:42)
- `check.py` (format M155/1, reads M152/1): items 1 (genericity Jacobian), 2 (precision cut of exact data at
  K = P - v(Dp) + 1), 3 (D(...) only of coordinates in a coordinate's definitions); `jets: twisted` (checker builds
  c_[j], d_[j], u, v, r_j, s_j, eta; residuals = scale*c^m d^n t^g*B, checked denominator-free); chart kind
  `first_exponent` (DSer = a + p^rho b), steps `minors`, `exponent_identity` (rational-root check).
- Regression: static_M148_prop2, dreg_a5f03b8f_first, static_M146_6.4, curve_ii_alt2 PASS (alt2 132 s).
- Cross-check: checker's twisted-chart equations == brief writer's independent engine, all 44 equations, R=1 and
  R=2 (gen/compare_brief.py).
- cert/alt1_R{1,2}_first_exponent.json PASS (5 KB each, 0.7 s): g = (rho-2)(35rho^2+4), rho(rho-1)(2rho+1),
  lift 2 generators.
## Done (10:50)
- Row 1 complete (all PASS, exact over Q): cert/alt1_R{1,2}_first_exponent, alt1_R{1,2}_finite (fork's closings),
  alt1_R4_3_sqrt_first_exponent (rho-3), alt1_R2_sqrt_first_exponent (W^2=1: <1,3/5>; W^2=1/4: rho-2; else
  (rho-2)(rho-3)rho(rho-1)(4rho^2-8rho+7)(6rho^2-10rho+3), built by hand from two minors, gen/sqrt_res.py),
  alt1_R4_3_sqrt_finite (W0=+-1 split, 3.4 KB closing), alt1_R2_sqrt_finite_W2ne1 (lift 104 KB),
  alt1_R2_sqrt_finite_W0{p,m}1 (r = t^(1/10), exponents in <3,5>: pivots alone give a nonzero constant at r^5).
- controls_m155.py: 22 rule controls + 3 per certificate x 8: 46/46 ok. M152 controls under the new checker:
  11 certificates + perturbations, 35 exploits: as in M152 (work/controls_m152_*.txt).
## Done (10:25)
- clause P made exact: formal jets J_{k,j} = theta^j S_k, D(J_j) = Phi J_{j+1}; formal order = first nonzero
  coefficient (the DSer valuation bound was too low for sqrt spin: all rows 0 = 0). DSer removed.
- lemma_addendum.md (clauses T, P), FORMAT_M155.md, controls_m155.py (22 negative controls + per-cert controls).
- cert/alt1_R4_3_sqrt_first_exponent.json PASS (g = rho - 3, 7 generators, 127 terms).
- M152's 11 certificates: as is PASS, row and certificate perturbations FAIL, as in M152 (work/controls_m152_certs.txt).

## Done (11:05)
- Row 2 (fork, 10:50-11:00): cert/alt3_first_exponent.json (427 KB), cert/alt3_finite.json (316 KB), PASS; type (iii)
  chart t = p^2, x = X/p, l = M/p, w = Wt/p, D(p) = -M/2 (D_shift -1); leading equations reproduce X73's relations and
  residues T = -9, 583/5, -57904/3711; check.py: D_shift (about 10 lines, Ser.cshift); controls P11-P13.

## Dead ends (10:50)
- DSer (a + p^rho b with a valuation bound for the formal order): bound too low for square-root spin, all rows 0 = 0.
  Replaced by exact formal jets (clause P as in lemma_addendum.md).
- Singular lift over all 188 generators of the sqrt first-exponent system (> 1.5 GB); over 20 minors of 6 rows
  (> 1.5 GB); Singular lift of the full g in the W^2 generic branch: 1.1 MB; with rho != 2, 3 hypotheses: 83 MB.
  Working: lift g0 over the two 2x2-minor quotients P1, P2 (57 KB), sqrt_res.py.
- R = 4/3 integral: lift without the W0 = +-1 split: 32 MB of cofactors. Unit pivots with dl-power slopes and no
  strip_units: dl^3306.
- Row 3 (a5f03b8f, X78 regular_center.md) and row 6 (X73 constant_curvature.md) assessed at 10:45: row 3 needs
  quotient symbols s = S/t, coefficient comparison in a transcendental residue X and a valuation argument; row 6 needs
  exponent intervals (u ~ U x^p, p real) and a Frenet-to-canonical dictionary. Not started (time).
