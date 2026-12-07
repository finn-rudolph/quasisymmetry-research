STATUS 10:50 | now: transcripts, coverage table, result.md; then row 3 (a5f03b8f cubic) if time | since last: ROW 1 COMPLETE: 10 certificates PASS (bounded spin R=1,2: first exponent + finite; sqrt spin R=4/3: first exponent + finite; R=2: first exponent with splits W^2=1 / 4W^2=1, finite for W^2!=1 and for W^2=1 in r=t^(1/10), W0=+-1); controls_m155 46/46 ok; M152 11 certs + 35 exploits as before | next: result.md, sync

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
