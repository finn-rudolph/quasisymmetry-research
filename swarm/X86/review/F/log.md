# Fork F log (finite.md)
- 10:29 started rerun.sh (sequential reruns, review table, cores 4-5, 1 GB)
- reruns (review table, cores 4-5, 1 GB): all 15 IDENTICAL to the committed transcripts; times in rerun_times.txt
  (angular second 429 s, rest < 61 s). origin_chart rerun by the main referee: review/origin_chart_rerun.txt.
- laurent.txt: in both raw tables only C3, H30, H32, H40 carry T^-1 terms; W30, W31, H41, H42, W11 none. So the
  first-factor open part (W30, W31, H41, H42 only) is K0-free, as finite.md says.
- exc_dens.txt: denominators of the ordinary-graph coefficients used for the exceptional-fibre limits are only
  g^3, D2, hr-1, c, d; on g = p = 0 the lowest g-coefficient of the denominator is w-free, so dropping it in
  first_exceptional.py loses no w-candidate.
- spatial_review: top-degree profile content is only omF, eta, chi in C3, W11, H30, W30, W31, H41, H42 (K0 = 0).
- own engine (review/F/own_fin.py: eng.py rows + X84 referee TR ring; physical E = tD, no frozen speed; own jet
  elimination via C3, W11; own graph solves in sympy). No X86 lane code imported.
  - own_first.py 2 1 -> own_first_r2.txt: first factor at r = 2, random profiles with K0 = 135/14 != 0:
    A_1 = 0, n_1 = 8(2c-5d)/5, H41, H42 vanish through z^2, z^3 coefficients equal the lane's formula (ratio 1, 1).
  - own_U0.py 2 -> own_U0_h2.txt: U = 0, h = 2: det(H30, J; n, z) = 1/(32 c^2 d) = lane h(h+1)/(192c^2d);
    z_1 = 9/32 = lane 3(h+1)/(16h); W30 first-order residual 0 (K0 = 0). Own J (physical E) differs from the
    lane's frozen-E J by a multiple of H30 (z-coefficient differs by 12/d = -24 x H30_z), as the lane says;
    determinant and graph unchanged.
  - own_origin.py 5 -> own_origin.txt: r = h = 0, K0 = 0, random profiles, eta, o symbolic: lane covectors
    verified at (r,h) = (2,5); Hhat41, Hhat42 linear parts 0; quadratics -S(c+d)/(2048c^2d), S(Sd+4c-4d)/(8192c^2d);
    Z0 = 19/32; leading coefficients give exactly 48eta+46o+45 (W30), 192eta-384o^2+5696o-15259 (J),
    39(48eta+46o+45), 2(5376eta+5214o+3733) (Hhat42). Incompatible: 62o = 1307 and 384o^2-5512o+15439 = 268655724/3844 != 0 there.
- own_transverse_U0.py <mode> (own engine, top homogeneous part extracted on own rows, (c,d) = (2,3), Q[h]/(q)):
  U0 and V0 (own_transverse_U0.txt, own_transverse_V0.txt, ~11 s each): own top degrees -2 (H30), -3 (W30, W31,
  J numerator), -4 (H41, H42), top parts carry only lFF(=eta), mGGG(=chi), w(=4-o) (hF etc. random, absent);
  (H30, J) pivot invertible, z_1 = lane's ordinary z_1; the lane's lex values (o, eta, chi)(h) annihilate own
  P_H, P41, P42 constant terms at all ten roots; 3x3 det coprime to q (gcd degree 0). Negative control V0swap
  (U0 profile values on the V0 chart): P41 cubic constant term nonzero -> assertion, as the lane reports.
  second factor at r = 2, -3, 1/2, 5 (spot checks only, not uniform in r): lane parametrization annihilates own
  constant terms; det nonzero.
- own_exc.py (17 s): exceptional fibre, Q[w]/(q8) from first_exceptional_lex.txt: first-displacement equation holds
  at r = x with the lane's Z0(w); H30, DH30, H41, H42 constant terms vanish mod q8; every 3-row det coprime to q8.
- own_points.py (16 s): (-1,0), (0,-1): Hhat30 linear part 0, z^2 coefficients -16/3, -64/3 (= lane);
  first factor with (W30, H30) pivots at r = 2, 3, -1/2: W31 z-coefficient 0, z^2 coefficient = lane formula.
- q(-1/3) = 10379182592/6561 != 0: the U = 0, h = -1/3 point (on D2) is excluded by the U0 angular equations (K0 = 0).
- H40 (whose Laurent term rho is set to 0 in the lane's tables) is not used in any decisive finite.md script.
- own_angular_U0.py h o seed [V0] (~11 s each): own angular position coefficients at U=0 (h,o) = (5/3,-7/2), (-2/9,11/3)
  and V=0 (r,o) = (7/4,3/5), random other profiles, b=1, omG=lGG=0: H2(P_H), H41, H42 exactly proportional to the
  lane's zero_angular.txt / reflected_angular.txt; DW30, DW31, DH41, DH42 agree modulo H2 (frozen vs physical E).
- noD_lex.py (Singular, 1.4 s) and noD_sympy.py (sympy groebner, 1.1 s): the U=0 and V=0 angular ideals WITHOUT D_H2,
  saturated by h(h+1)(o-4) (r for V0), are zero-dimensional, vdim 10, with the same degree-10 polynomial q.
- own_first.py at r = 3 (K0 = -6/5) and r = -1/2 (K0 = 212/49), 8 s each: z, z^2 coefficients 0, cubic ratio to the
  lane formula 1 and 1.
