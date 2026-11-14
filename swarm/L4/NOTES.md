# L4 NOTES (lead 4: a vacuum theorem from the surface-free test)

Status: FINAL (L4 returning, context). Results 1-7 in vacuum_theorem.md. Jet search inconclusive (solver-limited, calibrated). Open: class (b) for vacuum; route in Next steps item 2.

## Results
1. **Lemma 1** (proved, exact check) `lemma1_test_structure.md`, `check_identity.py`:
   div B = 0 => T(F,G,K) = B.grad T(F,G,H); on dF^dG != 0 all minors vanish iff T := T(F,G,H) = 0; and T = 0
   on such a set (with G != 0) is EQUIVALENT to local weak QS (u = lambda grad F x grad G, lambda from a
   compatible pair of first-order equations). So the local vacuum problem is exactly {Laplace chi = 0, T(chi) = 0};
   "higher determinants" (brief step 2) add nothing. Degenerate stratum dF^dG = 0, G != 0 not covered.

2. **Per-mode linear rigidity at axisymmetric vacuum seeds** (CLAIM, exact mod p=67108837, 5 seeds incl. a=0):
   `mode2d.py` (kernel of the 2D system for one lam), `special_lambda.py` (gcd of maximal minors as polynomials in
   lam, by interpolation), output `special_lambda.txt`. For EVERY complex lam (toroidal 'mode number', also
   non-integer) other than 0, +-i the per-mode system has no non-zero formal solution at the base point; at
   lam = +-i exactly 2 (the rigid motions: translations x,y, rotations about x,y). Stable for M = 8, 12, 16.
   Finite type: 2-jet determines the solution ({F,G} != 0, B_p != 0 at the base point), so 'formal = local' and
   by analyticity the mode function vanishes on the whole cross-section. => On any axisymmetric domain (torus,
   shell, neighbourhood of one circle) a single-valued first-order deformation passing the test is axisymmetric
   + rigid motion. Answers brief step 1: the ORCH 'nearly null pair' (seed axisymmetric to 1e-7 only) is not a
   genuine deformation at an exact seed. Limits: specific rational seeds (5), not yet symbolic in the seed jet.

3. **3D formal linearised count at a point of an axisymmetric vacuum seed** (CLAIM, exact mod p) `count3d.py`,
   output `count3d.txt`: harmonic N-jets h (N=13..16), equations = Taylor coefficients of dT to degree N-4.
   Projection of the kernel onto d-jets (d <= N-3) has dim 2d+7 and EQUALS the span of the symmetric directions
   (axisymmetric f(R,z)-jets 2d+1, phi, translations x,y, rotations about x,y, helical phi*d_z chi0): ranks of
   kernel / symmetric / union equal for d=2..13 (certificate, not just a dimension match). Seeds with a != 0 (3).
   Purely poloidal seed (a=0): 2 extra directions; per mode the only extra is a longer Jordan chain at lam=0
   (gcd multiplicity 4 vs 2, kernel at lam=0 still 2), i.e. polynomial in phi, multivalued -> excluded on tori.
   Truncation freedom only in the top 3 degrees (4, 6, 8 columns).

4. **Theorem V2 (nonlinear local rigidity near vacuum seeds)** `vacuum_theorem.md` (all theorems collected there):
   P1's normal form with p'=0, D=C'=0 IS the vacuum normal form (weak QS, u normalised by C=u.B=c(psi)!=0;
   B(C)=u(F)=0 always). P1's mechanism (v=d_s y solves the linearisation) and Lemma S transfer verbatim.
   Exact mod p: rational axisymmetric vacuum seeds V1-V3 (`vac_seeds_rational.py/.txt`, L3's gs_seed with
   p'=FF'=0) and helical vacuum seeds HV1-HV3 (`vac_seeds_helical.py/.txt`, P1's helical_seed with p'=0):
   rank M_6 = 163 (N=7: 235/240), kernel only at top degree => in R. Random vacuum jets same (`vac_theoremA.py`).
   Open for vacuum: (a) C=0 (quasi-poloidal), (b) all jets in Z, (c) all lines closed.

5. **Lemma 2** (proved, by hand) `lemma2_class_a_axis.md`: weak QS with C = u.B == 0 near a regular magnetic axis
   (B != 0, psi with positive-definite transverse Hessian) => u = 0 on the axis, transverse grad u = -JQ/|B|
   (invertible), so grad_perp|B| = 0 on the axis; vacuum (and any equilibrium, grad p = 0 on the axis) has
   kappa = grad_perp ln|B| on the axis => axis straight. So class (a) of Theorem A (C == 0; for vacuum =
   quasi-poloidal) cannot reach a regular CLOSED axis. Also: C != 0 => |B| constant along the axis.
