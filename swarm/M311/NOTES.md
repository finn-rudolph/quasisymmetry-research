STATUS 14:37 | now: final pass | since last: canonical (E_4) = series in eps x^2; level-structure check (formal solvability sketch, exact l<=4, n<=10); early outputs regenerated with current script | next: sync, return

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
- 13:31 `helical_formal.py` -> `helical_formal.txt` (exact over Q(i), N = 15, trusted x^0..x^6; residual is zero
  through x^10, first nonzero at the truncation edge x^11). Cylinder of cyl_kernel at lam1 = -48/125 (rho = 12,
  (E_3)). Helically symmetric B~ = B + eps b1 + eps^2 b2 + eps^3 b3, b1 = the (E_3) mode at l = +-1,
  lambda~ = Lambda~(x~) with x~ = chi_h^{-1}(chi~_h), the profile psi~(S~_c) = psi(c) imposed at eps^2 (automatic
  at eps^3 by parity). Every forced system is consistent (eps^2: l = 0, 2; eps^3: l = 1, 3), the l = 0 radial
  constraint <nu1 b1_r> vanishes, the profile is solvable, and every x_p = O(x^2) (admissible: S is a regular level
  of B~'s collar, the tilt is j0 = 2). Lambda~ changes at eps^2 from x^3 on. So the (E_3) leading-order freedom
  persists formally through eps^3. The eps^3 forcing starts at x^3, one order above the resonant forcing order x^2.
  Bugs fixed on the way: a float 1/a[0] in inv (first run found nothing); unsubstituted chi2_0 in the eps^3 forcing
  (second run reported a false inconsistency at eps^3, l = 1).
- 13:37 `helical_order.py` (generic: Taylor inversion of chi_h at every order, full flux functional for the profile,
  independent of helical_formal's hand formulas). k = 3: eps^4 (N = 15) and eps^6 (N = 17), all checks pass,
  residual zero through x^12, every x_p = O(x^2). k = 4 (lam1 = -16/45): eps^4, all pass, x_p = O(x^3), forcing
  from x^5 = x^{2k-3}. Control rho = 6 (k = j = 2): eps^2, l = 2 system inconsistent (forcing from x^1 = resonant
  order k-1): the predicted obstruction. Agreement with helical_formal on dL_2, n0, x1.
- 13:38 `indicial_ell.py`: at rho = 12 the only exponent in 1..6 is 3, for every harmonic l = 1..6.
- 13:40 `cyl_shear.py`: sheared resonant cylinder (lam0 = 7/10): no modes at all, 4 lam1 x 2 harmonics x b = O(x^1..4).
- 13:41 result.md drafted; proof.md §7.1 (Proposition 5, formal persistence, heuristic for all orders).
- 13:49 `helical_order.py 10 17 -48/125 3 growth` -> `helical_order_P10.txt`: all checks pass to eps^10 (harmonics to
  +-10). A first run imposed only c^0..c^{N-3-p} of the profile (c^0..c^4 at p = 10) and so failed its own c^5, c^6
  check: my truncation choice, not an obstruction. Now at least c^0..c^7 are imposed; earlier runs unchanged by this.
  Growth: |[x^3]dL_p| for p = 2..10 (even) has two-step ratios 1.18, 1.78, 1.65, 1.53 e12: geometric, not
  factorial. Weak evidence for a positive eps-radius.
- Indicial equation in the cylinder by hand: n(n+1) = lam1 Bz0 (1+kap^2)/f2, independent of l (= 12, 20, 6 at the
  three lam1). Even-order profile equation triangular in n0 (coefficient (Bz0 - kap Bt0) != 0). In proof.md 7.1.
- Self-review of proof.md §§2-6, 9: re-derived Lemma A, (B3) averages, (4.1)/(C1) orders, k = 1 monotonicity,
  §6 (ii)/(iii), Theorem 3 closedness (J~^x = O(x^{k+1})). No error found.
- 13:58-14:17 Gauge. The default runs set every free symbol to 0, which adds the (E_3) mode of each harmonic with
  a truncation-dependent coefficient. The growth numbers of the first helical_order_P10.txt are therefore
  meaningless: WITHDRAWN. Option `canon`: [x^3]b_theta = 1 at eps^1, = 0 at every harmonic after; profile imposed
  through c^{N-4}. (A first canonical attempt still used the short profile, and its p >= 8 leading coefficients
  changed with N: caught by comparing N = 19 with N = 21, then fixed. The stale N = 17 file was deleted.)
  Canonical results (exact): b_p = O(x^{p+2}), x_p = O(x^{p+1}), dL_{2q} = O(x^{2q+1}), a double series in eps x
  and x. N = 19 vs 21 identical to eps^8; N = 21 vs 23 identical to eps^12; all checks pass (N = 23: residual zero
  through x^18, profile zero through c^19). Growth: two-step increments of log10 of the leading coefficients level
  off at 3.8-3.95 (about 90 per order); factorial growth would add about +0.64 over p = 4..10, observed +0.05.
  Briot-Bouquet heuristic: b_p lives at n >= p+2, indicial factor (n-3)(n+4).
- 14:05 Rational MHS, case 2, k >= 2, leading order (proof.md §9 end). After the Newcomb condition
  (oint dl/B const), two free line functions (Y_k, Gamma) remain against (B3) and (C1); the curl equation is an
  identity at that order. Undecided at leading order.
- 14:29 `helical_order.py 8 21 -16/45 4 growth canon`: (E_4) canonical gives b_p = O(x^{2p+2}), dL_{2q} = O(x^{4q+1}),
  a series in eps x^2. In general eps x^{k-2}, which explains k = 2 obstructed vs k >= 3 free. Nontrivial to eps^7
  (b_8 starts at x^18, beyond the truncation).
- 14:31 regenerated helical_order_P4/P6/rho20/rho6.txt with the current script (same results; headers had changed).
- 14:33 `level_check.py` (exact): level-n unknowns (b_r[n+1], b_t[n], b_z[n]) enter only rows of level >= n, the
  level block is M(n), the minor is (l f2/i)(lam1 Bz0 (1+kap^2) - n(n+1) f2) (zero only at n = 3), and the row
  dependency theta + kap z + (n/il) r = 0 holds; l = 1..4, n = 1..10. Its dependency is the divergence row, so
  compatibility is automatic (B~.grad lambda~ = 0). Formal solvability at all orders for l != 0: CLAIM (sketch) in
  proof.md 7.1.
