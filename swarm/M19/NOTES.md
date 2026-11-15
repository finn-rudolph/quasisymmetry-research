# M19 NOTES (MHS class (b): genuine integrability conditions in closed form; stage 11 on U)

Status (15 Nov 00:45): Lemma 1 + Lemma 2 proved (theorem.md); exact counts at exact Z_6 points (zcount.py) reproduce the
chart: dim pi_6(Z_10) = 8, stage 11 overdetermined by 11; stellarator-invariant: stage 11 expected dim +1, stage 12 -10.
w = 2 B0 x grad P(0)/F0, onto P(x,y) on U) proved; rank T_L = L-1 iff strain != 0 (exact samples).
(theorem.md being written). Counts match the chart (19 at stage 11, 27 at stage 12). Next: transfer structure, chart
version (Raychaudhuri), stage 11 on U.

## Plan
1. Cartesian one-system (SEARCH_INSTRUCTIONS "one system"): unknowns B, p, profiles C(p), D(p);
   u := (C(p)B + grad p x B)/F, F = |B|^2;  E1 = curl B + u + D(p)B, E2 = div B, E3 = B.grad p,
   hidden first-order consequence Q = u.grad F (QS) via the identity
   Q = -F div E1 - grad p.E1 + (C+FD)E2 + (C'+D+C/F+FD')E3   (to be checked).
   Levels: p_k -> k, B_k -> k+1, c_k -> k+1, d_k -> k+2. Stage L: E1,E2,Q to degree L-2, E3 to degree L-1.
   Conjecture (by hand): top block kernel L+7, cokernel C(L-1,2) (syzygy div E1) + C(L-2,2) (genuine), and the
   genuine level-L conditions on Z_{L-1} are the degree-(L-4) coefficients of
   Phi = [Lap, u.grad]F + 2 u.grad(|grad B|^2 + B.curl(u + D(p)B))  ( = Lap Q - 2 u.grad[(B.grad)E2 - B.curl E1] ).
2. Exact checks mod p (cart.py, lemma_check.py); written proof theorem.md.
3. Cross-check with M15 chart counts (19 at stage 11, 27 at stage 12); chart version (Raychaudhuri rho).
4. Transfer structure; exact points of low stages by linear algebra; stage 11 on U.

## R1 results (exact mod p = 67108859; logs in runs/)
- lemma_check.py 6: (I1) Q = -F div E1 - grad p.E1 + (C+FD)E2 + (C'+D+C/F+FD')E3 and (I2) Phi = Lap Q - 2u.grad[(B.grad)E2
  - B.curl E1] hold as series identities at random jets; [Phi]_{L-4} independent of level L; top block kernel L+7,
  cokernel (L-2)^2 = C(L-1,2) (syzygy div e1) + C(L-2,2) (Ccal); Ccal, Syz annihilate Sigma_L and span the cokernel
  (L=2..6); at exact Z_{L-1} points [Phi]_{L-4} = Ccal(N_L) and level L solvable iff [Phi]_{L-4}=0 (L=4,5, both ways).
- transfer.py 10: T_L = Ccal . coupling . K_{L-1} has rank L-1 (L=4..10), dim K_{L-1} = L+6 (as in vacuum: rank L-1).
- ccount.py 6 7 12 (syzygy rows dropped, random 6-jets; same with levels 1-2 on Z_2): conditions on the 6-jet
  10,17,23,35,54,81 (N=7..12): increments 7,6,12,19,27. Chart (M15): 15,25,32,45,64,91, increments 10,7,13,19,27.
  => stage 11 adds 19 and stage 12 adds 27 in both formulations (C(N-2,2)-N-6 = C(N-1,2)-2N-4 identically); early
  increments differ because the chart's 6-jet carries part of Cartesian level 7 (b_6 ~ B0.B_6).
  Since rank T_L = L-1 < L+6, the older fiber (ker T_{L-1}, 7 dims) also couples: total L+6 at each level.
- transfer_struct.py: stream formula T_L psi = (w.grad)Lap psi, w = e_z x grad(F+2p)(0), exact L=4..9; rank d_z T = 2;
  S_u(0)=0 -> rank L-3; kappa0=0 (forces G0=0) -> rank 4. => Lemma 2 in theorem.md.

## R2 results (chart <-> Cartesian on actual solutions; float64)
- convert.py: chart s-gauge jet -> Cartesian one-system jet (series reversion q(x), B = (beta X_b + nu X_s)(q(x)),
  C, D profiles). M2's fh_fs10_N10_mp (rho=1) and X11's unit-chart endpoints newE, pin_curve, face_B_finer (rho=.3):
  all Cartesian rows of level <= 10 vanish to round-off (2.6e-9 .. 2.7e-12, growing with degree as the coefficients),
  u(one-system) = u(chart X_s), [Phi]_0..6 ~ 1e-15..5e-9. => chart stage N <-> Cartesian stage N (verified at N=10).
