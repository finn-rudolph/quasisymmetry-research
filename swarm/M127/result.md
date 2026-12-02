Last updated 2026-12-01 by M127 (Claude Opus 5.5) -- final

# M127 result: M120's kappa and M123's eps = kappa^2 are different scalings; the parabolic weights do not beat degree 21

Question (M123 REVIEW, Open question 5 and Next steps 4): is M120's kappa homogenisation the same scaling as M123's
hidden grading with eps = kappa^2?

## Most important first

1. **Exact: they are different scalings.** They agree on the parameters and differ on the jets.
   - **Parameters.** Both act by (h0, g0, s0) -> lam (h0, g0, s0) once eps = kappa^2: P(1,1,1,1) of M120 maps to
     P(1,1,1,2) of M123.
   - **M120's grading** is the Euclidean dilation (x, y, z) -> lam (x, y, z). Its kappa is the curvature k of the axis
     (the `k` row of Table tab:dictionary).
   - **M123's grading** is the parabolic scaling (x, y, z) -> (mu^2 x, y, mu z).
   - **The comparison, in M119's coordinates** (A, B, C, Y, Z) = (a40, a41, a42, a30, a31):
     - the dilation weights are (3, 3, 3, 2, 2) (Taylor degree minus one);
     - M123's weights are (5, 4, 3, 3, 2);
     - with eps = kappa^2 the difference P - D is (2, 1, 0, 1, 0), not zero.
   - **No change of weights can reconcile them.** The chart generators have no grading of their own: the
     term-difference lattice has full rank (8 of 8 for M119; 21, 25 and 23 of 21, 25 and 23 for M112's three exports).
   - **In M112's coordinates** the difference is r_k: k, i_k: k-1, b_k: k+1, t_k1: k-3.
   - Under the dilation, 45136 of M119's 110721 terms carry an odd power of kappa. So eps = kappa^2 is not even a
     substitution in M120's grading.
2. **Exact: the one relation that does hold.** On M119's numerators,

       D^_i(w, p, kappa) = P^_i(kappa^2 A, kappa B, C, kappa Y, Z, p, kappa^2).

   - It holds because both gradings give the same degrees rho_i and P >= D on every variable.
   - So in M119's presentation every universal P-graded identity of degree N becomes a D-graded identity of the same
     degree under this substitution. The D-degree of a target is never above its P-degree there. This compares
     degrees, not matrix sizes: a D-piece of degree N has more monomials than the P-piece.
   - In M112's presentation the same map is not polynomial: t_21 has P = 1 < D = 2.
3. **The dictionary that remains holds for parameters only.** M120's line through the origin `A:B1:B0` is the set of
   parameters (a, b, g) = s (A, B1, B0). That is the ray t Q of M119's (h0, g0, s0) with Q = (-B1, 2 B0, -A/2) and
   t = s.
   - M120's point (kappa : s) is M123's eps-line point (Q, eps = kappa^2 / s^2).
   - Example: `1:1:1` (ILINE6/7) is M123's ray112, Q = (-1, 2, -1/2).
   - The jets over these points are scaled differently (kappa^D against kappa^P) and written in different coordinates.
     So a certificate of one kind is not a certificate of the other. Only the statements coincide.
4. **Step 2, mod p (CLAIM, one prime 2^31-1): the parabolic weights give no cheaper certificate for the universal
   (ii-a)(b) problem within reach, and the evidence says they are more expensive than M120's degree 21.**
   - M120's stage-17 universal ideal has no r2-form at P-degrees 24 and 25 (all that fits in 4 GB).
   - The real lines b = 0 and b = g have none at P-degrees 20-28.
   - The dilation finds them on these lines at D-degree 18 (4.46 GB block). P's next degree, 29, is already 4.75 GB.
   - Two models calibrate the comparison (Section 3):
     - the model with all t_k1 = 0 is slightly cheaper in P (0.75 GB against 1.20 GB);
     - the model t_21 = t_31 = 0 is at least as expensive (5.5 GB or more against 5.4 GB).
   - Extrapolated to the real system, P needs universal degree about 36-38. That is above 1.5 TB, against 578 GB for
     D = 21.
5. **For CERT21D: degree 21 (in M120's weights) is still the cheapest known route. No lower-degree certificate in
   the parabolic weights is in sight. Let CERT21D run.** A cluster request that would close the P route for good is
   written in `cluster/README.md` but not submitted. I recommend at most its cheap part, PLINE.

## 1. Step 1: the comparison (exact)

**Script:** `swarm/M127/compare.py` (standard library only; sha256 of every input pinned).
- Command: `SW_CORES=16-19 swarm/sw run M127 swarm/M127/compare.py`.
- Time: 45 s, under 0.3 GB.
- Log: `logs/compare_log.txt`.
- It ends `ALL CHECKS AS STATED`.

**Inputs:**
- M119's ten stage-10 numerators, `swarm/M123/scratch/brief/m119/full_residuals.txt` (sha256 f75c7748..).
- M112's exports `swarm/M120/lane/raw29.json` (48762baa..), `raw_m7.json` (0242d497..) and `raw_i_m6.json`
  (ce2507bf..).

**The common frame.** Both presentations use the same coordinates:
- M112, PROOF.md (2): B_0 = e_y, grad F = 2 e_x, chi_2 = xy + b xz with b = -h0.
- M119, AX_COMPUTATION.md: chi = y + (xy - h xz) + ...
- So every unknown is a Taylor coefficient of a known object:

| presentation | unknown | coefficient of | D (dilation) | P (parabolic) |
| --- | --- | --- | --- | --- |
| M119 | a_kj (A..Z) | x^p y^j z^(n-j) in chi_k | k - 1 | 2p + (n - j) |
| M112 | r_k | x^k y in chi_(k+1) (up to lower data) | k | 2k |
| M112 | b_k | x^k z in chi_(k+1) | k | 2k + 1 |
| M112 | i_k | x^k in U_(k,z) | k | 2k - 1 |
| M112 | t_k1 | x^(k-1) z in U_(k,x) | k | 2k - 3 |
| both | h, g, s / a, b, g | parameters | 1 | 1 |
| both | homogeniser | | kappa: 1 | eps: 2 |

How the two columns are read:
- **D.** M120's weights (index j has weight j; `maccert.weight`) are the polynomial degree of B_j, U_j and
  chi_(j+1). Exactly these quantities scale as lam^j under x -> lam x with chi -> chi/lam. The parameters and the
  normalised xy-coefficient of chi (the curvature k = 1) scale as lam. Minimal homogenisation then equals the system
  at curvature kappa.
- **P.** For a function, 2a + c on x^a y^b z^c (M123, checked by its referee against the five a_kj). For U^x and U^z
  it is shifted by -2 and -1, so that U chi = 1 keeps weight 0.

**Printed by the script (M119):**
- P-degrees (14, 12, 20, 18, 22, 20, 18, 26, 24, 28) with largest eps powers (4, 3, 6, 5, 7, 6, 5, 8, 7, 9), every
  defect even. This is the referee's verdict 4, reproduced with an independent parser.
- D-degrees: the same rho_i, with largest kappa powers (8, 6, 12, 10, 14, 12, 10, 16, 14, 18). 45136 terms have an
  odd kappa power.
- Lattice rank 8 of 8.
- P - D = (2, 1, 0, 1, 0 | 0, 0, 0).

**Printed by the script (M112):**
- D-degrees 4..14 (the degrees M120's `line_generators` accepts) and P-degrees 8..26. Every P-defect is even, and the
  largest eps power is 3..12.
- Lattice ranks 21/21 (raw29), 25/25 (raw_m7) and 23/23 (raw_i_m6).
- P - D: r_k: k, i_k: k - 1, b_k: k + 1, t_k1: k - 3; negative only on t_21.

**Why this decides the question.**
- Fix the normalisation by requiring both gradings to act on the parameters by lam. Then eps = kappa^2.
- A grading is then the same scaling as another only if its weights on the chart coordinates (jets and parameters)
  are equal, or differ by a grading of the chart system itself.
- The chart generators admit no non-zero grading (full-rank lattice), and P - D != 0. So the gradings differ.
- The statement is about the exported generators. A torus symmetry of the ideal with non-homogeneous generators is
  not excluded by the rank alone. Nothing below uses such a symmetry.

**A remark on "every defect is even".** This is automatic for any weights whose parity is the z-parity of the
variable, since each generator has a z-parity. It holds for P on both presentations for that reason and is not
specific to the parabolic scaling (M123 NOTES item 1(a) says the same). So "the stage-11 to stage-17 equations carry
an eps = kappa^2 homogenisation" (Open question 5, first part) is true for M112's presentation at stages 15 and 17,
and trivially so. Whether it is cheap is the real question, and Step 2 says it is not, there.

**The relation Phi (exact algebra from the printed facts).**
- For M119, P >= D on every variable and equal degrees rho_i give D^_i = Phi^* P^_i, with
  Phi: (w, p, kappa) -> (kappa^(P-D) w, p, kappa^2).
- Phi is a ring map that preserves degree (P-degree N to D-degree N). It intertwines the two scalings and is an
  isomorphism over kappa != 0 up to kappa -> -kappa (the sign symmetry -(h, g, s) of Table tab:dictionary).
- Consequence: in M119's presentation, a universal identity eps^A T(p) * m = sum c_i P^_i of P-degree N gives
  kappa^(2A) T(p) Phi(m) = sum Phi(c_i) D^_i of D-degree N. So the minimal D-degree of a target is at most its minimal
  P-degree. Matrix sizes are not compared by this: D-weights are smaller, so a D-piece of degree N is larger.
- What made M123's rays cheap is therefore not the parabolic grading as opposed to the dilation. M123's own Section 5
  locates the cost in how the family parameter enters, with weights (4,3,2,2,1 | 1).

## 2. The dictionary (parameters only)

| M120 (M112's parameters, kappa = 1) | M123 (M119's (h0, g0, s0)) |
| --- | --- |
| (a, b, g) = (-2 s0, -h0, g0/2) | (h, g, s) = (h0, g0, s0) |
| line through the origin `A:B1:B0`: (a, b, g) = s (A, B1, B0) | ray t Q, Q = (-B1, 2 B0, -A/2), t = s |
| homogeneous point (kappa : s) on that line | eps-line point (Q, eps), eps = kappa^2 / s^2 (t = s/kappa) |
| kappa -> -kappa | the reflection -(h, g, s) |
| `1:1:1` (ILINE6/7, M112's point) | ray112, Q = (-1, 2, -1/2) |
| `-2:0:1` (E7), `1:0:1` (E8) | Q = (0, 2, 1), (0, 2, -1/2): rays in h0 = 0, outside M123's domain |
| (ii-a) line `B1:B0`: (b, g) = s (B1, B0), a = 0 | (h0, g0, s0) = s (-B1, 2 B0, 0) |

What the dictionary does not carry:
- The jets over a common parameter point are scaled by kappa^D in one picture and by kappa^P in the other.
- The jets are written in different unknowns (M112's Cauchy data on z = 0, M119's on x = 0).
- So M120's and M123's certificates prove the same statement on the same parameter set (relative to different
  presentations), but neither converts into the other.

## 3. Step 2: the universal (ii-a)(b) problem in the parabolic weights, mod p (CLAIM)

**Script:** `swarm/M127/pprobe.py`.
- It is M120's `luprobe.py` with the weights replaced. It uses M120's `maccert.py` for parsing, monomials and rows,
  and `dixon_abcd.c` in probe mode with 32-bit storage.
- Two changes:
  - `--grading P|D`; D reproduces luprobe's matrices: 181548 and 181442 columns at universal degree 18, M120's
    numbers;
  - zero columns (monomials met by no row) are dropped, which leaves the rank and K_N unchanged.
- Target: eps^A b^I g^C r2 (universal) or eps^A s^C r2 (lines), in one graded piece of degree N. In P every monomial
  of degree N has z-parity N mod 2, so there is one piece per degree.
- **Positive control** (D, `logs/D_model_*`): the model with all t_k1 = 0 has its first line forms at 14
  (k^2 s^10 .. k^10 s^2 and k^3 s^9 .. k^9 s^3), and the model t_21 = t_31 = 0 at 15. These are M120's P3 values.

**Runs** (each `SW_CORES=16-19 SW_MEM_GB=4 swarm/sw run M127 swarm/M127/pprobe.py WHICH N [--raw ..] [--zero ..]
[--grading D] --parity N%2 --threads 4`). The scripts `odd_batch.sh` and `calib.sh` hold the exact lines; the logs are
in `logs/`, and the summaries are `logs/odd_batch_summary.txt` and `logs/calib_summary.txt`. Each probe took 2-115 s
and at most 3.1 GB of dense block.

| system | D (M120): first forms; dense block | P: probed, first forms; dense block |
| --- | --- | --- |
| model all t_k1 = 0, stage 15, line b = 0 | 14; 1170 x 2055 per parity | none at 20-25; first at 26 (eps^5 s^12 .. eps^10 s^2); 1276 x 1738 |
| same model, universal | 17 (M120 P3); 15049 x 21443 = 1.20 GB per parity | none at 26, 27, 28; first at 29 (80 forms, k^5 b g^14 ..) with 11679 x 17132 = 0.75 GB; 30, 31 too |
| model t_21 = t_31 = 0, stage 15, line b = 0 | 15; 2421 x 4361 per parity | none at 23-26; first at 27 (eps^6 s^11 .. eps^10 s^3); 2344 x 3806 |
| same model, universal | 18 (M120 P3); 30353 x 47722 = 5.40 GB per parity | none at 29 (1.66 GB) and 30 (3.06 GB); 31 is 5.54 GB, not run |
| real, stage 17, line b = g | 18 (M120 P1); 25386 x 47121 = 4.46 GB per parity | none at 20-28 (28: 16182 x 40388 = 2.43 GB); 29: 4.75 GB, 30: 9.13 GB, not run |
| real, stage 17, line b = 0 | 18 (M120 P1) | none at 20-28 |
| real, stage 17, universal | 21 (LUPROBE21B: kappa^2 g^17 r2); 577.7 GB (parity 1) | none at 24 (1.36 GB) and 25 (2.99 GB) |

Universal sizes (32-bit dense block, one piece; `logs/calib_summary.txt`):

| D | 18 | 19 | 20 | 21 |
| --- | --- | --- | --- | --- |
| dense block | 26.2 GB | 75.9 GB | 213.4 GB | 577.7 GB |

| P | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dense block | 1.36 | 2.99 | 6.42 | 13.5 | 27.9 | 56.5 | 112.7 | 221.3 | 428.2 | 816.9 | 1538.5 GB |

**Reading (heuristic extrapolation from two models, not a result).**
- Line degree, in P against D: 26 vs 14 and 27 vs 15 in the models, i.e. P = 2D - 2 or 2D - 3. For the real lines
  (D = 18) this predicts P = 33-34. Consistent with that, nothing appears up to 28.
- The universal gap is 3 (model 1) and at least 4 (model 2) in P, against 3 in D. In both models the universal
  degree is P = 2D - 5 or more (29 vs 17; 31 or more vs 18), which for D = 21 gives P = 37.
- Prediction for the real universal problem in P: degree about 36-38, a block above 1.5 TB. D = 21 needs 578 GB.
- **Best case allowed by the data:**
  - Suppose the real lines had forms at P = 29 or 30 and the gap were 2-3. Then the universal degree would be 31-33,
    i.e. 0.22-0.82 TB against 0.58 TB for D = 21: not clearly cheaper.
  - In the model where P wins (all t = 0), it wins by a factor of 1.6 in the block, and only there.

**What was not done:** P-degrees above what 4 GB allows: the real lines at 29 and more, the real universal problem
at 26 and more, model 2's universal problem at 31. The request is `cluster/README.md` (PLINE, PUNIV), not submitted.

## 4. What this means for CERT21D

- Degree 21 is needed in M120's weights, mod p: K = 0 at 18, 19 and 20 in both parities (LUCERT18, LUCERT19,
  LUCERT20B), and K_21 of dimension 82 with kappa^2 g^17 r2 (LUPROBE21B; `rounds/R13/JOBS.md`). The parabolic weights
  offer no smaller identity within what was probed, and the calibration predicts a larger one. A lower-degree
  certificate in the P weights is not a realistic replacement for CERT21D.
- In M119's presentation (not M112's) the relation Phi shows that the D-degree of a universal identity is never above
  its P-degree. Whether P's smaller pieces win there is not tested (M119's numerators are stage 10, part (i)). Switching
  presentation for (ii-a)(b) is a different question: M119's exporter at stage 17 does not exist.
- CERT21D stays the route for (ii-a)(b). If it fails for resources, the levers are M120's (32-bit LU, checkpoints of
  the LU; M120 result.md Section 9 item 1) and M123's `dixon_wide.c` 32-bit solve mode (M123 result.md Section 12),
  not the weights.

