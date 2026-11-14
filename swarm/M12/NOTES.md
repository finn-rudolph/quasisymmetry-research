# M12 NOTES (class (c): all lines closed, C or D varying per line; "Theorem C")

STATUS (14 Nov 18:30): THEOREM C PROVED FOR THE BOOZER FORM (C flux function, D varying from line to line = the
standard definition on closed-line surfaces), theorem.md Sections 2, 3, 5: every Boozer-form QS equilibrium of class
(c) (grad p != 0, C^10) whose adapted 9-jet at a point is close to that of Solov'ev seed A, C or D is Euclidean-
symmetric there (k(psi) u Killing, D and C flux functions). Ingredients: P1's d_s trick with K = N-2 = 5 (junk depth 2
in this form), Lemma S_ext (top block >= 7 at every jet), Lemma D2 (depth 2, proved at solution jets by a zeta-
computation: the forced t^2 term of the extension has Raychaudhuri image (b.grad)(level-1 Raychaudhuri expression) = 0),
exact ranks at A, C, D at two primes (certify_p*.txt), and a 1-jet argument that gives the Killing field directly.
GENERAL FORM (C per line too, symmetry-field definition): top two blocks now proved (theorem.md 5b); only D3 (third
block: 6 = relabelling + 5 depth-3 elements at solution jets, t-independent, dLambda, dc = grad phi, constant 6 for
N = 7, 9) is missing. Successor: do the zeta-computation of 5b one level further (z^3, z^4 terms; uses the 2-jet of B).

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
R8 (16:30). LEMMA D2 PROVED at solution jets (theorem.md Sec. 5): for zeta_N = rot chi (z-indep., b.Lap zeta_N = 0 by
 the level-1 Raychaudhuri row) the allowedness constraints at degree N force zeta_{N+1} = -(z^2/2) S_N b + z a' + g'
 (L_B sigma = 0), div ok since div(S_N b) = b.Lap zeta_N = 0, Boozer condition by 2D Helmholtz; the t^2-part of the
 level-2 Raychaudhuri residual is rho(sym grad zeta') = (1/2)(b.grad)(b.Lap zeta_N) = 0; the t-affine rest is absorbed
 by the frozen second-order kernel (Raychaudhuri image = all t-affine polys, Lemma S_ext). Plus the relabelling
 element. => dim ker M^{>N-2} >= 11 near J0 = value at J0 (N = 7) => (H_2) => Theorem C (Boozer form).
 depth3.py (general form, N=7): the 6 depth-3 leading parts are t-independent and ALL involve dLambda and dc (none is
 in Theorem A's g_{N-2}); D3 needs the f-type (zeta_z = f != 0) analogue of the D2 argument.
R9 (18:20, after the pause). Depth 2 proved for ALL t-independent symbol-kernel elements (f-type too, both forms):
 theorem.md 5b. Key fact: for allowed h with sigma = d(phi) closed and t-independent, the Raychaudhuri symbol is exactly
 -(div h).a (adapted coordinates: d_t sigma = 0, h_tt = 0); the forced z^2 coefficient of the extension has Raychaudhuri
 image (1/2)(b.grad)[level-1 Raychaudhuri expression] = 0. => top-2 kernels at solution jets >= seed values in both forms.
 General form still needs D3 (third block). depth3.py: the depth-3 potentials phi span a hyperplane (6 of N=7) of the
 degree-(N-1) polynomials, containing psi^{N-1}; the annihilator is not a recognisable closed form (background-dependent).
 certify_p33554393.txt complete (seeds A, C, D; 2+2 solution jets); certify at p = 67108859 running.
R10 (18:50). theorem.md reviewed and tightened: smoothness C^{N+3} = C^10 with the 9-jet (N = 7); Q-rank at J0 from the
 structural bound (J0 is a solution jet); sign of the Killing factor fixed (L_{alpha u} g = alpha v - alpha' r).
 certify at p = 67108859 (certify_p67108859.txt) finishing: seeds A, C, D identical to p = 33554393.

## Dead ends / not useful
- Ray rows only to N-2 (trunc_scan.py): much worse truncation. Bianchi at degree N-2 combined to avoid the absent rows:
  nothing (bianchi2.py). The Cartesian V_ext (zeta) system truncated at level L (vext.py) is far from stable at L = 8
  (projection [3,10,19,26,...] at seed and random B alike): not a better truncation.
- Generating solution jets with random lower data fails at level 1 (1 obstruction) and level 2 (7); fixed by solving
  the obstructions with the previous level's freedom (soljets.py).

## Next steps (for a successor)
1. Lemma D3 (general form, C per line): show that 6 elements of leading degree N-2 (relabelling + 5, all t-independent,
   (dLambda, dc) = grad phi) extend two levels at solution jets. Route: the zeta-computation of theorem.md 5b one level
   further (zeta_{N+1} gets z^3, z^4 terms; uses the 2-jet Q of B); identify which phi survive (depth3.py: 6-dim
   subspace of the degree-(N-1) potentials for N = 7 and 9; the annihilator is background-dependent).
2. Referee theorem.md (Sections 2, 3, 5, 5b): the decisive new step is Lemma D2 (the forced z^2 term and its
   Raychaudhuri image (b.grad)(level-1 Raychaudhuri expression)).
3. Global use as in Theorem A: an analytic Boozer-form solution with one jet near a seed is symmetric everywhere.
