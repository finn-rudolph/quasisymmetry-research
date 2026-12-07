STATUS 09:42 | now: clause P generalization (formal p-order, semigroups) for square-root spin | since last: checker M155/1 (items 1-3, twisted jets, first-exponent chart), alt1 R=1,2 first-exponent certs PASS, M152 alt2 still PASS | next: sqrt-spin first exponent; finite closings (fork)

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
