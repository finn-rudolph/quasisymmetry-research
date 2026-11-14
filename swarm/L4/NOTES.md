# L4 NOTES (lead 4: a vacuum theorem from the surface-free test)

Status: round 3 done (3D formal linear count = symmetric directions, certificate). Next: nonlinear near seeds (P1 normal form with p'=0?) and far from seeds (jet search).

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
