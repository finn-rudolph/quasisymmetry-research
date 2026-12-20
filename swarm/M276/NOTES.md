STATUS 06:33 | now: final read of result.md, final sync, return; no runs are going | since last: i2check over 41 modes (I2 solved only for s=-1), elongated circles K=4, 1/4, 9/4 (circleA.py: no second-order lift, also at v=0), result.md and notes updated | next: nothing queued; next steps are in result.md section 7

# M276 notes

Start 03:52 EST 20 Dec; deadline 07:52.

## Done so far

- **Engine.** `swarm/sw run M276 swarm/M276/rows4.py` rebuilds the six P5 rows from X162's `cartesian.py` in 2.4 s
  (term counts 48, 1319, 402, 17527, 7693, 3576, as in `X162/plateau.txt`).
- **Pair content of the rows** (`pairparts.py`, exact): Q2 and C32 are linear in the first pair (a,b); Q3 has one
  a^2 term; the P5 rows are quadratic. The quadratic part of C43 is exactly `-(1/5) a (n b + (x+p) a)`; of C42 it is
  `-(7/30) n b^2 - (22/15)(x+p) a b + (...) a^2`.
- **Newton form (elementary, exact).** `(B.grad)B = grad P`, `P = p + |B|^2/2`: field lines in magnetic time are
  Newton orbits in the potential `-P`; `K` is a periodic Jacobi field along each closed line and `K.grad P = 0`
  (already M275 O4.1 for the general statement).
- **First pair as a Laplacian (elementary, exact; hand derivation).** On the axis (|B|=1, grad p=0):
  `Delta B = -(lambda^2 + Delta p) t - (d_b lambda) n + (d_n lambda) b`, hence
  `chi = B.(grad F x grad lambda) = 2 kappa d_b lambda = -2 grad P . Delta B = 2 div(J x grad P)`.
  Item 1 is the statement "Delta B has no principal-normal component on the axis".
- **Exact identity on the whole solid** (from `J = -f K - (D_0+h) B` only):
  `F K(h) = f B(|K|^2) - grad Psi . Delta B`. Multiplying by `K h` and integrating gives a tautology.
- **Where the rows come from** (`rawcurl.py`, exact, all checks PASS): at step m the rows `C_mi`, i >= 2, are the
  raw curl coefficients and do not contain the free binormal term; `Q_m = (m-1) n c0 + (D - 2p) c1` (m = 2,3,4).
  In the raw m = 2 coefficients the first pair enters as `c1 = (4/3) G' - a/3 + ...`, `c0 = b/3 + ...`
  (G = p^2 + Y^2).

- **Pairs as residuals; pair-free form of P5** (`q2form.py`, `p5profiles.py`, exact). Q2 = Q2o + (2/3)(nb+pa);
  C32 = C32o - d/2; Q3 = Q3o + 2pc + 3nd; C43 = C43o - a3/5 + 3c3/5; C42 = C42o + b3/5 - 9d3/5;
  Q4 = Q4o + (2/5)(p a3 + 2n b3) + (18/5)(p c3 + 2n d3). Hence D C43 - n C42 is free of the cubic pairs, and the
  three P5 rows are equivalent to D C43o = n C42o, (D^2+n^2)(D^2+9n^2) C43o = 0,
  Q4o = -p(3 + D^2/n^2) C43o + (5D + D^3/n^2) C43o. The new P5 constants enter C43, C42 only through K, Kx,
  Kx^2/n + n/K, 1.
- **G-form of Q2** (`q2form.py`, exact): Q2 = (4/3)G'' - ((8/3)p + (2/3)x)G' + G[...] - (4n/3K)(pY' - Yp') + ... +
  (2/3)(nb + pa). On the branch G = 0, Y = jp it is first order and gives p' (`nullbranch.py`).
- **Null conic checks** (`nullcheck.py`, PASS): residues; 3j C43[4] + C42[4] = 3j n^2 al and
  Q4[4] + 2n C42[4] = -9j n^3 al; X165's constants at A = 1 lie on the P4 curve; each single P5 row is compatible
  with a first pair over C.

