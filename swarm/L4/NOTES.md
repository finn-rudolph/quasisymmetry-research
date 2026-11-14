# L4 NOTES (lead 4: a vacuum theorem from the surface-free test)

Status: round 1 done (Lemma 1). Next: per-mode linearised rigidity at axisymmetric vacuum seeds, exact mod p.

## Results
1. **Lemma 1** (proved, exact check) `lemma1_test_structure.md`, `check_identity.py`:
   div B = 0 => T(F,G,K) = B.grad T(F,G,H); on dF^dG != 0 all minors vanish iff T := T(F,G,H) = 0; and T = 0
   on such a set (with G != 0) is EQUIVALENT to local weak QS (u = lambda grad F x grad G, lambda from a
   compatible pair of first-order equations). So the local vacuum problem is exactly {Laplace chi = 0, T(chi) = 0};
   "higher determinants" (brief step 2) add nothing. Degenerate stratum dF^dG = 0, G != 0 not covered.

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

## Next steps
1. Per-lam 2D formal count at axisymmetric seeds (exact mod p): generic lam and the special values.
2. 3D formal linearised count at a point (all modes at once).
3. Nonlinear harmonic-jet variety of T = 0 (C7's vqs_jets.py/vqs_search.py; normalise against junk G = k(F)).
4. Theorem write-up `vacuum_theorem.md`.
