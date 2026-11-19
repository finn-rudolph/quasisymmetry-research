Last updated 2026-11-19 01:53 by the referee of M43 (Claude Opus 5.5)

# M43 review (round 8): generic validity of (AX)(i): exact slice, reduction to stage 9, infinity

I read in full: MISSION.md, PRIOR_ART.md, result.md, theorem.md, NOTES.md, `cert_slice.py`, both checkers, `bad1.py`,
`resid_c5.py`, `dir211.py`, `zpt2.py`, `esc_num.py`, `esc_match.py`, `cluster/`, and M42's theorem.md and REVIEW.md.
Reruns were made on a scratch copy (`.../scratchpad/ref_M43/`), cores 16-19, every run under 0.7 GB; all my processes
have ended. My scripts are not in git: `mine/esc_check.py`, `match2.py`, `symvsp0.py`, `symfibre.py`, `l9vsl10.py`.

## Verdicts

1. **Prop 1 (exact slice in the M31 model).** The 53 raw stage-<=10 conditions of (AX)(i) at p0 = (1, -2, 3/2)
   (24 unknowns) have no common zero over C: 1 = sum a_i g_i over Q. **ACCEPTED (exact).**
   - `cert_slice.py 32003 all` regenerated the cofactors bit for bit (sha256 d6a338b9...0da3f; 161 s, 0.64 GB). It
     gives 2494 terms and 10343 digits.
   - `check_cert_flint.py` (11 s) and `check_cert_singular.py` (155 s; PIVOT_OK, PROP_OK, IDENTITY_OK all 1, no
     error lines) both verify the certificate. With `--fault`, flint prints False and Singular prints IDENTITY_OK 0.
   - The logic holds: every derived row is h(v) - h(-f0/c), so it lies in the raw ideal. The Singular leg is off
     python-flint and qslib. Common mode: the exporter and M42's slice file, which both checkers re-derive from the
     raw rows.
   - It is the M31/M42 system: `slices.py` builds (i) as `QEng(10, h, g, s)`, the same call as the checkers.
   - Referee addition (needed by Lemma 2, not stated by the lane): the result also holds for the fibre over p0 of the
     symbolic family. The symbolic export has 55 rows. Its c-jets are eliminated with other pivot rows, so six
     stage-10 rows differ from the 53-row p0 export. With the certificate's substitution sequence applied to the
     specialised symbolic rows, 15 g_i appear up to scalar. g5, g11 and g16 are exact Q-combinations of derived rows
     (each with T[2,3,0] and T[4,1,0]; `symfibre.py`, 95 s). So 1 lies in the ideal of the fibre.
2. **Lemma 2** (theorem.md Sec. 2): (a) + (b9) + (c) imply that p0 is not in cl(E), so E lies in a proper Q-closed
   subset. **ACCEPTED as a conditional statement, after the restatement of (c) below (Errors 1-2).** Hypothesis (c)
   is open (CORE10); (b9) is open.
   - I read the proof line by line; it is right. pi(Z9 n {x0 = 0}) is closed by properness. X9(p0) is finite because
     it is proper and affine. Finiteness over an open set N2 follows from upper semicontinuity. The x_n are bounded,
     the eliminated jets are bounded, and a limit point in X10(p0) contradicts (a).
   - Field and topology are right: complex points and Euclidean sequences, and E is constructible, so its Euclidean
     and Zariski closures agree. The closure is taken in U x P(1, B), and cl(E) is defined over Q. The conclusion is
     the same as M42 Lemma 1's; it is reached directly, not through Lemma 1's hypothesis (they are equivalent).
   - Two links checked here: (i) the 37 stage-<=9 rows of the symbolic L = 10 export are identical (labels and
     polynomials) to the L = 9 export, from which F was derived (`l9vsl10.py`, 91 s); (ii) s6v is a free direction
     for all p (Error 1).
3. **Lemma 3** (first residual at a rank-3 point of a persistent boundary component): **ACCEPTED.** I re-derived the
   key step: on M, d/dsigma (c^T Phi) at sigma = 0 equals c^T L_1 + c^T J0 dS/dsigma = c^T L_1. Persistence is needed
   and is stated. The rank-4 and nr2 = 0 variants (remark after the proof) are not proved.
4. **C5 over p0 is not in Z9, except at O*, z_axis and C1 n C5** (Fact 2). **ACCEPTED (exact).**
   - Rerun: `resid_c5.py 1,-2,3/2` (10 s), identical output. Rank 3 off I2 (I2 + 16)^3; first residual
     2304 (I2 + 16)^4.
   - Persistence of C5 is exact (M42 2.2(b)), and Lemma 3 applies.
