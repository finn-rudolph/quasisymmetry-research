# c7 report: the ratios F/(VL) = -1/3, 1/4, 1 on p = 2 delta, 1 < p < 2 (fork of the late referee, 5 Dec)

Task: own check of the three exceptional ratios, uniform in s and with symbolic profiles. Cores 0-3, 1 GB. Engine:
review/c6/free.py (Frozen charts), rows review/eng.py; no lane code. Lane numbers compared as data only.

## Method (uniformity in s)
Each ratio's conclusion has the form "on a regular graph, a test row = (small variable)^m times a unit". This needs:
- (S0) the leading coefficient and the graph pivot at the limit point s = 0, f = f0: from the s -> 0 angular
  polynomials (exact in a, j, f, w);
- (U) vanishing of the lower coefficients identically in (s, f - f0). This follows from exact-in-L identities at
  generic (s, f), plus analytic continuation in (s, f), because the graph is regular at the limit point:
  - the base models are exact for all L, F, P (c6/lin_exact.py);
  - B, DW, DB, DB2 lie in (A^3, AT, T^2) and the regular H30 in (T, A^2) on the W30/W31 graph, for all L, U
    (c6/affine_exact.py);
  - at f = 1/4, additionally, lambda_B is regular for every s (lam_exact.py, new).
  Both c6 inputs were rerun here; the transcripts are identical.

## Results
- Angular polynomials (`ang.py`, `ang_plain.txt`): with c, d, V symbolic, every row's s -> 0 part is a c, d, V
  monomial times a polynomial in (a, j, f, w, o, k) only. They are profile-free and position-free. Reflected
  orientation (`ang_reflect.txt`): identical up to the sign of W-odd rows (W, B, H43, DW, DB).
- **f = -1/3** (affine sheet; `ratios_plain.txt`):
  - W(a = 0) = -n^2/9 + ... (no linear term); the a-pivot is 7/648; the graph is a = (72/7) n^2 + ...
  - On it, B, B2, H43, H44, Z, DW, DB, DB2 and DZ vanish through n^2. Their n^3 coefficients are profile-, k- and
    o-free: B 8/7 (the lane's 8/7), B2 -8/7, DW 20/63, ...
  - K_0 free; no transcendence used. Uniform in s by (U).
  - At f = -1/3 + 1/97 and -2/89, B vanishes through n^2 again (sample check of the continuation at s = 0).
- **f = 1/4** (radial graph):
  - H's w-pivot is -7/192; W's w-derivative at the base is 0.
  - lambda_B exact (`lam_exact.txt`, all s, all profiles):
    - D_W = U V (L - 16V)(L^2 - 24L(U+V) + 512UV)(L^2 - 16L(U+V) + 192UV)/(32 c^3 d^2);
    - D_B = D_W (L(c+d) - 24(Ud + Vc))/(32c);
    - so lambda_B = (L(c+d) - 24(Pd + Vc))/(32c) is a polynomial, -3/4 at s = 0 in the angular normalization. The
      lane's factor 512UV - 24L(U+V) + L^2 divides D_B.
  - On the H graph (`ratios_plain.txt`):
    - (R - lambda_R W)|H has zero a^0, a^1 coefficients for every R tested.
    - Its a^2 coefficient is -3k(512k - 173)/112 for B; the gcd over all rows is k (the lane's statement). So
      K_0 = 0: from B alone, using that c-bar is transcendental, or from B with DW (k(1024k - 437)).
    - At k = 0: W|H = a^2 (10192o - 39085)/6272 + ... and (B - lambda W)|H = a^3 (-3(93520o - 377093)/1568) + ...;
      both are the lane's (ratio 1). Their resultant in o is 564307968, nonzero.
  - Off the ratio (fp samples): a^0 and a^1 are again zero.
- **f = 1** (base pair meeting):
  - Every row at a = 0 is divisible by b0 = w(16w - (1 - f)), f symbolic. C_W = 1/16 at the meeting point; G_B's
    w-pivot is -9/128 (the lane's).
  - G_H's constant term on the G_B graph is -k/12, so K_0 = 0.
  - At k = 0, the a^0 and a^1 coefficients of H, G_DW, G_DB and G_DB2 are zero. The a^2 coefficients are
    8(10o - 37)/9, -7(8o - 29)/768, -(3280o - 10213)/18432 and (2608o - 7777)/18432: the four factors of Addendum 1
    and the lane. Groebner basis in Q[o]: [1].
  - fp samples: a^0 and a^1 zero off the ratio as well.
  - Uniform in s via (U). This covers s >> a, which had no run before.

## Errors found
None in speed_faces.md or Addenda 1/3. Two notes:
- At f = 1/4 the single B coefficient has the extra root k = 173/512. The lane's "gcd k" needs either two rows or
  the transcendence of c-bar.
- lambda_B is a polynomial (no pole at all), stronger than the lane's "common factor".

## Grade suggestion and what is left
- All three ratios are checked at s = 0 with every profile, o, k, c, d, V symbolic, in both orientations, and
  uniformly in s by the exact identities above. This suggests ACCEPTED for (f1) and Addendum 1's ratios.
- The argument still rests on the frozen-speed device (REVIEW_2 verdict 1) and on the analytic-continuation step
  (written above; read, not machine-checked).
- The uniform step at f = 1/4 checks lambda_B only (enough with the transcendence of c-bar). lambda_DW for every s
  was not computed.
- A symbolic-fp sympy run was stopped at the time limit (unfinished, not used). It was replaced by two sample
  offsets.

## Reproduction
`bash swarm/X84/review/c7/RUN.sh` (9 runs, 15-89 s each, about 6 min, 1 GB). A full rerun reproduced every
transcript (times excepted; ratios_plain's header line changed with the final script).