- cfiber.py (TOOL): projector-free Cartesian stage-11 objective obj_C = min over the Cartesian stage-10 fiber over
  the 6-jet of |[Phi]_7| (exact linear least squares, similarity rescaling x' = kx with k = growth). Fiber dim 26 at
  these points (generic count 23: 3 extra conditions at solution points). Coupling P.null(M) rank 17 (= L+6):
  pin_curve: obj_C 7.0e-8 (k=1.55; at X11's own representative 9.0e-8), svs ...1.7 | 1.0e-2 1.9e-3 | 5e-13
  newE:      obj_C 1.8e-10 (k=6.66, jet degenerating), svs ...1.2e-2 | 1.5e-9 6.5e-11 | 6e-12
  face_B_finer: obj_C 2.3e-7 (k=2.38), svs ...2.6e-2 | 1.1e-6 9.4e-8 | 1e-13
  => the two formulations agree at X11's endpoints (both small where X11's is small); two of the 17 absorbing
  directions become weak at the points nearest X11's magnetic guard (es small): the absorption degenerates there.

## R3 results (exact mod p; zcount.py, inv_counts.py)
- ccount.py 3 4 6: stage 6 puts exactly 1 condition on the 3-jet ([Phi]_0, affine in level 3) => exact Z_6 points by
  linear algebra: level-3 look-ahead, then levels 4..6 in one linear solve (zcount.py).
- zcount.py 12 0 gen: dim Z_6 = 46 (19 + fibre 27); conditions on the 6-jet AT a solution point: 10,18,25,38,57,84
  (stages 7..12; new 8,7,13,19,27) => dim pi_6(Z_10) = 8 = chart's free family (M9/M15) EXACTLY; stage 11: 19 new
  conditions => expected dim -11 (chart: overdetermined by 11); stage 12: 27 more. (Random 6-jets: 35 at stage 10; at
  solution points 38, as measured in float at X11's points: 3 extra conditions from the low equations.)
- inv_counts.py 6 12 (stellarator I = rot(pi) about x; p, B_y, B_z even, B_x odd; E1_x, E2, E3, Q, Phi odd): genuine
  0,2,2,6,6,12,12,20,20 (L=4..12), invariant transfer ranks 0,2,2,3,3,4,4,5,5 -- identical to M18's vacuum pattern.
- zcount.py 12 0 inv: dim Z_6^inv = 31; conditions 6,9,14,19,30,41 => dim pi_6(Z_10)^inv = 12, stage 11 expected dim +1
  (NOT overdetermined), stage 12 expected -10. At symmetry-line points G = 0 (outside U). MHS analogue of M18's
  "invariant stage 10 = 12 on 13": for MHS the invariant decision moves to stage 12.

## R4 (running): invariant MHS jets through stage 11 (MHS analogue of M18 Prop 4)
- invsolve.py: float64, stellarator-invariant subspace, B0=e_z, g0=e_x, c0=.6; float Z_6 point by the linear
  construction, then stage-by-stage homotopy F(y) = (1-tau)F(y_start) with min-norm Newton (FD Jacobian).
  Test run N=9 (seed 0): stages 7,8,9 converge to |F| ~1e-15, coefficients O(1), Killing ratio .27,.23,.11 (not
  symmetric), |dF x dG|(0) ~ .1 (rank two), G(0) = 0 (symmetry line). Run to N=11: runs/invsolve_N11_s0.txt.
- transfer_struct.py (extended): rank (u0.grad)(B0.grad) T_L = 0 for L = 6..9 (exact): the newest transfer image lies in
  ker((u0.grad)(B0.grad)) => [(u0.grad)(B0.grad)Phi]_{L-6} survive the newest absorption: M2's chi structure (theorem C4).

## Next steps (if resumed)
1. Finish R4: invariant stages 10, 11 (runs/invsolve_N11_s0.txt, jets runs/inv_N*_s0.npy), then inv12.py (stage 12
   expected to fail: 11 new conditions on an expected 1-dim family). Report as CLAIM (float), cf. M18 Prop 4.
2. result.md is drafted; fill RESULT_INV and move the M2 line to section 2 (exact).
3. Open: stage 11 on U (19 conditions on the 8-dim family; overdetermined by 11). No exact decision method found.
