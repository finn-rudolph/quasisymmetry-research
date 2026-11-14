# M2 result: the chart (p, b = |B|^2, e = |grad p|^2) at X-degree 8 and 9

Setting and hypotheses: QS-MHS in the one-system form with C(p) != 0 (the J.B = 0 class is not pursued), at a point
where the chart coordinates are independent: (p, b, e) with u.grad e != 0 ("e-chart", L5's chart; every jet in it is
non-symmetric at first order), or (p, b, s) with u = d_s ("s-gauge", contains the symmetric solutions; non-symmetric
at first order means e_s(0) = u.grad|grad p|^2 != 0). Equations, unknowns and jet degrees as in
`swarm/L5/chart_system.md` (X to degree N; beta, C, D to N-1; R1, R2 to degree N-1; R3 to N-2). In the s-gauge the
residual gauge s -> s + g(p, b) is fixed by X_z(p, b, 0) = 0 (`m2lib.sfix_chart`). Z_N = real solutions of the
system truncated at X-degree N. Evidence levels are stated per item.

## 1. Exact elimination of the high levels (proved, elementary; checked numerically)
Give each unknown its level (X-degree; beta, C, D: degree + 1) and each equation its level (R1, R2 at degree d:
d + 1; R3 at degree d: d + 2). Every monomial term of an equation of level L is a product of coefficients whose
levels satisfy sum (level - 1) <= L - 1 (products of first and second derivatives of X and of the series inverses of
Delta, beta, G_ee, whose degree-k coefficients are polynomial in coefficients of degree <= k). Hence for N <= 2 K0
the stage-N system is affine in the coefficients of level > K0: two of them would land at level >= 2 K0 + 1.
(Checked: second differences 1e-13.) So, for a fixed K0-jet yL,
    yL extends to a point of Z_N  <=>  F_low(yL) = 0 and h(yL) in range M(yL),
an exact linear-algebra statement. The conditions on the K0-jet are the left kernel of M applied to h; the left kernel
contains the closure identity d_e R3pb - d_b R3pe + d_p R3be = (multiple of R3be) at degrees K0-2 .. N-3, whose
conditions vanish identically on Z_K0; the rest are the genuine conditions. An LM stall is replaced by this test.

