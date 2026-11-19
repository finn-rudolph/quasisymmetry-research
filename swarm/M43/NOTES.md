Last updated 2026-11-19 01:27 by M43 (Claude Opus 5.5)

# M43 notes (memory; a fresh agent continues from MISSION.md + this file)

Status (01:27, FINAL): step 1 exact (Prop 1); Lemma 2 (reduction to stage 9); (b9) NOT proved: state in theorem.md Sec. 3; O* is not the h0 = s0 sink (z5 is).

## Plan (MISSION.md order)
1. Exact certificate: stage-<=10 system at p0 = (1,-2,3/2) (M31 exporter, M42 slice core: 5 core + 13 stage-10 polys
   in s1v,s2v,nr2,nr3,ni2) has no solution over C. Route K23(a): minimal subset unit mod p, Singular lift over Q,
   two independent checkers (flint + Singular), raw-to-slice link checked.
2. Stage 9: closure of X9 = V(F_sym) has no point at infinity over p0 (local residual arguments, p symbolic).
3. All six components at infinity, not only O*.
4. O* with p symbolic (moving frame), two levels max.
5./6. Theorem, assembly.

## Log
- 00:25 `subsets.py 32003 scan|greedy`: mod 32003 the 13 stage-10 polys ALONE are unit (1.2 s); core5 + g_j unit for
  j in {5,6,7,8,11,13,16}; g9,g10,g12,g14,g15,g17 lie in the stage-9 ideal mod p. Minimal unit subset (greedy, big
  first): [2,7,10,11,12,15] (removing any one leaves 408-656 points).
- 00:31 `qstd.py G13`: Singular std over Q of the 13 stage-10 polys: no answer in 600 s (degree 14, 223 MB). DEAD route.
- 00:38 cluster request CORE10 written (cluster/README.md, script cluster/core10_sym.py, tested at L = 9: reproduces
  M42's core) and registered (`swarm/sw ask`).
- 00:44 `cert_slice.py 32003 all` (70 s): EXACT certificate 1 = sum a_i g_i over Q for the 18 slice polys at p0.
  Supports from Singular lift mod 32003 (deg(a_i g_i) <= 15, 3071 terms), restricted linear system 2913 x 3071, rank
  2528 mod p, square subsystem solved over Q by flint (Dixon), identity verified by flint. 10 nonzero cofactors
  (g2 = core f2 and stage-10 polys 7..13, 15, 16), 2494 terms, coefficients up to 10343 digits (num+den).
  Files: runs/cert_p0_recipe.json (unknowns, equations, sha256 of the cofactor text; in git),
  runs/cert_p0_cof.out (25 MB cofactor text) and runs/cert_p0_full.json.gz.out (12 MB): LOCAL ONLY (> 2 MB),
  regenerate with cert_slice.py (deterministic; sha256 d6a338b9...0da3f).
- 00:46 checker A `check_cert_flint.py` (6 s): raw stage-<=10 conditions at p0 from the exporter (53 rows, 24
  unknowns), own re-implementation of M31's substitution rule with row labels -> 18 polys identical to M42's slice
  polys; identity verified; fault injection (--fault) -> False. Pivots in runs/cert_p0_pivots.json.
- 00:48 checker B `check_cert_singular.py` (70 s): Singular redoes the substitutions from text (pivot rows checked
  linear with constant coefficient), derived rows proportional to g_i, sum a_i g_i - 1 == 0: VERIFIED; with --fault:
  IDENTITY_OK 0, NOT verified. => Lemma 1 hypothesis (a) EXACT in this model (K40: checker B off python-flint/qslib).
- 00:55 `ostar.py` (library + CLI): exact local expansion at O*(p) for rational p: chart nr2 = 1, kernel frame
  (S2 = a, I2 = 32/g0 + b), the two image rows (f0, f2) solved for (u1, u3) by Newton, cokernel combinations psi_1..3
  (c = e1, e3, (-16384, 0, -1081344, 0, 1) at p0) truncated at total degree T in (sigma, a, b); cached in runs/cache/.
  Reproduces the prior-art tJ4 numbers (psi_3 weight-4 part, psi_2 weight-5 part).
- 00:59 At sigma = 0 the lowest parts of psi_1..3 are all divisible by a: tangent directions at O* (p0): a = 0 and
  a/b = -8 (C5, exact: 24/(g0 s0)), -9.93, -11.15 (roots of 113564 t^2 + 2393600 t + 12570624): four branches.
  `branch0.py`: the branch tangent to a = 0 is a = b^2 (4/49 - b/686 - 3 b^2/76832 - ...), common to psi_1..3 (C2?).
  `branch_w.py`, `branch_res.py`: near this branch, regime sigma = b^4 s, at = b^3 t: psi_3 fixes t, the two residuals
  start at b^8 with leading coefficients 2985984 s/74431, -2460672 s/74431 at p0 (no s^2 term): no branch there.
- 01:05 CORRECTION of M42 result row 10 (sink_num): `esc_num.py 1,-2,1 0,0,1 1/10 1/100 1/1000`: the real root of
  largest |nr2| at p = (1,-2,1+eps) is the SAME point for eps = 0.1, 0.01, 0.001 (sigma = 1/nr2 = 2.2967e-10, a =
  -7.08e-4, b = 5.05e-3, N3 = 1.23e-7; moves only in the 4th digit): it does NOT escape as eps -> 0. M42's evidence that
  the h0 = s0 escape goes to O* is void; where the escaping (real, since the drop is by 1) sheet goes is unknown.
- 01:09 theorem.md: Prop 1 (exact slice) and Lemma 2 (Lemma 1 <= (a) + (b9) stage-9 properness at p0 + (c) the
  stage-10 pivot condition) written. result.md skeleton.
- 01:08 `branch_res.py` (exact, p0): near the a=0-tangent branch, regimes sigma = b^3 s and b^4 s: the residuals start
  at b^7 resp. b^8 and are LINEAR in s with nonzero coefficients (2985984 s/74431, -2460672 s/74431): no solution with
  sigma != 0 in {sigma <= C b^3, |a - b^2 A(b)| <~ b^2} near O* at p0. Same structure at (1,-2,1) (h0 = s0):
  589824 s/74431, -729088 s/74431, so nothing special happens there on the plane.
- 01:13 `dir211.py` (exact): weight (2;1,1) at O*: hidden syzygy psi_1^(5) = l psi_3^(4) EXACT at all 9 test points;
  psi_1' = psi_1 - l psi_3 starts at weight 6; common zeros of psi_3^(4), psi_2^(5) at sigma = 1 are a = 0, b^2 = -c(p)
  (61 b^2 + 1372 at p0); adding psi_1'^(6) gives GB [1] at ALL 9 points (p0; (1,-2,1), (2,5,2), (-3,7/2,-3) on h0 = s0;
  (5,-4,2), (1,2,3), (1,3,-2) on the other drop planes; (3,5,7), (2/3,-7/5,11/4)): the (2;1,1) directions are obstructed
  at the second level everywhere: no positive control there (the h0 = s0 escape does not use them).