## 5. Evidence levels

- **Exact** (`compare.py`, exact integer and rational arithmetic on the pinned exports):
  - the weights of every unknown in both gradings, from the monomial readings;
  - the degrees and homogeniser exponents;
  - the evenness of all P-defects (on M119 and on M112's three exports);
  - the 45136 odd kappa powers under D;
  - the lattice ranks;
  - P - D != 0;
  - the identity D^_i = Phi^* P^_i (from equal degrees and P >= D).
- **Exact readings of definitions, not computations:**
  - M120's weights are the dilation and kappa is the curvature (M112 PROOF.md Sec. 1-2, `maccert.weight`, Table
    tab:dictionary);
  - M119's a_kj convention (AX_COMPUTATION.md).
- **CLAIM (heuristic, as its referee graded it):** that M123's grading is the parabolic scaling. Step 1's verdict does
  not use it: in M119's coordinates nu = (5,4,3,3,2) is M123's exact grading. Step 2 does use it, to transport the
  weights to M112's unknowns.
  - Had the transport been wrong, Step 2 would have probed some other weighting compatible with the z-parity, not
    M123's.
  - The transport agrees with M119's five jets by construction. A check through an explicit dictionary of the
    unknowns would need a new elimination; not done.
- **CLAIM (mod 2^31-1, one prime):** every K_N in Section 3. The sizes are exact counts.
- **Heuristic:** the extrapolation to the real universal degree (36-38) and the best case (31-33).
- Internally checked only; no referee yet.

## 6. Files

- `compare.py` (Step 1) and `logs/compare_log.txt`.
- `pprobe.py` (Step 2).
- `odd_batch.sh` and `calib.sh` (the exact runs), and `logs/` (one log per run plus the two summaries).
- `cluster/README.md` (the request, not submitted).
- `BRIEF.md`: a stub, which `swarm/sw` needs in order to accept the ID.
- Work directories: `scratch/` (dixon binaries; deletable).

## 7. Notes outside the task

- `swarm/sw run` refuses an ID without `swarm/<ID>/BRIEF.md`. A lane started without a brief writer (as this one) has
  to write a stub first.
- M120's `luprobe.py` allocates the dense block over all monomials of the degree, including columns that no row
  meets. At P-degree 24, 60% of the columns are such zero columns (53327 of 132161 are met); at D-degree 18 about 4%. Dropping them is free and
  matters for weightings with heavy generators.
