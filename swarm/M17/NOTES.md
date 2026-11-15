# M17 NOTES (second referee, round 3)

STATUS (14 Nov ~23:00): item 1 (Theorem C) in progress. Proof structure of M12 Sec 2/5 and X2 Sec 2-8 read and
re-derived by hand (see below); writing an independent Cartesian rank check (cart_kernel.py).

## Plan (mission order)
1. Theorem C (X2 theorem.md + M12 theorem.md Sec 1-5): curvature-lift lemma, symbolic_high.py, count, over-Q, Sec. 2 of M12, m12lib rows.
2. X10 theorem.md: Thm 1, 3, 4, Lemma 5/Thm 6, Cor 8.
3. X7 Lemmas 1-2, X4 Lemma R.
4. M14 Lemma F + counterexample.
5. X6 Lemmas X6.1-X6.4, Prop X6.6.
6. X3 certify9.py.
7. M11 (A3), M6 B'.

## Item 1 so far
- M12 Sec 2 (from (H) to Killing): re-derived by hand. Sound. Note: the proof only needs dim ker M_N(J) <= 17/43
  (mod-p rank at J0 + semicontinuity, right direction) and top-block kernel >= 11/36 at solution jets; the over-Q
  equality at J0 is not needed. Relabelling identity L_{alpha u} g = alpha v - alpha' r re-derived (r=(0,E,-c,0)).
- (5.1) block-triangular formula: correct. Lemma S_ext counts (3N+7, 2N+6, N+5; z-affine image 2N-1): re-derived.
- M12 Sec 5 (D2): re-derived (5.2), the z^2 coefficient of div zeta_{N+1}, the z^2 part of Res = -b.div w_2 = 0.
- X2 curvature-lift lemma: re-derived (k = -(T/2) delta_perp; dRic_zz(k) = d_z^2 div zeta2 = Ray residual of the
  q-jet). Sound.
- X2 symbolic_high.py: read line by line. Implements h(B,B)=0 at deg m+2 (T), L_B sigma = 0 at deg m+1 with true
  2-jet of B (minus H(r)); dropped terms (H(r), a_2.div S0, (b2.grad S0):M, (b1.grad S0):grad b2, cross(S0,..),
  h:grad a, z^<=1 of T, z^0 of vp2second, integration constants) all only reach z-degree <= 2 of Res: checked by
  hand. Parametrisation of zeta1 = general allowed first lift (re-derived U, V_z, div V_perp = f_x).
- ext_sym.pkl: Raychaudhuri row (eq 5) has only first-order keys -> truncation at degree N-1 consistent.
- Count (6.1) 2m+22 re-derived.

## Log