5. **The round-1 bad set at infinity has five pieces: z_axis, O*, z6, the curve C1, the orbit z5** (Fact 1).
   - Grade: **exact at p0** (my rerun of `bad1.py`, Singular char 0, 46 s, identical components); at (1, -2, 1) and
     (3, 5, 7) exact per the lane (not rerun); for all p **CLAIM**.
   - Clearing anything with it needs persistence. Persistence is open for C2, C6, C3 and C4, and the rank-4 test at
     C3 and C4 is not done.
6. **Local analysis at O*** (Fact 4). Weight (2, 1, 1): a hidden syzygy, then the initial system is [1].
   - Grade: **exact at the stated points** (I reran `dir211.py` at p0: 8 s, identical). It covers one regime, and the
     a = 0 boundary only where the restricted forms are non-zero. Other branches and uniformity in p are open; not
     decisive.
7. **The h0 = s0 escape goes to z5, not O*; M42's sink evidence is void** (Fact 5, result row 7). **Numerical,
   confirmed.**
   - Own evaluation of the symbolic core with 60-digit Newton (`esc_check.py`): from the lane's msolve roots, the
     escaping root converges at eps = 1e-2, 1e-3, 1e-4 (relative residual <= 1e-60, moves <= 2e-20).
   - Chart values: sigma = 4.32e-5, 4.56e-7, 4.58e-9 (proportional to eps^2); S - z5 = (0.011, 0.0010, 0.0001) in S1
     (proportional to eps).
   - Greedy matching of the 70 real roots across eps (`match2.py`): the only root whose B-norm grows like eps^-2 is
     this one. Two more roots move but converge (B-norms 4.5e3, 1.0e4, 1.17e4 and 2.8e3, 1.95e3, 1.90e3).
   - M42's root (B-norm 1.74e10) agrees to 5 digits from eps = 0.1 to 1e-4 (`runs/esc_track.txt`), so it does not
     escape.
   - Scope: one point (1, -2, 1) of the plane. msolve itself was not rerun.
8. **z5: rank J0 = 2 at p0, rank 1 at (1, -2, 1); the (2,1,1)-initial forms at p0 have no common zero with
   sigma != 0.** **Exact at those points** (`zpt2.py` reran, 6.5 s; at (1, -2, 1) it stops at its rank-2 assertion,
   as expected). The regime along 7a = 2b is open.
9. **Mod-32003 subsets** (row 9): **CLAIM (one prime)**, not rerun, not used.
10. Steps 5-6 of the brief (theorem, assembly) were not reached; no grade.

## Errors and overstatements

1. theorem.md l. 68-70, (c): "no other raw unknown is unbounded on X10 near X9(p0)" is false as written, because s6v
   is free.
   - Correct statement, checked here on the symbolic raw rows: s6v occurs only in D[1,0,5], D[3,0,3] and D[5,0,1],
     with parameter-only coefficients. Its column is a combination of the a7v and ni7 columns for all p (the 3x3
     determinant is identically 0; the a7v/ni7 minor is -13005619200 g0^5 s0).
   - So X10 = X10' x A^1 over U, and s6v may be set to 0, as the proof does.
2. theorem.md l. 68-70 and 85-88: the stage-9 eliminations contain s5v, which is itself one of the w. So "four rows
   linear in w with a 4x4 matrix M(p, x)" is circular.
   - The sentence "on X9(p0) the coefficient matrix does not depend on the path" is unsupported and should go.
   - Restate (c) as follows: there is a triangular elimination of the 18 non-core unknowns other than s6v. Each pivot
     row is linear in its unknown after the earlier substitutions, with a coefficient non-zero at (p0, x) for all x.
     At p0 this holds with constants (both checkers); CORE10 decides it near p0.
3. result.md l. 24: "(c) holds along the slice at p0". (c) is a statement near p0. Correct: "pivots are constants at
   p0 and parameter monomials on M42's referee line; (c) itself is open".
4. theorem.md l. 25 ("Equivalently X10(p0) is empty"): add that the 53-row p0 export and the fibre of the 55-row
   symbolic export generate the same ideal (both eliminate all c-jets with pivots invertible at p0; verdict 1, referee
   check).
5. theorem.md l. 117, `bad1.py`: J is taken in the columns (s1, s2, nr2, nr3), so the ni2 column is dropped.
   - Where ni2 != 0 this is the chart rank; elsewhere it gives a superset of the bad set. That is conservative, but it
     is not documented.
6. result.md row 7 and theorem.md l. 137: "the drop plane h0 = s0 escapes to z5" is shown on one line through one
   point of the plane; say so.

## STATUS changes

