# M2 result: the chart (p, b = |B|^2, e = |grad p|^2) at X-degree 8, 9 and beyond

Setting and hypotheses: QS-MHS in the one-system form with C(p) != 0 (the J.B = 0 class is not pursued), at a point
where the chart coordinates are independent: (p, b, e) with u.grad e != 0 ("e-chart", L5's chart; every jet in it is
non-symmetric at first order), or (p, b, s) with u = d_s ("s-gauge", contains the symmetric solutions; non-symmetric
at first order means e_s(0) = u.grad|grad p|^2 != 0, normalised to 1 by scaling). Equations, unknowns and jet degrees
as in `swarm/L5/chart_system.md` (X to degree N; beta, C, D to N-1; R1, R2 to degree N-1; R3 to N-2). In the
s-gauge the residual gauge s -> s + g(p, b) is fixed by X_z(p, b, 0) = 0 (`m2lib.sfix_chart`). Z_N = real solutions
of the system truncated at X-degree N; pi_K = projection to K-jets. Evidence levels are stated per item.

**Answer in one line.** L5's stall at degree 8 was the solver. Non-symmetric jets with C != 0 exist at X-degree 8
and 9 in L5's chart and at degree 8, 9, 10 in the s-gauge (each verified in mpmath). At degree 11 (s-gauge) they are
overdetermined: at the degree-10 solution, 22 new conditions act on a 6-dimensional solution manifold with a
differential of full rank, while on symmetric jets the same conditions vanish with a degenerate differential.
Class (b) is therefore not formally empty at degree <= 10, and is expected to be empty from degree 11 on; the last
step is a count, not a proof. The third-order hidden condition has principal part (u.grad)(B.grad) rho.

## 1. Exact elimination of the high levels (proved, elementary; checked numerically)
Give each unknown its level (X-degree; beta, C, D: degree + 1) and each equation its level (R1, R2 at degree d:
d + 1; R3 at degree d: d + 2). Every monomial term of an equation of level L is a product of coefficients whose
levels satisfy sum (level - 1) <= L - 1 (products of first and second derivatives of X and of the series inverses of
Delta, beta, G_ee, whose degree-k coefficients are polynomial in coefficients of degree <= k). Hence for N <= 2 K0
the stage-N system is affine in the coefficients of level > K0: two of them would land at level >= 2 K0 + 1.
(Checked: second differences 1e-13.) So, for a fixed K0-jet yL,
    yL extends to a point of Z_N  <=>  F_low(yL) = 0 and h(yL) in range M(yL),
an exact linear-algebra statement; the conditions on the K0-jet are the left kernel of M applied to h.
The closure identity d_3 R3pb - d_b R3p3 + d_p R3b3 = (D/C) R3b3 + (derivatives of R1) makes the R3pb coefficients at
monomials with third exponent >= 1 redundant (C(N,3) of them = number of identities); dropping them
(`m2lib.closure_drop`, `Elim(noid=True)`) leaves a system without syzygies (rank = number of equations).

## 2. Existence (numerical, each verified by mpmath iterative refinement)
Solvers: homotopy F(y) = (1 - tau) F(y0) from the padded lower-degree solution; corrector either Newton for the
genuine conditions on Z_K0 (`manifold_newton`, degree 8-9) or Gauss-Newton with the exact Jacobian on the
identity-free system (`fullhom.py`, degree 10). Plain LM (L5) and VarPro-LM follow spurious directions (identity
part of the cokernel; Kaufman Jacobian unreliable when |r_H| is not << s_min(M)) and drift to infinity.
`mpcheck.py`: residual in mpmath (50-60 digits), steps from the float64 pseudo-inverse at the net rank.

