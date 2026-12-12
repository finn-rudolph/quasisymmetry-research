# X142 brief notes (brief writer, 12 Dec)

**Closest earlier work.**
- X72 Sec. 9-10, 12 ([3a5d9eb7], [fff33442], accepted in outline): the same linearization at ∇φ
  (K = −2R⁻⁴W_n). QS on a volume or an inner collar forces W_n ≡ 0 on an open set, hence h_n = 0 for n ≥ 2. This
  is the 2.a analogue. Nothing on two isolated tori. Files: `swarm/X72/lane/result.md` l. 455-692.
- Plunk and Helander 2018 (arXiv:1801.02990, Sec. 3.2.2): the one-surface problem (their (31), (34) with
  P_1 = R h_n) has exactly two solutions (Vekua), one-surface QA holds to all orders in their expansion, and global
  QA is impossible in vacuum. Two separate surfaces are not discussed in the part the brief writer could read
  verbatim (up to their eq. (41)).
- S5 (R21 strategy, l. 689-770): the two-trace problem, the confocal theorem, a thin-disk statement and a sign test.
  All unrefereed; symbolic identities in `checks.py` l. 120-148 (internal).
- M45 [4db99d57]: the one-torus linear test at axisymmetric pressure tori (with poloidal field). There, kernels
  occur only on exceptional tori ([076c6e13] numerical; [aae3be07] CLAIM).

**What is new.** No lane has treated two isolated QS tori near axisymmetry. S5's confocal theorem would be the
first result separating Question 2 from 2.b in a regime. Two changes against the problem as given:
- The brief adds item 3. By the brief writer's reading of X72 Sec. 10, magnetostatic branches out of ∇φ reduce to
  the same two-trace problem. The first non-axisymmetric coefficient is a harmonic gradient. The tori's lower-order
  displacements are axisymmetric by tangency. A lower-order poloidal field changes only the axisymmetric parts of
  the QS test. If the reading holds, the result reaches current-carrying equilibria near ∇φ at no extra cost.
- The brief also includes S5's thin-disk statement and sign test in the audit.

**First test** (about 1 h of work; float64 and python-flint arb; cores 8-11, under 1 GB; float scan 160 s, arb 7-81 s per case).
Scripts: `swarm/X142/brief/kernel_scan.py` and `outboard_hp.py`. Command: `swarm/X142/brief/run_all.sh` from the
repository root. Outputs: `kernel_scan.txt` and `outboard_hp.txt`.
sha256: `kernel_scan.py` ca237aff…b89cde22; `outboard_hp.py` 5213fe18…ccf6d758; `run_all.sh` 9d2973ed…efb27231; `kernel_scan.txt` 958434c7…79c142e5; `outboard_hp.txt` 6134bcea…3bd09fec.

The method:
- Outer Γ_2 is a circle of aspect ratio A = R_c/a; d = 1 in S5's hyperbolic polar coordinates (q, α) about the
  hyperbolic centre of D_2.
- With f = √R h, the regular separated solutions are y_m(q) e^{imα},
  y_m = tanh(q/2)^m ₂F₁(−ν, ν+1; m+1; −sinh²(q/2)), ν = n − 1/2.
- K_n(D_2) is the null space of the boundary collocation matrix of W_n/√R (SVD in float64; square collocation in
  arb at 256-320 bits).
- Over 360 values of θ ∈ [0, π), contourpy searches for closed nodal curves of cos θ W_even + sin θ W_odd strictly
  inside D_2. Also counted: phase extrema and common zeros of (W_even, W_odd) with their winding.
- Checks:
  - the basis against mpmath (1e-16);
  - L_n h = 0 by finite differences (O(step²) confirmed);
  - n = 1 gives exactly span{1/R, z/R} with W_1 ≡ 0;
  - kernel stability between M and 1.5 M modes;
  - positive controls of both closed-curve detectors.