In `rounds/R8/STATUS.md`, table "Finite statements", row (AX)(i):
- "Exact over Q": replace `one point (h, g, s) = (1, -2, 3/2)` with `one point (h, g, s) = (1, -2, 3/2), in X29's
  model and in the M31 model (M43 Prop 1: certificate 1 = sum a_i g_i, flint + Singular checkers, rerun by the
  referee)`.
- "Missing": replace `M42 Lemma 1 (ACCEPTED) reduces it to properness of the stage-10 family at p0 = (1,-2,3/2),
  blocked at one orbit O* at infinity (B-face structure exact for all p, rest CLAIM mod p; swarm/M42/REVIEW.md)`
  with `M42 Lemma 1 + M43 Lemma 2 (ACCEPTED as conditionals; (a) exact) reduce it to (b9): the closure of the
  symbolic stage-9 core in U x P(1,B) has no point at infinity over p0, plus (c) pivots of a7v, ni7, nr7, s5v near
  p0 (cluster CORE10). (b9) open: C5 cleared exactly over p0 except O*, z_axis, C1 n C5; round 1 fails at z_axis, O*, z6, C1, z5 (exact at 3 points);
  persistence of C2, C6, C3, C4 unknown (swarm/M43/REVIEW.md)`.

Open questions, Q2: replace `Generic validity: obstruction O* (M42).` with `Generic validity: reduced to (b9) at p0
(M43); the h0 = s0 escape goes to the orbit z5, not O* (numerical).`

No change to the main implications.

## KNOWLEDGE entries

### K47. A large root is not an escaping root
- Lesson: To find where solutions escape near a drop locus, follow one root across at least three eps and check that
  its B-norm grows like eps^-k. Taking "the largest root" at one eps can pick a static huge root. M42 did that: its
  "escape to O*" was a fixed root of B-norm 1.74e10; the real h0 = s0 escape goes to the orbit z5.
- Scope: stage-9 core of (AX)(i) on p = (1, -2, 1 + eps), eps = 1e-2 to 1e-4; other drop planes not tracked.
- Evidence: numerical (msolve roots, 60-digit Newton by the referee). Source: M43 `esc_num.py`, `esc_match.py`,
  `REVIEW.md`; added 2026-11-19 by the referee of M43

### K23 (addition to "what worked")
- (e) Restricted-support lift: take the cofactor supports from a Singular `lift` mod p, then solve the restricted
  linear system exactly over Q (flint, Dixon) and verify. M43: 18 polynomials in 5 variables at p0, a 2913 x 3071
  system, 70-160 s, where Singular `std` over Q gave no answer in 600 s (M43 `cert_slice.py`).

### K41 (update of scope and reopen)
- Add to Scope: the reduction to stage 9 (M43 Lemma 2) and an exact local residual lemma clear smooth persistent
  boundary curves (C5 in 10 s). Round 1 fails at five pieces (z_axis, O*, z6, C1, z5), and O* is not the h0 = s0
  sink.
- Reopen if: the symbolic B-face decomposition shows that C2, C6, C3 and C4 persist, and the local tests at the
  special points can be made uniform in p.

## Open ends

- **Pending:** cluster job CORE10 (29613032, symbolic stage-10 core, 64 GB / 4 h), with no OUT row yet. It settles
  (c) and gives G_sym. Its script is a faithful copy of M42 `core_sym.py`, plus logging.
- **Is a follow-up lane on (b9) worth it?** Only as a short, time-boxed lane, and only after CORE10 returns.
  - Generic validity does not close Q2: Theorem 1 needs all parameters.
  - (b9) at stage 9 has five special pieces plus four persistence questions. With G_sym, M42 Lemma 1 can be applied
    to X10 directly: at p0, stage-10 round 1 leaves only O* and C1 n C5 (M42, mod p). That is the smaller problem.
- **Order of work for such a lane:**
  1. (cheap, decisive for the method) Find the minimal primes of the five symbolic B-faces over Q(h0, g0, s0), or on
     a line through p0 with a properness check, to settle the persistence of C2, C6, C3 and C4.
  2. Rerun `bad1` exactly at p0 with all 18 slice polynomials, to see which pieces fail stage-10 round 1 over Q.
  3. The local analysis at z5 along 7a = 2b, with p symbolic. It must produce the factor h0 - s0 (the positive
     control). If not within two levels, stop.
- **Alternative route (b9 by degree):** (b9) is equivalent to: the generic degree of X9 over U equals deg X9(p0)
  over C (536), and no non-dominant component reaches over p0. That needs an exact upper bound on the generic degree,
  i.e. a symbolic Gröbner basis or eliminant. Its cost is unknown.
- Sinks of the other three drop planes: not located.
