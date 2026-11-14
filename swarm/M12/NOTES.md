# M12 NOTES (class (c): all lines closed, C or D varying per line; "Theorem C")

STATUS (14 Nov 15:45): theorem.md written: Theorem C (class (c)) PROVED CONDITIONALLY on one structural lemma
(D2 for the Boozer form, top TWO blocks suffice there since its junk depth is 2; D3 for C and D per line). Proved:
the reduction (1-jet argument gives a Killing field directly, no Theorem A needed), Lemma S_ext (top block, every jet),
Lemma X (t-independent symbol kernel >= 4 / N+4). Exact evidence for D2/D3: identical top-block kernels at seeds,
at exact NON-symmetric solution jets (soljets.py) and (D2) at random jets; Bianchi syzygies explain 75 of 97.
Next: prove D2 (construct the 22 extra syzygies, or the t^2 mechanism of R7), N=9 solution-jet runs.

## Setting (from P1 R24, C3)
Adapted coords (psi,s,t), u = d_s, B = d_t, unit Jacobian. Class (c): g_tt = b(psi,t), g_st = c(psi,s),
g_pt = W = w(psi,t) + Lambda(psi,s), W_t = b_psi + p'. Unknowns E, F (3 vars), Lambda, c (2 vars).
Relabelling group s -> s + alpha(psi): Rel = {alpha d_s(y,Lambda,c) + alpha'(0, E, -C, 0)} in the extended
kernel at every solution. P1's conditional theorem (R24): (i) ker M_N^ext(J0) = Rel + junk with zero (N-3)-jet
(exact mod p, seed A, N = 9, 10); (ii) dim ker of top block T (columns of degree > N-3) does not drop at nearby
solution jets. (ii) is the missing "structural rank bound".

## Plan
1. Reproduce R15/R38 and locate the junk (which unknowns, which monomials) at seed A.
2. Find the structure of the junk (weighted symbol?) and a hand-provable lower bound for dim ker T(J), or a
   better truncation in which the top block is a pure symbol (like Lemma S).
3. zeta-form (as M8 did for class (b)): extended kernel = V_ext(B)/Killing,
   V_ext(B) = {zeta: div zeta = 0, sigma := (L_zeta g)(B,.) has sigma(B) = 0, L_B sigma = 0}.

## Done
R1 (13:50). Tools: `ext_sym.py` -> `ext_sym.pkl` (six Ricci numerators of the class-(c) normal form with GENERAL
E,F,W(psi,s,t), b(psi,t), C(psi,s), no background relations; denominators are monomials E^a b^c; linearisation in
E,F (2nd order), W and C (order <= 2 in psi,s)). `m12lib.py`: 3-variable series mod p, `build(jets, N, unknowns)`
(extended matrix at ANY background jet), seed and random backgrounds. `test_general.py` reproduces P1's ext_kernel
numbers at seed A exactly (N=7: rank 259, proj [4,13,18,19,21,27,38,53]).
R2 (14:00). Top-block kernels (columns of degree > N-k), seed A vs RANDOM (non-solution) jets, N = 7:
   EFLc (C and D per line): seed A top1..4 = 15,26,32,34;  random = 15,26,26,26
   EFL  (Boozer form: C flux fn, D per line): seed A 7,11,12,13;  random 7,11,11,11
   EF   (Theorem A):  5,5,5,5 both.
 So the top TWO blocks have the SAME kernel at the seed and at random jets (structural); the third block differs by
 1 (EFL: = the Rel element alpha' = psi^{N-2}) resp. 6 (EFLc: Rel + 5 more).  Boozer form: junk depth is 2
 (proj at N=9: [1..8, 12, 19]), so P1's argument works with K = N-2 and top block = 2 degree blocks.
R3 (hand, frozen coefficients; to be written up). Lemma S_ext (top block, every jet): second-order symbol kernel on
 allowed h (h_tt = 0, tr h = 0, h_pt, h_st t-independent) = {sym grad zeta}, zeta = (z(a - grad f) + rot chi, f),
 f, chi, a functions of (x,y) (B0 = e_z), div a = Lap f: dimension 3N+7 (EFLc), 2N+6 (EFL: a parallel to dpsi),
 N+5 (EF, a = 0). h is AFFINE in z, so the first-order Raychaudhuri symbol maps into z-affine polynomials of degree
 N-1: dimension N + (N-1) = 2N-1. Hence dim ker >= N+8 (EFLc), >= 7 (EFL) for EVERY jet; equality at seed A
 (17 and 7 at N=9; 15, 7 at N=7).
R4 (14:30). Depth-2 structure (depth2.py, show_lead.py): the leading (degree N-1) parts of the depth-2 kernel elements
 are t-INDEPENDENT polynomials in (psi,s), at seeds A, C AND at random jets: EFL: 4 = 3 (E,F only, inside Theorem A's
 5-dim symbol kernel g_{N-1}) + 1 (Rel-like: F ~ psi^{N-1}, L ~ psi^{N-1}); EFLc: 11 = 3 + 8.  rank of the obstruction
 map Ob: ker sigma_{N-1} -> coker sigma_N is 3 in both forms, at seeds and random jets.
 Alternative truncation (Raychaudhuri rows only to N-2): much worse (trunc_scan.py), P1's truncation kept.
 soljets.py: exact mod-p NON-SYMMETRIC solution jets degree by degree (levels: 2nd-order eqs at degree l, Ray at l+1);
 level 1 has 1 obstruction (quadratic in level-0 freedom, solved), level 2 has 7 (linear in level-1 freedom): in progress.
R5 (14:55). soljets.py works: exact NON-SYMMETRIC (s-dependent) class-(c) solution jets mod p (levels <= 2: Ricci
 numerators to degree 2, Raychaudhuri to 3; level 1 has 1 obstruction (quadratic in level-0 freedom), level 2 has 7
 (linear in level-1 freedom), both solved). test_soljets.py, N = 7, EFLc: top1..4 = [15,26,32,34] at the solution jet
 = EXACTLY seed A's (random non-solution jets: [15,26,26,26]). So the depth-3 junk of the c-form (Rel + 5) is a
 solution-jet phenomenon (Bianchi-type), not a symmetry artefact: evidence for P1's (ii).
 X_{N-1} = t-independent part of ker sigma_{N-1}: frozen count dim >= 4 (EFL: chi arbitrary + f = c(n.x)^N, minus
 N-1 Raychaudhuri conditions) and >= N+4 (EFLc); computed = 4 and 11 (N=7) = the depth-2 leading parts.
R6 (15:20). Syzygies: bianchi.py builds the linearised contracted Bianchi identity as explicit row syzygies (valid at
 every jet on the top two blocks; Y.M = 0 on ALL columns at seed A: exact check). Boozer N=7: left kernel of the top-
 two-block matrix T2 on its 229 relevant rows = 97; Bianchi rank 75; the other 22 are structural (also at random
 jets), involve Raychaudhuri rows of degree N-1 with t^>=2 and eqs pt, ss, st; Bianchi at degree N-2 combined to avoid
 the absent rows gives nothing (bianchi2.py). EF only (Theorem A system): 106 vs 75.
R7 (15:30). ext_rows.py: depth-2 obstruction only from the INTERPLAY of second-order and Raychaudhuri rows (each alone:
 rank 0; jointly 3). Raychaudhuri image of the second-order kernel = all t-affine polys (2N-1), so obstruction =
 t^{>=2} part of the Raychaudhuri residual; for t-independent x the second-order extension needs t-degree 2 (forced).
 So D2 <=> the forced t^2 coefficient w_2 satisfies rho_2D(w_2) = 0 (frozen 2D operators + 1-jet).