Results (numerical, CLAIM): 31 float64 cases (A ∈ {1.2, 1.5, 2, 3, 10}, n ∈ {2, ..., 16}) and 12 arb cases
(A ∈ {1.2, 1.5, 2, 3, 10}, n ∈ {4, ..., 16}).
1. dim K_n(D_2) = 2 in every case: two singular values at 1e-14 to 1e-16, the next at 0.1-0.6. One element is even
   in z, one odd. This agrees with Plunk and Helander, and the reduction of item 2 to one real parameter θ is right.
   The modes needed grow like n²: about 0.6 n² + 48 for A ≥ 3, n² + 48 for A = 1.5 and 2, 1.6 n² + 48 for
   A = 1.2.
2. S5's sign test covers little:
   - A = 10: even data of one sign for n ≤ 3; odd data of one sign on z > 0 for n ≤ 4.
   - A = 3 and 2: n = 2 only (at A = 2 only the odd element).
   - Otherwise no combination has one-sign data.
3. The kernel elements concentrate exponentially on the inboard side, more so as n grows and the torus thickens.
   |W| at the centre against its maximum near Γ_2:
   - A = 10, n = 8: 1e-1;
   - A = 2, n = 8: 1e-23;
   - A = 2, n = 12: 1e-53;
   - A = 1.2, n = 8: 1e-60.
   Along the inboard boundary they oscillate. The nodal lines are hairpins with both ends on the inboard part of
   Γ_2; none closes.
4. No closed interior nodal curve was found for any θ in any resolved case.
   - In float64 this covers the resolved part of the disk only: 75-100% of the area, the outboard region cut out.
   - In arb it covers the whole disk 0.01 ≤ ρ ≤ 0.99 for 12 cases (A from 1.2 to 10, n from 4 to 16).
   - In all 12 arb cases the common zeros of (W_even, W_odd) have one winding sign. A closed nodal curve would have
     to enclose zeros of total winding 0, or a phase extremum.
   - The float64 grid count of phase extrema found 2 at A = 1.2, n = 6. It is not used as evidence: the 8-neighbour
     test is fooled where one function dominates (item 5). The arb closed-curve scan of that case finds none.
5. Dead ends, kept as pitfalls in the brief:
   - Float64 round-off in the outboard region gave thousands of spurious closed curves at n ≥ 8.
   - Interpolating the normalized phase vector gave spurious closed curves even in arb.

**Likely failure point.** Item 1 should go through. The linear core is short, and the brief writer re-derived it
by hand: the factorization (also in S5's `checks.py`), the regular separated solutions on the hyperbolic disk, the
Wronskian and the 2×2 determinant. The delicate step is the nonlinear paragraph: fitting rigid motions with moving
tori, and the zero mode on a moving outer boundary. X72 Sec. 10 is a template that was accepted in outline.

Item 2 is where the lane will stop if it stops. The numerics suggest "none", but a proof must be uniform in n, and
the high-n structure is exponentially concentrated on the inboard part of Γ_2. The maximum principle (the sign test) is far too
weak. The likely outcomes are a proof for confocal-like or near-confocal pairs, or certified exclusions for finite
n, which are inconclusive by themselves.

Item 3 is the brief writer's reading and could fail where a lower-order poloidal field meets the QS normalization
on a moving torus.

**Recommendation.** Launch. It is cheap (4 h, one lane) and well posed, with a first test that makes the general
question concrete.

How it serves the aim:
- It gives evidence that none exist for 2.b in the near-axisymmetric regime, and a rigorous one-torus/two-torus
  separation there if Plunk and Helander's one-surface kernel is taken as the comparison.
- It does not reach the regime where a counterexample is most likely: finite amplitude, or seeds with O(1)
  poloidal field and rotational transform.
- A follow-up worth considering if items 1 and 3 succeed: the two-trace problem at a Solov'ev seed, the two-torus
  version of M45's one-torus test [4db99d57].

Changes against the problem as given:
- Item 3 was added, for the reason above.
- The general-curve part is stated as a question about closed nodal curves in the two-dimensional K_n.
- The brief records two numerical pitfalls (float64 round-off in the outboard region, interpolation of the phase).
