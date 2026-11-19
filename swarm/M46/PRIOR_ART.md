Last updated 2026-11-19 02:24 by the prior-art checker of M46 (Claude Opus 5.5)

# M46 prior-art check: generic validity of (AX)(i), the hypothesis at infinity

Read: the brief, M42 and M43 (`result.md`, `theorem.md`, `REVIEW.md`), `cluster/core10_sym.py`, the CORE10 log and
summary, STATUS, K18, K20, K41, K42, K47. Checks were run in `.../scratchpad/prior_M46/` (`bt10.py`, `rank10.py`,
`rank_iso.py`, `symfaces*.py`, `run.sh`). They used cores 16-19, each run took under 9 min and 0.2 GB, and all
processes have ended.

## Closest earlier attempts

- **M42**: Lemma 1, the symbolic stage-9 core, and the exact B-faces C1, C5, O*. Six components at four rational
  points (mod p). Syzygy rounds were computed only AT p0 and do not lift (REVIEW verdict 7). Its sink evidence is void
  (K47).
- **M43**: (a) is exact. Lemmas 2 and 3. C5 is cleared over p0. The round-1 bad set has five pieces (exact at three
  points). Only one regime each was analysed at O* and z5. The h0 = s0 escape goes to z5 (numerical).
- **CORE10**: the symbolic stage-10 core; the summary holds only the B-top forms.
- The brief takes over M43's referee open ends 1-3. Weight scans and MV reformulations are correctly excluded (K41).

## Premises of the brief (checked)

- **(c) holds as the referee restated it, on all of U.** `core10_sym.py` accepts a pivot only if the row has degree 1
  in its unknown, the coefficient involves only the parameters, and the coefficient is non-zero at p0. All 18 pivots
  are constants times monomials in h0, g0, s0, and the guards are g0, s0 and h0 only. The order is the same as in
  Prop 1. s6v is never eliminated and occurs in none of the 19 derived polynomials (the "pass 10 vars" line). So
  X10 = X10' x A^1 over U, where X10' = V(F, G_sym). One engine; its stage-9 part reproduces M42's ACCEPTED core.
- **(b9) is sufficient, not "the last hypothesis".** Given (a) and (c) on U, M42 Lemma 1 applies to X10' directly. The
  exact remaining condition is (b10): the closure of V(F, G_sym) in U x P(1, B) has no point at infinity over p0. This
  is equivalent to "p0 is not in cl(E)". (b9) implies (b10).
  - (b9) itself is probably true. It is equivalent to two statements: the generic stage-9 degree is 536 (536 at 142
    random points, CLAIM), and no non-dominant component reaches infinity over p0. So the risk lies in the proof, not
    in the truth.
- **Stage 10 does not shrink the special set.** Checked here, exact over Q (sympy): the Jacobian of all 19 B-tops has
  rank 2 at z5, O*, z_axis, z6 and C1 n C5 at p0. This is the same as for the 5 stage-9 rows. The same holds at
  (3, 5, 7) and (1, -2, 1), where z5 has rank 1. The rank is 3 only at generic points of C1.
  - So a Lemma-3-type stage-10 round can remove at most C1. M42's "stage-10 round 1 leaves O* and C1 n C5" is a round
    at p0 that does not lift.
- **The 14 stage-10 B-tops vanish identically, for all p, on C1, C5, O*(p), z5(p) and C3(p).** Exact (flint
  substitution, `bt10.py`, 10 s). All 19 generic B-degrees are attained at p0.

## What is new

The symbolic step (persistence), the stage-10 residual along C1, and z5 with p symbolic. A check run here also gives:
- **C3(p) = z5(p) with h0 replaced by s0** = {s1 = -2 ni2, s2 = 2 ni2^2/s0, nr2^2 = -s0 ni2/2,
  nr3 = -2 nr2 ni2/(3 s0)}. It is an isolated B-orbit of all 19 B-tops for all p (exact). C3 = z5 iff h0 = s0.
- At (1, -2, 1) V(in_B F) has five components instead of six (Singular over Q, 16 s). The likely h0 = s0 mechanism is
  therefore that the isolated orbit C3 collides with z5 on C2. This is the positive control of step 3.
- The B-face Jacobian has rank 4 at C3(p0) and at C4(p0): the rank-4 variant of Lemma 3 applies there, but its proof
  is not written.
- C4 is also missing at (1, -2, 2), which lies on none of M31's drop planes. Its family and degeneration locus are
  unknown.

## Expected failure mode

Steps 1-2 are cheap and will leave five rank-2 points (z_axis, O*, z6, z5, C1 n C5) at stage 9 and at stage 10 alike.
- Each needs a weighted local analysis covering all regimes, uniform in p (coefficients that vanish at p0 tracked to
  first order in p - p0).
- O* is a triple point with four boundary branches and survived M42's rounds 1-4.
- K41: weights and rounds have run out twice at exactly these points. The likely end is "z5 understood, O* open".

## Cheapest decisive first test

- **Done here (2 min):** the rank test above. It settles in advance that step 2 can gain only C1.
- **Persistence:** Singular `minAssGTZ` of the B-faces over Q(h0, g0, s0), and over Q(t) on p0 + t(2, 3, 5), gave no
  answer in 540 s each. At a rational point it takes 16-35 s. So interpolate and verify: fit the components at rational
  points and verify them by substitution into the symbolic B-tops (seconds; done for C3).
- **The decisive gate (at most 1 h):** the z5 positive control. With C3(p) explicit, the local equations at z5 on the
  line (1, -2, s0) must give a branch with sigma ~ (s0 - h0)^2 exactly at s0 = h0. If the method cannot reproduce this
  known escape in two weighted levels, it cannot certify O*.

## Recommendation

Launch with the changes below, time-boxed (about 6 h). Stop rules:
- **Gate A (2 h):** persistence of C2, C4, C6 and the rank-4 determinants at C3, C4; the stage-10 residual along C1.
  Write the exact list of uncleared points.
- **Gate B:** the z5 control within two levels, else stop.
- **Then O*:** two levels; stop if a new regime opens at level 2.

## Corrections to the brief

1. Question: state the target as (b10), which is equivalent to "p0 is not in cl(E)" given (a) and (c), with (b9) as a
   sufficient condition. Restate Lemma 3 for the 19 rows (J0 is 19 x 4).
2. (c): the pivots are non-zero on all of U, not only near p0; cite the log lines and the "pass 10 vars" line for s6v.
3. Step 1, data: the CORE10 summary has B-tops only. The full stage-9 core is M42 `runs/coresym_L9.json.gz`. Step 2
   needs L_{.,1}, so the orchestrator should copy `coresym_L10.json.gz` from the cluster before launch.
   - A local regeneration dies under `swarm/sw`'s `ulimit -v` of 3 GB (M42 `runs/coresym_L10.txt`), although the
     cluster RSS was 1.8 GB. Alternatively allow one run with SW_MEM_GB=6.
4. Step 1, method: interpolate and verify, not a parametric `minAssGTZ`. Include C3(p) and the C4 anomaly at
   (1, -2, 2).
5. Step 2: expect the rank-2 points to survive. Its content is C1 plus the rank-4 test at C3 and C4; write the proof
   of the rank-4 variant.
6. Step 3: frame the positive control as the collision of C3 with z5; it needs uniformity in p, not a fixed p.
7. Deliverable: (b9) or (b10). Add Gates A and B above as explicit stop rules.
