STATUS 13:05 | now: writing proof.md (cases 1-3) | since last: slab mode moves S (exact); cylinder confirms case-3 indicial formula rho=(j0+1)(j0+2) at 3 predicted lam1, harmonics 1,2 | next: proof.md, then helical formal test at (E_k)

# M311 notes

Start 12:33 EST, deadline 16:33 EST.

## Plan / route (12:50)

The key steps, from my own derivation (to be written out in proof.md):

- **Lemma A (leading coefficient, force-free).** Write B - B~ = x^k C + O(x^{k+1}), with x the label of B, k >= 1
  the first differing order. The curl equation at order x^{k-1} gives lambda - lambda~ = x^{k-1} mu + O(x^k) and
  C|_S = (mu/k) B x grad x / |grad x|^2. So C is fixed by ONE scalar mu on S, with B.grad mu = 0. This is
  stronger than X314 §2 at constant pressure.
- **Lemma B (labels).** x~ - x = y. B.grad y = D.grad x + D.grad y = O(x^{k+1}) (D = B - B~). Order by order,
  y_i is constant along the lines of S; the solvability on closed lines at order i + j (j = order of iota - iota_0)
  forces y_i = const for i + j <= k. Irrational: y = O(x^{k+1}) after relabelling. Case 2 (j=1): y = O(x^k).
  So in cases 1, 2: mu = [x^{k-1}](Lambda(x) - Lambda~(x)) is a CONSTANT.
- **Lemma C (flux identity).** Volume formulas for toroidal/poloidal fluxes with B's straight-line angles give,
  for k >= 2 (and k=1 irrational): <J_0 C^alpha> = 0, i.e. mu * int_S |B|^2 |grad x|^{-3} dA = 0, so mu = 0.
  At k = 1 with shear the identity is nonlinear: <(1 - mu qbar/iota_1)^{-1/2}> = 1, monotone in mu, so mu = 0.
- Hence cases 1, 2: B = B~ (analytic), B - B~ flat at S (smooth).
- **Case 3.** mu can be nonconstant through the tilt y_{j0} = Y(alpha) (j0 <= k-1, j0 >= k+1-j).
  - k < j: return-map/rotation-number argument (smooth invariant measure) gives mu = 0.
  - k >= j: leading-order inner problem. For j = 2: rigid unless qbar const on S and Lambda_1 qbar = k(k+1) iota_2
    (an indicial exception). To be checked.
- **Slab test of the brief.** Its shearless b = O(x) mode has b_x ~ x^2, xi_x(0) != 0: it moves S
  (S is invariant but not a level of the perturbed label). Excluded by the shared-torus hypothesis.

## Done

- 12:55 `slab_xi.py` -> `slab_xi.txt` (exact): the brief's shearless slab mode has xi_x(0) = -612615150/1460513 z7
  != 0. It moves S. So it is not a pair with a shared torus. (The slab has rho = Lambda_1 qbar/iota_2 = 2, whose
  tilt exponents (j0+1)(j0+2) = 2 are j0 in {0, -3}: exactly the brief's b_x pair {2, -1}.)
- 13:00 `cyl_kernel.py` -> `cyl_kernel.txt`, `cyl_kernel_ell2.txt` (exact over Q, N = 11): force-free cylinder,
  shearless resonant surface, linearised with the same lambda profile. Predicted tilt exponents from the
  leading-order case-3 equation: a mode with xi_r ~ x^{j0} iff rho = (j0+1)(j0+2). Result: modes exist exactly at
  lam1 = -12/25 (rho 6, b = O(x^2), b_r ~ x^3), -48/125 (rho 12, b = O(x^3), b_r ~ x^4), -16/45 (rho 20,
  b = O(x^4), b_r ~ x^5), and none at the generic lam1 = -1/3, 1/7; the same for harmonics ell = 1 and 2.
  This checks Lemmas A-B and the linearised (L) independently of the derivation (different geometry, direct ODE).
- Case 3 classification (my derivation, to be written in proof.md §6): first differing order k; tilt order
  j0 = max(1, k+1-j); r = order of Lambda - Lambda(0).
  - k < j: rigid. k >= j, r != j-1: rigid.
  - k >= j+1, r = j-1: rigid unless (E_k): k(k+1) iota_j = (j-1) Lambda_{j-1} qbar on S (so qbar constant).
  - k = j, r = j-1: rigid unless (E_j): a nonconstant W > 0, <1/W> = 1, with
    j iota_j (1 - W^{j+1}) = Lambda_{j-1} qbar (1 - W^{j-1}) (needs qbar NONconstant: codim-1 condition).
  - Cylinder at rho = 6 (k = j = 2): the linear mode exists but (E_2) fails (qbar const), so it is obstructed
    nonlinearly. At rho = 12, 20: (E_3), (E_4) hold; leading order free; persistence open.
- Helical-symmetry remark: CK for helical GS does NOT exclude a helical B~ because lambda is not a smooth function
  of the helical flux at a degenerate level (chi_h ~ x^3): the GS nonlinearity is singular, the problem is Fuchsian.
