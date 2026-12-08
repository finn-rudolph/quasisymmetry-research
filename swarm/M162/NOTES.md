STATUS 20:42 | now: writing result.md M162-a | since last: task 2 NEGATIVE: omG class at p_u, p_v not induced by any global weight-0 field (24-dim family), at q it is (q/pupv.py, two primes); q.md §7, meaning.md §6 updated | next: result.md, sync, handback

# M162 notes

Deadline 21:09 (3 h from 18:09).

## Done (18:35)
- Item 1 own checks: `meaning/check.py` -> `meaning/check.txt` (ALL OK). (D) by undetermined coefficients (no use of
  recursion (3)); model class; field-line identities; H_2 built in M145's engine (its own definitions and multipole
  loop exec'd): [Z Zb]H_2 = 4|g|^2 + (13/2)hF|K|^2 at Q=0, octupole absent at Q=0, and K Kb[Z Zb](H_2 - h(F,G)_2)
  == file C3 for all Q (exact). (V) on the CHART files (M146 attach rows, flint): top only omF, always omF^j a^(2j);
  top-1 after lFG -> (k - omF omG)/2 only omF, k, omG, lGG and hF*omG. In chart rows R1..R7 the top-1 has no k at
  all; only R0_Xi has k at top-1.
- Item 2 data (`q/enter.py` -> enter.txt, enter_kzero.txt; `q/faces.py` -> faces_k.txt, faces_kzero.txt):
  * norms N_i = Norm(A_i + B_i x): at the k-face (4,5) lowest 40, and through weight 44 only g, k (41, 43 vanish);
    at the k=0 face (2,3) lowest 24, only g.
  * k=0: face of every D_1j (weight 21) = g-part + h z^6 (343 g z^3 - 15212160 h^2 - 210 z^3) (alpha_j nu1 + beta_j nu2)
    with nu1 = lFF + hF(lGG + omG^2) = h_FGG and nu2 = mGGG + 3 omG lGG + omG^3 = w_GGG/w0. Rank 2 across j: that is
    why D_* needs three minors.
  * k-face: D12 at 35 only k; 37 g,k; 39 h_FGG; 41 h_FG = hF omG, w_GG/w0 = lGG + omG^2 (and k times them); 43 h_F,
    w_G/w0; 44 h_FGG, w_GGG/w0. Every nuisance enters as ONE Taylor coefficient of h or w/w0 (linear response?).
  * Z/3 symmetry (derived by hand from dilation + radial degrees; to be checked): z -> zeta z, c -> zeta^(2 dil c).
    On weight (2,3) faces (weight = 0 mod 3) all z-powers are 0 mod 3 -> only dil = 0 mod 3 constant monomials.

## Done (19:15)
- `meaning.md`: the X89-a page (items 1-5 of the brief, each with evidence level). Hand proofs: Prop. 1 (g, k from
  (D)), Prop. 2 (model, field-line, Boozer-time identities, not a scaling class), Prop. 3 (stellarator symmetry ->
  h, w even in G -> k = 0), Prop. 4 (the 4: 5 - 1/2 - 1/2 from 10 Pdot^2 and P_3), Prop. 5 (profile part of (K3),
  given (V)). Boozer formula for k NOT recomputed (brief writer's).
- `q.md`: item 2. Scripts in `q/`: enter.py, initial.py, faces.py, linear.py, z3.py, model.py, branch.py; outputs
  *.txt next to them.
  * NEGATIVE: (F, D12) at the k-face is not a (z,h)-coordinate change of the (g,k)-model pair: N equal through 44,
    D12 differs at 39 by (42213744/49) h^3 z^6 (= const * h_FGG), first-order equivalence unsolvable, control OK.
  * Linear response: N1, D12, D14, D17 affine in Taylor coeffs of h and w/w0 (g,k fixed): k-face through 44 (N
    through 48; minors nonlinear from 45); k=0: N through 27, minors through 22.
  * Entry weights (k-face): minors see T of order n<=3 first as z^{depth(T)} h^{9-2n}; norms one h later
    (z^d h^{10-2n}), h_FGG/w_GGG not in N through 48. Order-4 coefficients violate the rule (absent).
  * k=0: B_j face = lambda_j * phi, At_j face = lambda_j * (g-only form), weight+2 correction common (h_FG, w_GG),
    weight+3 row-dependent (h_FGG, w_GGG) -> minors' nuisance = phi * h z^6 (alpha_j h_FGG + beta_j w_GGG), rank 2.
  * Z/3 symmetry z -> zeta z, c -> zeta^(2 dil c): exact on all 24 rows (z3.txt).
## Dead ends / not done
- No derivation of the entry rule z^d h^{9-2n}; no reason found why the leading residual element depends only on g/k.
- (V) itself not proved by hand (only sketched: velocity-degree bookkeeping of M145 fields and multipoles).
- Item 3 (p_u, p_v) not attempted: item 2 produced no natural field.


## done 19:23
- q/top1_at_q.txt: top-1 velocity layer of field and chart rows at q (a=1): constants present.
- q/axis_k.py -> axis_k.txt: X89 axis-layer identity extended to k != 0 (g = 0): first-h remainders = c_i k t^-2 c^-1 d^-1,
  no other profile; d_h v0, d_h e0 carry omG, hF omG, w_GG; d_h s0 = -9/56 k.
- q/layer1.py -> layer1*.txt: Ã_i(z,0) = c_i' k z^5 + g(...) through z^16 on lines (3,5), (2,3).
- q.md §6 (first layer; why norms see only g/k), §7 open; result.md.


## done 19:40
- q/layer2.py -> layer2_8_3_5.txt, layer2_8_2_3.txt (g = 0), layer2_gsym.txt (g symbolic, line (3,5)): [z^m h^{0,1}] of centred
  residuals through z^8 in Taylor variables. Depth <= 6: only g, k, h_FGG, w_GGG (z^6 h, affine; alpha_i = 3c_i except rows 1, 2;
  beta_1 = beta_2 = 0). Depth 7: h_FG, w_GG, w_FGG, k w_G. Cross-checked with q/branch.txt (alpha, beta, lambda ∝ c).




## M162-a (from 19:53)
- review read; fixes: q.md beta parity (a), Q1 scope (b), meaning.md (c), (d).
- q/allpos.py (all positions, Newton in (h,g)), q/allpos_read.py (modes q1, q1g, depth, line, rules), q/allpos_vs_line.py.
  Outputs: allpos_depth_H{1_G3,1_G4,2_G0,2_G2,2_G3}.txt, allpos_q1g.txt, allpos_line_{3_5,2_3}.txt, allpos_vs_line.txt.
  Pickles deleted (regenerate: allpos.py H MG, < 2 min).
- Q2 at all positions: same table; g = 0 complete. Q1 at g != 0: k-only/g-only through depth 6; g h_FG at 7 (∝ c_i);
  visible part g,k-only through 9; g^2 w_GG, g^2 h_FG at 10. Referee's B formula confirmed (second implementation).

- q/pupv.py -> pupv_0_1.txt, pupv_1_2.txt: global weight-0 fields (8 O(h), 24 all) vs omG/hF/random layers at q, p_v, p_u.
  omG: q yes, p_v no, p_u no (also with 24). hF: p_v yes, p_u yes, jointly no; q trivial. random: no everywhere.