6. Jet search (`jetsearch.py`), first run N=10 (gauge G(0)=1, chi_yz=0): all converged jets on the degenerate
   branch gF || gG at 0 (sin = 0.00), as C7 found. Gauge |gF x gG|(0) = 1, N=12: random starts DIVERGE (|y|
   -> 1e4, residual 1 after 600 evaluations, 130 s each); stopped. Random harmonic jets are too far from the
   solution set for LM. Replaced by `jetsearch2.py`: exact axisymmetric jet (rotated into the gauge) + random
   non-symmetric perturbation of relative size delta, rows equilibrated per degree.
   N=10, delta=0.1 (`jetsearch2_N10.txt`): 4/4 starts reach residual 1e-6 (not round-off) with Killing defect
   0.1-0.3 at ALL K=3..7, distance 0.4-1.8 from the seed. Expected and not evidence: at N=10 the system is
   underdetermined (117 unknowns, 86 rows) and the linear count shows 3-jets constrained only from N~13 on.
   N=13 (192 unknowns, 222 rows), delta=0.15 (`jetsearch2_N13.txt`, 3 starts): no convergence in 400 LM
   evaluations (residual 7e-5, 3e-4, 7e-6; two starts drift to coefficient size 1e2). CALIBRATION delta=0.01
   (`jetsearch2_N13_d0.01.txt`): even next to an exact solution LM stalls at 1e-5 and drifts along the
   truncation directions (distance 0.13, Killing defect 1e-2 at K=3). So the solver, not the problem, limits
   these runs: the nonlinear jet search is INCONCLUSIVE (DEAD as an instrument in this form). Exact linear and
   rank computations (items 2-4) are the reliable evidence.

7. **Lemma 3 + Theorem V3** (proved given V2) in `vacuum_theorem.md`: no Euclidean-symmetric vacuum field has nested
   tori (dense lines) around a closed curve (invariant core => rotation; axisymmetric vacuum flux obeys the maximum
   principle, no O-point). Hence a weakly QS vacuum field with a regular closed axis exists only in class (b):
   C != 0 near the axis (Lemma 2) and every adapted 8-jet in Z = {rank M_6 <= 162}.

## Ideas / reasoning recorded
- At an axisymmetric seed chi0 = a*phi + f(R,z), perturbation e^{lam phi} k(R,z): dT = -(lam/R) E_lam k with
  E_lam k = {G,H} dF + {H,F} dG + {F,G} dH (2D brackets), dF = 2 D k, dG = grad k.grad F + 2 D^2 k,
  dH = grad k.grad G + D(grad k.grad F + 2 D^2 k), D = a lam/R^2 + f_R d_R + f_z d_z.
  Per lam: 2D system {Delta_lam k = 0 (2nd order, complex characteristics), E_lam k = 0 (3rd order, top symbol
  2{F,G}(B_p.xi)^3, real characteristics)}: no common characteristics => finite type, formal solution space
  <= 5-dim (2-jet of k), with (m-4) compatibility conditions at each order m >= 5. Expect 0 for generic lam,
  2 (complex) at lam = +-i (rigid motions: translations x,y, rotations about x,y).
- 3D symbol count: the conic xi^2 = 0 meets the quartic xi_phi (B.xi)^3 in 8 points -> at most "8 functions
  of one variable" formally if involutive; lower-order compatibility decides.

## Next steps (for a successor)
1. DONE: per-mode count, 3D count, Theorem V2 transfer, Lemmas 2-3, V3 write-up (`vacuum_theorem.md`).
2. The way to close the vacuum case with a closed axis (V3 leaves only class (b)): P1's rank at points NEAR the
   axis. At distance r the adapted 8-jet J(r) = J0 + r J1 + ... (J0 = isodynamic blow-up, in Z). If some 163-minor
   of M_6(J(r)) has a leading coefficient in r that is a non-zero polynomial in the near-axis data of order <= 2
   (which exist for every axis, Garren-Boozer), then every weakly QS vacuum field with a regular closed axis and
   generic low-order data has jets in R near the axis => symmetric (V2) => impossible (Lemma 3). Needs: adapted
   jets from a near-axis expansion (P2's code, swarm/P2), rank over F_p[[r]] truncated. Not started.
   Supporting check (`near_axis_rank.py/.txt`, exact mod p): helical vacuum jets at base points approaching a
   critical line of the helical flux (d_r psi = eps = 1e-1, 1e-3, 1e-5; both signs of h0, one of them an
   O-point = magnetic axis): rank M_6 = 163 throughout. So nearness to an axis does not by itself put jets in Z.
3. Jet search far from seeds: numerically treacherous (see item 6); if retried, bound the high-degree
   coefficients (Tikhonov rows on the top 3 degrees) and promote survivors (INIT=... jetsearch2.py).
4. Referee wanted for V2 steps 1-4 (L3 stopped before answering the ASK).
