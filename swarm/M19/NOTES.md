# M19 NOTES (MHS class (b): genuine integrability conditions in closed form; stage 11 on U)

Status (15 Nov 00:20): Lemma 1 proved (theorem.md) + exact checks; Lemma 2 (stream transfer (w.grad)Lap psi,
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
