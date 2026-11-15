# M19 NOTES (MHS class (b): genuine integrability conditions in closed form; stage 11 on U)

Status (14 Nov 23:35): started. Plan below; nothing proved yet.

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