- **Waves on a circle** (`circlewave.py`, `circlelift.py`, `nulllinear.py`; exact). Background K=1, I2=n.
  One-sided series through xi^2 with K = 1 + xi + U xi^2, x = x1 xi + S xi^2, pair j n v xi (1,-j).
  x1 = j n s: one real relation between (n, pp, v) at orders 0, 1, so a linear first-pair mode for every n
  (s=0 is X312's returnmode: at n=2 pp = -2(4C^2+289C-291)/(2C+255), C = n v, reproduced). At order xi^2 the three
  P5 determinants have no common zero for n = 1..12 (s in {0, 1, 1/2, 2, -1/2, -2, 3, 1/3}); for s in {0, 1, -2}
  also gcd = const * n^k in Q[n, .]. With a real part of x1 three relations remain at first order (no generic
  linear mode).
- **All n at once** (`circleall.py` for s in {0, 1, -2}; `circleall2.py` for the other s; exact resultants in
  flint, each run a few seconds). Pairwise resultants of the three second-order determinants, gcd in Q[n]:
  n^k times irreducible factors without rational roots. So no second-order lift at any integer n >= 1, for every
  sampled s (sweep `circleall2_sweep.txt`, 37 values; plus s = 0, 1, -2). For s in {0, 1, -2} even each pair of
  P5 rows obstructs at every integer n.
- **Common zeros of the three minors at non-integer n: a degeneracy of the test, NOT lifts.** The gcd always has
  an irreducible factor of degree 26 (22 at s = 1) with real zeros n0(s) (most in (0,1); branches going to
  infinity as s -> 1 from both sides, crossing n = 1 between s = 11/10 and 6/5 and n = 2 between s = 4/5 and
  9/10). At those n the three
  minors det(q2, q3, r) have a common real zero (v0, pp0), to 1e-60. But DELTA (the (U,S) determinant of q2, q3)
  vanishes there too (`circlefind.py` direct check): q2 and q3 are proportional, the three minors vanish for that
  reason. I first read these points as second-order lifts; that was wrong. The complete condition is rank <= 2
  of the 5 x 3 matrix (q2, q3, r43, r42, r4), i.e. all ten minors: `circlerank.py`.
- **Complete test, all ten minors** (`circlerank.py`, exact, 15 s a run). One more minor det(q2, r43, r42) removes
  the degree-26 factor. return: gcd n^220 (396n^4-36n^2+5)^25, no real zero but 0, so no lift at any real n != 0;
  null: constant * n^528, no lift at any n != 0; s = -2: n^288 (6n^4+608n^2-65)^36, inconclusive only at
  n = +-0.327 (first-order relation void at one v). Sweep over the 37 other polarizations
  (`circlerank_sweep.txt`): constant * n^576 in every case, no lift at any n != 0.
- **s = -1 done** (`circlem1.py`, `circlem1.txt`): with the circle condition imposed, branch b11 = 0 gives
  constant * n^432 and branch b11 != 0 gives constant * n^20: no lift at any n != 0.
- **The obstruction is to the wave, not to the pair**: nothing divides by v (no vi in the relations or minors), so
  v = 0 is included. The K=1 circle has no first-harmonic deformation to second order among P5 plateau germs, with
  or without first pair. This is local rigidity of the circle (the conclusion of 30), not item 1.
- **Elongated circles K = A != 1** (`circleA.py MODE A0`, K = A0^2, I2 = n(A+1/A)/2; `circleA_runs.txt`):
  A = 4 (return, null, s=1/2), A = 1/4 (return, null), A = 9/4 (return): one first-order relation, complete
  test gives constant * n^k, no lift at any n != 0; also on the slice v = 0. A0 = 1 reproduces circlerank
  (`circleA_return_1.txt`). Same picture as K = 1.
- `circlefind.py` first run (secant search in s, 8 steps): UNFINISHED, stopped by the 900 s limit after five
  evaluations (rational s with 20 digits is slow). `circlefind_1.txt` is a later finished run with 0 steps.
- **s = -1 is special**: the unit-pivot elimination solves I2 itself (I2 = n v/2 + 3n/4 + pp/(2n)) and leaves
  b11, b02 free with three constraints (`circlelift_x1=0,-1.txt`). Trap: `circlelift.py` then does not impose
  the circle condition I2 = n (its substitution finds no I2). `circlem1.py` imposes it (pp = n^2/2 - n^2 v) and
  treats both branches (b11 = 0, b11 != 0). `i2check.py MODE` checks that I2 is NOT solved by the elimination in
  the other modes, so that there the circle condition is really imposed.
- Denied calls near the end: two commands with a `sed` range filter containing `====`; the same runs with `tail`
  were accepted. Later two more (one starting with `sleep 240;`, one `date; ... grep -e "^====" ... | tail -n +44`).
  None was retried; outputs are read with the Grep and Read tools.

## Dead ends (with the reason)

- Killing momenta `B.xi` on closed lines: `oint xi.grad P dt = 0` is `oint d(B.xi) = 0`; true for every field with
  closed lines once the force holds, and at Taylor order j+1 it involves the shape of order j+2, so it never closes
  at finite order.
- Index form / Jacobi pairings (`oint K.K'' = -oint |K'|^2` and pairings with Killing fields): integration by parts
  of the Jacobi equation; no new content.
- Commutator identities (`K(Delta P) = -div(h_K grad P)`, `L_B h_K = L_K h_B`): need the unknown entries of `h_K`.
- Hopf argument on a flux torus for the conformal metric `|B|^2 g_T` (field lines are its geodesics,
  `|B|^2 g_T = (H dl + I dTheta)^2 + dTheta^2/|grad psi|^2`): returns Gauss-Bonnet only.
- Complex null conic (G = p^2+Y^2 = 0, Y = j p, K = 1 + xi, D xi = j n xi, one-sided pairs; `nullconic.py`,
  `nullelim.py`, outputs `nullconic_raw.txt`, `nullelim_P4.txt`, `nullelim_P5.txt`; exact). At P4 a curve of
  solutions with al != 0 remains (`Q3[2]`: 1087 n^4/16 + 61 n^2 pp/4 + 7 pp^2/4 = 14 n^2; al from `C32[0]`); it
  contains the A = 1 limit of X165's first-pair family (n^2 = 56/243, pp = -28/243, v = -81/247, checked by hand).
  At P5 the three top equations C43[4], C42[4], Q4[4] become, with v = al/(j n),
  `-j n^3 (36-37v)/30`, `-n^3 (36-7v)/10`, `n^4 (36+38v)/5`: X165's three residues, verbatim. So no first pair on
  the null conic: the hoped-for complex control does not exist in this ansatz. Reading: on the conic class the
  P5 obstruction is three linear conditions on one amplitude with rational coefficients; it does not see reality
  or signature. The ansatz is restricted (one exponential, one-sided pairs).
- `nullsolve.py` (general Groebner basis in Singular of the same 43 equations): UNFINISHED, stopped by its 780 s
  limit; replaced by the triangular elimination `nullelim.py` (0.3 s after the rows are built).
- First version of `nullcheck.py`: UNFINISHED, stopped by the 900 s run limit (a gcd over algebraic numbers);
  rewritten with resultants, finished, PASS.

## Tool note

One compound Bash command (script write + `mkdir scratch` + `sed -i` + run) was denied by the permission mode. I did
not repeat it: scripts are written with the Write tool into `swarm/M276/` only, runs go through plain
`swarm/sw run M276 <script>`, nothing is written to `scratch/`.

## Next steps (if the lane were continued)

1. Local rigidity of the circle by waves: the complete test (`circlerank.py`) with the polarization s as a symbol
   (watch for values like s = -1 where the elimination solves I2; run `i2check.py`), the isolated solutions with
   Re x1 != 0, higher harmonics, K of the circle as a symbol. This
   aims at "the axis is a circle", not at item 1 (the obstruction does not depend on the pair). To see the pair:
   second-order waves on X165's conics, where the exclusion is linear in v; look for 3j C43 + C42 and
   Q4 + 2n C42 in the minors.
2. Differential elimination on the whole branch G = 0 (polynomial vector field on (k, x, p, a, b) by `nullbranch.py`);
   cluster, size unknown.
3. Off-shell monodromy of the Newton flow along the closed lines (idea only).
4. A sign or maximum principle for the G-form of Q2 (P4 alone cannot suffice, X165).