| chart, slice | degree | float64 | rank / net | s_min | mpmath |F| sequence | exact solution within |
|---|---|---|---|---|---|---|
| e-chart, C0=.7, \|X_e(0)\|=1 (L5's) | 8 | 1e-11 | 436/436 | 1.7e-5 | 8e-12 -> 8e-20 -> 4e-30 -> 5e-40 -> 1e-46 | 6.1e-10 |
| e-chart, C0=.98, \|X_e(0)\|=.364 | 9 | 2.5e-11 | 606/606 | 3.3e-8 | 1.9e-11 -> 1e-16 -> 3e-23 -> 8e-30 -> 2e-36 -> 5e-43 | 4.3e-8 |
| s-gauge, C0=.7, \|u0\|=1, e_s(0)=1 | 8 | 4e-12 | regular | 1.9e-5 (M) | (not run) | |
| same | 9 | 1.6e-11 | 607/607 | 5.5e-6 | 2e-11 -> 1e-19 -> 2e-28 -> 5e-37 -> 9e-46 | 1e-9 |
| same | 10 | 5.7e-10 | 816/816 (id-free) | 2.5e-9 | 4.8e-10 -> 1.3e-12 -> ... -> 3.3e-21 (factor ~.05/step) | 1.3e-5 |

All have C(0) != 0, beta(0) = B.grad b != 0 (non-isodynamic) and u.grad|grad p|^2 != 0 at the base point (non-symmetric
at first order). Files: `pol_e8_N8.npy` (e-chart, fixed slice), `pol_e9_N9.npy` (e-chart, free layout), `ts_t8a_N8.npy`,
`pol_s9_N9.npy`, `fh_fs10_N10.npy` (s-gauge, sfix layout).
The e-chart degree-9 jet is the image of the s-gauge degree-9 solution under the coordinate change (p, b, s) ->
(p, b, e) (`s2e.py`): its 5-jet already satisfied the e-chart degree-9 conditions (|r_H| 5e-11), the high levels were
solved by least squares (`extend_lsq.py`). The same map sends the degree-10 s-gauge solution to an e-chart degree-9
jet (|F| 2e-10) whose 5-jet does not satisfy the e-chart degree-10 conditions (3.8e-3).
Caveat: the jets have O(1) coefficients to degree 4 and large ones above (50-900): the high levels are forced by an
ill-conditioned M (s_min 1e-5 .. 1e-9). A point of Z_N says only that the truncated system is consistent.

## 3. Counts, the end at degree 11, and a calibration (counts numerical; conclusion heuristic)
Genuine conditions that stage N puts on the K0-jet, s-gauge (sfix, C0 = .7, |u0| = 1, e_s(0) = 1), counted at the
degree-8 solution (rank of M with a clear gap):

| K0 (dim T Z_K0) | N = 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|
| 4 (34) | 6 | 9 | 9 | 10 | | | | | |
| 5 (44) | | 10 | 16 | 19 | 26 | 38 | | | |
| 6 (52) | | | 15 | 25 | 33 | 46 | 65 | 92 | |
| 7 (57) | | | | | 36 | 50 | 70 | 97 | 133 |

e-chart (L5's slice, at the degree-8 solution): K0 = 5 (dim 65): 23, 31, 39, 46, 59 (N = 6..10); K0 = 6 (dim 80): 34,
47, 60, 73, 93 (N = 7..11). Expected dim pi_K(Z_N), K >= 5, both charts: ~26-33 (N=8), 18-21 (9), 5-7 (10), -13 (11).
The first entries are the hidden conditions: rho_{K0-2} (C(K0,2) components) at stage K0+1, chi_{K0-3} (C(K0-1,2))
at stage K0+2 (e.g. K0 = 7: 21 + 15 = 36); later stages add a growing cascade (about C(N-4,2) per stage).
Checks at actual solutions (s-gauge): the conditions are independent wherever evaluated at a solution (clean gaps;
degree 10: 46 conditions on the 6-jet, gap 3.1e-7 | 1.3e-11, so pi_6(Z_10) is a 6-manifold there, as counted).
At the degree-10 solution the degree-11 conditions number 68 (rank of M lower there), i.e. 22 new ones on the
6-dimensional T pi_6(Z_10); their differential there has full rank 6 (singular values 1.9e-3 .. 8.9e-5) and their
residual is 0.033 (with C0 and |u0| free: an 8-manifold, differential of full rank 8, same residual).
Levenberg-Marquardt on the identity-free degree-11 system from there (exact Jacobian, C0 and |u0|
free, 150 steps, `lm_floor.py`) lowers the residual only to 1.2e-2 and levels off with a bounded change of the low
jet (0.8): a positive local minimum on this branch. Calibration on the symmetric locus (`symcal.py`, jets with d_s G_ij = 0, degree 9): there the
degree-9, 10, 11 conditions (35, 51, 74) vanish (1e-12) with differentials ~1e-12 (fully degenerate), as they must
for a family that exists to all orders. So the counting sees special loci where they exist.
Conclusion (CLAIM, heuristic): first-order non-symmetric QS jets with C != 0 exist to s-gauge degree 10 (e-chart
degree 9) in a family whose deep jets have dimension about 6 (8 with C0, |u0| free), and are generically obstructed
at degree 11 (overdetermined by 13-16 conditions); they survive only if at least that many degree-11 conditions
become dependent on the solution set, which happens on the symmetric locus and was not seen elsewhere.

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
`m2lib.py` (Elim, closure_drop, counts, s-gauge fixing, Newton/homotopy), `stagecount.py`, `newcond2.py`,
`hom_run.py`, `fullhom.py`, `tsvd_run.py`, `polish.py`, `mpcheck.py`, `s2e.py`, `extend_lsq.py`, `chiQ.py`,
`symcal.py`, `lm_floor.py`; logs `hom_he8.txt`, `hom_he9.txt`, `fh_fs10.txt`, `lmf_f11.txt`.