## 2. Existence at X-degree 8 and 9 (numerical, verified in mpmath)
Solver (L5's stalls were solver failures): homotopy F_H(y) = (1 - tau) F_H(y0) from the padded lower-degree solution,
corrector = Newton for the genuine conditions on Z_K0 with the step restricted to the genuine number of singular
directions (`m2lib.manifold_newton`; plain LM follows spurious O(|r_H|) directions of the Kaufman Jacobian and drifts
to infinity, which is what L5 and the first VarPro runs saw).
- e-chart, L5's slice C(0) = 0.7, |X_e(0)| = 1 (u.grad e = 1.22, beta(0) = 2.7), N = 8: from L5's N=7 solution,
  tau = 0 -> 1 in 20 s; polished |F| = 1e-11, Jacobian rank 436 = net count (regular), s_min 1.7e-5.
  mpmath (50 digits, `mpcheck.py`): |F| 8e-12 -> 8e-20 -> 4e-30 -> 5e-40 -> 1e-46; total displacement 6.1e-10, so
  an exact solution of the truncated N = 8 system lies within 6.1e-10. File `pol_e8_N8.npy`.
- s-gauge, C(0) = 0.7, |u(0)| = 1, e_s(0) = 1, N = 8 and N = 9: N = 8 by projected Newton (6 steps, quadratic),
  N = 9 by the homotopy; N = 9 polished |F| 1.6e-11, rank 607 = net + 1 (the e_s row), s_min 5.5e-6; mpmath:
  |F| 2e-11 -> 1e-19 -> 2e-28 -> 5e-37 -> 9e-46, displacement 1e-9. Files `ts_t8a_N8.npy`, `pol_s9_N9.npy`.
- Cross-check of the two codes: the coordinate change (p, b, s) -> (p, b, e) (`s2e.py`) maps the s-gauge N = 9
  solution to an e-chart N = 8 jet with |F| = 6.5e-12 (another slice: C(0) = 0.98, |X_e(0)| = 0.36, beta(0) = 0.89).
  An s-gauge degree-N jet with e_s(0) != 0 gives an e-chart degree-(N-1) jet.
- Caveat: these solutions have O(1) coefficients up to degree 4 but large ones from degree 5 on (50-200 at N = 8,
  up to ~5e3 at N = 9): the high levels are the minimum-norm solution of an ill-conditioned M (s_min ~1e-5).
  Existence of a point of Z_N says only that the truncated system is consistent; Z_N contains jets that do not
  extend. The informative quantity is the dimension of the projections, Section 3.

## 3. Counts of conditions and the expected end (numerical counts, heuristic conclusion)
Genuine conditions that stage N puts on the K0-jet, s-gauge (sfix, C0 = .7, |u0| = 1, e_s(0) = 1), counted at the
N = 8 solution (rank of M has a clear gap; at N <= 8 the Jacobian of the conditions on T Z_K0 has rank equal to the
count, i.e. the conditions are independent there):

| K0 (dim T Z_K0) | N = 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|
| 4 (34) | 6 | 9 | 9 | 10 | | | | | |
| 5 (44) | | 10 | 16 | 19 | 26 | 38 | | | |
| 6 (52) | | | 15 | 25 | 33 | 46 | 65 | 92 | |
| 7 (57) | | | | | 36 | 50 | 70 | 97 | 133 |

Expected dimension of pi_K(Z_N) (K >= 5): about 25 (N = 8), 18-21 (N = 9), 6-7 (N = 10), -13 (N = 11; K0 = 6 and 7
agree). The first entries are explained by the hidden conditions: rho_{K0-2} (C(K0,2) components) at stage K0+1,
chi_{K0-3} (C(K0-1,2)) at stage K0+2 (e.g. K0 = 7: 21 + 15 = 36); later stages add more (cascade).
Conclusion (CLAIM, heuristic): first-order non-symmetric jets (e_s(0) != 0) are overdetermined at s-gauge degree 11
(e-chart degree 10) by 13 conditions (11 with C0 and |u0| free); they can survive only if at least 13 of the
stage-11 conditions become dependent on the solution set, as happens on the symmetric locus. Not a proof.

## 4. The third-order hidden condition (numerical identification of its principal part)
Add rho = tr((grad B)^2) - Laplace(p + b/2) to the system. At stage N the new part of the top-block cokernel,
restricted to the rho rows (degree N-2), has dimension C(N-2,2) and is exactly the span of the functionals
f -> (Q(d) d^beta f)(0), |beta| = N - 4, with
    Q(xi) = (xi.u)(xi.B)    (symmetrised; eigenvalues (C +- |u||B|)/2 and 0 on grad p),
checked at N = 5, 6, 7 (principal cosines 1.000000) and Q matched at two base points (s-gauge and e-chart) to 1e-15.
So the third-order hidden condition is
    chi = (u.grad)(B.grad) rho + (terms of order <= 3 in X obtained from derivatives of R1-R3),
equivalently: the top-order free data of the chart system reach rho only through polynomials f with
(u.grad)(B.grad) f = 0 (a function constant along u plus one constant along B: 2k+1 per degree k), and chi is the
obstruction to absorbing the rest. The characteristic covectors are those with xi.u = 0 or xi.B = 0. (`chiQ.py`)
The lower-order part of chi was not written in closed form. In the e-chart one more cokernel element appears at N = 5
(R2 is an algebraic gauge there); the s-gauge is clean.

## Files
`m2lib.py` (Elim, counts, s-gauge fixing, Newton/homotopy), `stagecount.py`, `hom_run.py`, `tsvd_run.py`,
`polish.py`, `mpcheck.py`, `s2e.py`, `chiQ.py`; solutions `pol_e8_N8.npy` (e-chart), `ts_t8a_N8.npy`,
`pol_s9_N9.npy` (s-gauge, sfix layout); logs `hom_he8.txt`, `hom_he9.txt`.