- 01:15 `esc_match.py` on eps = 1/100: the two largest real roots near the plane are both near O* (B-normalised
  (1, ~0, +-0.25, ~0, -1)); rho = 1.7e10 (the non-escaping one) and rho = 9.6e6 (candidate). Waiting for 1/1000, 1/10000.
- 01:24 ESCAPE FOUND (`esc_num.py` dumps, `esc_match.py`, numerical): on p = (1, -2, 1 + eps) the real root with
  B-norm rho = 4.6e4 (eps = 1e-2) -> 4.4e6 (eps = 1e-3) (rho ~ eps^-2) is the escaping sheet of the drop plane h0 = s0.
  Its B-normalised point tends to (s1,s2,nr2,nr3,ni2) = (1, 1/2, 1/2, 1/6, -1/2), i.e. nr2-chart (S1,S2,N3,I2) =
  (4, 8, 4/3, -2): the orbit z5 below, NOT O*. O* is not the sink of the h0 = s0 drop.
- 01:24 `bad1.py` (Singular over Q, exact at each point): round-1 bad set at infinity Bad(p) = V(in_B F, 4x4 minors of
  [J | L1]) at p0, (1,-2,1), (3,5,7): the same five pieces: z_axis = [0:0:1:0:0]; O*(p); z6(p) = C6 n {nr2 = 0}
  (p0: 29 s1 + 30 ni2 = 0 = 841 s2 - 472 ni2^2); the whole curve C1; and the orbit
  z5(p) = {s1 = -2 ni2, s2 = (2/h0) ni2^2, nr2^2 = -(h0/2) ni2, nr3 = -(2/(3 h0)) nr2 ni2} (depends on h0 only; read
  off at h0 = 1, 3). Everything else on the six components passes round 1 (rank 3, residual != 0) at these points.
  `resid_c5.py` (exact, p0): along C5 (nr2 = 1 chart) residuals 2304 (I2+16)^4, 18432 (I2+16)^4 (3 I2^2 + 256 I2 -
  49920); rank drops at I2 = 0 (z_axis) and I2 = -16 (O*): C5 is cleared except O*, z_axis, C1 n C5 (persistence of C5
  is exact, M42 2.2(b)).
- 01:27 eps = 1e-4 confirms: escaping root sigma = 4.58e-9 (eps^2 scaling), chart point -> z5 = (S1,S2,N3,I2) = (4,8,4/3,-2).
  The two huge roots near O* (B-norm 1.74e10, 9.57e6) do not move with eps (affine points very close to O*).
- 01:27 `zpt2.py` (exact, rank-2 local test): at z5 rank J0 = 2 at p0, s0 = 2, 7/3 (h0 = 1, g0 = -2) but rank 1 at
  (1,-2,1) on h0 = s0 (positive control). At p0 the (2,1,1)-initial forms are c1 w^2, c2 w^2, c3(1593 w^2 - 2744 sigma),
  w = 7a - 2b: no common zero with sigma != 0 (GB [1]); regimes along the curve through z5 not analysed.
  (`zpt.py` = rank-3 version, unused: z5 has rank 2.) Lesson: `pkill -f` from a shell whose command line contains the
  pattern kills that shell (K31) - kill by PID.
- 01:27 theorem.md Sec. 3 (Lemma 3 first residual, facts 1-5, what (b9) still needs) and result.md written. FINAL.
