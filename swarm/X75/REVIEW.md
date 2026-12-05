# Review of X75: algebraic (R5) at level five

Referee, 3 Dec. Read: `BRIEF.md`, `result.md`, `NOTES.md`, `BRIEF_NOTES.md`, every proof file named in `result.md`,
and the scripts behind the decisive steps. The secondary orbit-closure files were read in part. Graph facts consulted:
[4033d044], [58f63063], [90f798f4], [145cd31a], [d5aef20e], [8af2d63b]. Scripts and logs of this review are in
`review/`. Nothing was committed and the graph is unchanged.

**Summary.** The main theorem holds as a reduction to X73's pole table [58f63063]:

- all three pole types are excluded at all constants;
- the decisive steps were re-derived or cross-checked in two own engines, from the raw rows on;
- **no error was found.**

The overall grade is **accepted in outline**, and only because of two inputs:

- X73's table [58f63063] is itself accepted in outline;
- the hF = 0 face classification (`alt1_zero_faces.py`) was rerun and checked at five sample decay orders, but not
  re-derived on its whole parameter range.

Every exclusion proof built on these inputs is ACCEPTED.

## Verdicts

Evidence terms used below:

- **Own engine** means review code written from the referee's own derivation of the frame and jets. It shares only
  the row files `swarm/X64/polys/C3.txt` and `swarm/X73/brief/res_L45.json` with the lane, and X73's referee
  confirmed those rows independently.
- **Mod p** results are CLAIM-level by COMMON.md when they stand alone. Here each one cross-checks an exact
  rational certificate of the lane.
- **Rerun** means the lane's command was run on the same checkout. "Identical" means identical apart from the hash
  and timing lines.

### 1. Main theorem: algebraic (R5) at level five

**Statement.** Every solution of levels <= 5 with w0 != 0 has constant curvature, and is therefore Killing, if:

- its orbit in the frame quotient is algebraic;
- either the data are real, or the data are complex with independent bars and k = K Kb not identically 0.

This holds at all twelve constants.

**Grade.** Accepted in outline.

**Argument.** The argument is correct:

1. A nonconstant k is a rational function on the compact normalization of the orbit, so it has a pole.
2. X73's table lists every possible pole.
3. Each entry is excluded (verdicts 3 to 7).
4. The constant-curvature theorem [90f798f4] (ACCEPTED) then gives Killing.

Zeros of k need no analysis: a nonconstant rational function always has a pole. The real case meets the
hypothesis K Kb not identically 0 automatically, because w0 = -2i(g Kb - gb K) vanishes when K = Kb = 0.

**Scope.** As stated in `result.md`. "All constants" is genuine: every check below keeps the constants symbolic,
apart from what the pole table itself fixes.

**Missing for ACCEPTED:**

- ACCEPTED for [58f63063]: X73's referee asked for an own recomputation of the leading faces;
- an independent re-derivation of the hF = 0 face classification on its whole range of decay orders r.

### 2. Arclength lemma (`arclength.md`)

**Statement.** At an alternative-2 place of an algebraic orbit:

- complex arclength sigma is a local parameter (the ramification index is n = 1);
- the Bishop state lies in C((sigma));
- K ~ 1/sigma and k ~ -4/sigma^2.

**Grade.** ACCEPTED.

**Evidence.** Proof read line by line. The Kovalevskaya exponents -1, 0, 0, 1, 1, 2, 2, 3, 4 are integers, and the
flow's denominators are monomials in K, Kb, Q, Qb, so the formal Puiseux solution has no fractional powers.

### 3. Alternative 2 excluded at level 5, all constants (`alt2.md`, `alt2_certificate.py`)

**Grade.** ACCEPTED.

**Evidence:**

- **Rerun.** `swarm/sw run X75 swarm/X75/alt2_certificate.py` gives an identical transcript (17 s); all six
  identities satisfy I A = 1.
- **Raw rows, independently.** `review/alt2_rows_compare.py` builds every jet from my own derivation of the moving
  frame. That derivation gives:
  - Q^F = (a - l/2 - i tau)/2 and Qb^F = (b - l/2 + i tau)/2;
  - the slope equation D x = hF - x^2 + beta z/k;
  - w0 = -4 i beta.

  It agrees with the lane's `Expansion(n).row` coefficient by coefficient for all 13 rows (C3 and the 12 rows of
  res_L45) through relative order 10: 0 mismatches. This settles the "raw harmonic signs" the lane asked the
  referee to check.
- **Without the projection step.** `review/alt2_direct_modp.py` sends the lane's raw coefficient equations,
  after the lane's constant-slope substitutions, straight to msolve with the nonzero guards. The cases are:
  - chart X = 0, beta = 1;
  - chart X = 1 with b != 0, split into Z = 0 and Z != 0.

  All three cases give the unit ideal mod 65521 and mod 65519. This bypasses `project_pole.py` (minors,
  resultants, gcd and the four factor identities), the step whose guard substitution the lane flagged for review.
- **What did not run.** A direct Groebner basis of my own Bishop-frame system (`review/pole_bishop.py alt2`) went
  above 3 GB at N = 6. A level-4-only control was also killed for memory. Neither verdict depends on them.

### 4. Alternative 3 excluded (`alt3.md`, `alt3_certificate.py`)

**Grade.** ACCEPTED.

**Evidence:**

- **Rerun.** Identical transcript (12 s).
- **Own twisted-Bishop engine** (`review/pole_bishop.py alt3`). In sigma it uses:
  - K ~ sigma^(z0-1) and Kb ~ T sigma^(-z0-1);
  - q0 = (2 - z0)/(2T) and qb0 = T(2 + z0)/2;
  - the twisted derivative D(sigma^(a z0) f) = sigma^(a z0)(f' + a z0 f/sigma).

  T is fixed at X73's three residues. omega_F and the lower relations of the table are **not** imposed, so the
  check is more general than the table.
- **Zero-spin residues.** At T = -9 and T = 583/5 (N = 6) the ideal is the unit ideal over Q, lift-verified:
  `review/alt3_T-9_N6_Q.txt` and `review/alt3_T583-5_N6_Q.txt`.
- **Spinning residue.** At T = -57904/3711 with z0^2 = 119795/3711 the ideal is the unit ideal mod 65449 at both
  roots (676, 64773) and mod 65447 at both roots (19803, 45644): `review/alt3_spin_N6_p*.txt`.
- **Control.** At N = 4 and 5 the ideal is not the unit ideal (`review/alt3_T-9_N4/N5_msolve.txt`). The
  contradiction appears exactly where the lane says it does.
- **Input taken from the lane.** The Laurent (twisted Laurent) form of the series comes from the lane's indicial
  argument, which was rerun and read.

### 5. Alternative 1 with hF != 0 (`alt1.md`)

**Grade.** ACCEPTED.

**Evidence:**

- **Reruns.** All lane certificates rerun identically (about 1 s each): `alt1_r1q`, `alt1_r2q`, `alt1_s43n6`,
  `alt1_s2q4`, `alt1_s2frac2`, `alt1_s2frac5`, `alt1_indicial1/2`, `alt1_fastspin`.
- **Own Frenet engine** (`review/alt1_frenet.py`). It uses the Frenet section K = Kb = k^(1/2), the derivation
  D = -(l/2) t d/dt and series in s = t^(1/d).

  It allows **every** power of s; the lane sets the coefficients outside its semigroup to zero. Every row is gauge
  homogeneous (weights checked), so the Frenet evaluation is legitimate.

  All of these cases give the unit ideal mod 65521 and mod 65519:

  | case | R | Z | d | N |
  |---|---|---|---|---|
  | bounded spin | 1 | – | 1 | 6 |
  | bounded spin | 2 | – | 1 | 6 |
  | square-root spin | 4/3 | +2 | 1 | 6 |
  | square-root spin | 4/3 | -2 | 1 | 6 |
  | square-root spin | 2 | free, nonzero | 1 | 4 |
  | square-root spin | 2 | ±1 | 2 | 8 |
  | square-root spin | 2 | ±2 | 5 | 20 |

  Logs: `review/alt1_runs.log` and `review/second_prime.log`.
- **Controls.** At N = 3 the bounded cases are not the unit ideal.
- **Other denominators.** The indicial step restricts the denominators to d in {1, 2, 5}. Additional
  denominators were tested directly: see "Denominator samples" below.

### 6. Alternative 1 with hF = 0 (`alt1_zero.md`, `alt1_half.md`, `alt1_rone.md`)

**(a) Corner r = 1/4, q = 1/2.** ACCEPTED (exact, independent).

- `review/alt1_corner_faces.py` computes the initial faces in my engine:
  - all corrections x_i, l_i (i <= 12) are kept symbolic;
  - z is defined by the slope equation;
  - the faces are the binary-form contractions H3_p and H4_p with the lane's coefficients. In the symmetric Frenet
    section they need no k-shifts.
- The first nonzero coefficient of each of the 24 series contains no correction symbol.
- After the lane's two profile solves, all 14 of the lane's "fixed" polynomials agree **exactly**
  (ratio 1) with mine. My W, P and H3_3 become zero after the solves, and the lane prints no line for those three.
- With all faces and the guard ib X (4X - L) = 1, the ideal is the unit ideal over Q in L, X, ib, lFF, mFFF and
  omega_F, lift-verified (53 s): `review/alt1_corner_faces_hzero.txt`.
- My earlier direct series test at N = 8 was not the unit ideal (vdim 76) and N = 12 exceeded 3 GB. The faces sit
  at relative order 9 to 10, so those runs were simply too short. They are not a contradiction.

**(b) r = 1/2 ("two rows give beta^2 = 0").** ACCEPTED.

- The lane's exact transcript reruns identically.
- My engine gives the unit ideal mod 65521 and mod 65519, with guard X != 0 and, separately, L != 0 (N = 7).

**(c) r = 1 (three exact unit identities).** ACCEPTED.

- The lane's argument goes through limits and makes no series assumption; its certificate reruns identically.
- My series check (p = 2, guard X != 0 or L != 0, N = 6) gives the unit ideal mod both primes. It covers integer
  steps of t only, so it is a partial cross-check.

**(d) Face classification: r is in {1/4, 1/2, 1}, hFF = hFFF = hFFFF = 0, and q = 1/2 at r = 1/4.** Accepted in
outline.

- `alt1_zero_faces.py` and `alt1_zero_slow_cert.py` rerun identically.
- I read the vertex and recession-ray dominance argument and the resultants.
- Sample re-derivation in my engine at the generic stratum X L V != 0: see "Face samples" below.
- **Missing for ACCEPTED:** an own parametric-in-r recomputation of the faces of `alt1_zero.md`, at least on the
  boundary strata X = 0, L = 0 and V = 0.

### 7. Logarithmic principal balance (`principal_logs.md`, `psi_certificate.txt`)

**Grade.** Accepted in outline.

The certificate reruns identically. The argument is read: the raw scalar, trace and mixed equations force out
fractional powers and powers of log t at alternative 2. It is not needed for the main theorem.

**Missing for ACCEPTED:** an own re-derivation of the leading log-coefficient equations.

### 8. No trajectory approaches the principal balance (`principal_asymptotic.md`)

**Grade.** CLAIM.

The argument is read in outline and is the standard one:

- normal hyperbolicity of the two-dimensional equilibrium family in log time;
- variation of constants at integer eigenvalues;
- a power-log expansion, then verdict 7.

**Missing:** a line-by-line check of the decay estimate. Also missing is the passage from the intrinsic sector
limits to the Bishop limit (the choice of branch of t, and the convergence of exp(int i tau)).

### 9. Orbit-closure restrictions (`orbit_closure.md`, `height_projections.py`, `mixed_velocity.md`, `velocity_ends.md`, `regular_position_prime.md`)

**Grade.** CLAIM.

**What was checked:**

- **Reruns.** These transcripts rerun identically: `height_projections`, `position_curve curve`,
  `regular_position_prime` and `velocity_boundary_hilbert`.
- **One label differs.** `height_projections.py --projective 7 --prime 65537 --first 1` reproduces
  `position_projective_positive.txt` except for the label word "ordinary top" in line 1. The committed transcript
  predates a label edit; the numbers are identical. The command that produces it with `--first 1` is not written in
  `orbit_closure.md`.
- **The transfer principle is valid as stated.** Finite-prime lengths become characteristic-zero bounds by upper
  semicontinuity of fiber length on proper (projective) families. The lane itself stresses that the principle fails
  for affine families. The specific hyperplane a + 2u + v + 3z = 7h bounds the generic one by the same
  semicontinuity.

**What was not checked:**

- the bound 5547;
- the degree bound 23 (21 when omega_F = 4);
- the dimension bounds 2 <= dim S <= 3;
- the dimension <= 1 of the upper values.

The cubic-recovery identities (DM)(A,A,B) = (DM)(A,B,B) = 0 were read, not recomputed.

**Missing for accepted in outline:** a full read of `orbit_closure.md` together with the Hilbert-polynomial and
boundary-scheme computations, and a rerun of `velocity_ends.py` (about 50 min with its lock) and
`mixed_velocity.py`.

### Face samples (hF = 0; `review/faces_samples.log`)

Each run uses the generic stratum X L V != 0 with V = X(X - rL), hF = hFF = hFFF = hFFFF = 0, and corrections in
integer steps of k^(-1/(2d)). Every correction-free coefficient up to the first one with a correction symbol is
used. The other constants stay free.

Each Groebner basis below was computed by Singular over Q and lift-verified.

| r | d, p | equations | result | variables left in the ideal |
|---|---|---|---|---|
| 1/6 | 3, 1 | 13 | unit | L, X, ib (constant-free) |
| 1/3 | 3, 2 | 20 | unit | + lFF, lFG, mFFF, mFFG, omF, omG |
| 2/3 | 3, 4 | 21 | unit | + lGG, mFGG |
| 3/2 | 1, 3 | 31 | unit | as for 2/3 |
| 1/2, first faces only, guard X L V | 1, 1 | 18 | unit | as for 1/3 |
| 1/2, first faces only, guard X only (control) | 1, 1 | 18 | **not unit**, dim 3 | |

**How to read the table:**

- The four samples off {1/4, 1/2, 1} agree with the lane's conclusion that no such decay order survives on the
  generic stratum.
- At r = 1/2 the generic stratum V != 0 dies, and the face ideal survives only once V = 0 is allowed. This agrees
  with `alt1_zero.md`: the surviving r = 1/2 branch has l ~ 2X k^(-1/2), so V = X(X - l/2) = 0.
- The control shows the method does not return the unit ideal indiscriminately.
- **Scope.** These are samples: the generic stratum only, and Puiseux steps of k^(-1/(2d)) only.

### Denominator samples (hF != 0; `review/denominators.log`, mod 65521)

Every power of s = t^(1/d) is allowed.

| case | R | Z | d | N | result |
|---|---|---|---|---|---|
| square-root spin | 2 | free, nonzero | 2 | 8 | unit (5 s, 0.6 GB) |
| square-root spin | 2 | 1 | 3 | 12 | unit |
| square-root spin | 2 | 2 | 3 | 12 | unit |
| square-root spin | 4/3 | 2 | 2 | 8 | unit |
| bounded spin | 2 | – | 2 | 10 | unit |
| bounded spin | 1 | – | 2 | 10 | not unit |
| bounded spin | 1 | – | 2 | 12 | unit (2 min, 1.3 GB) |

**How to read the table:**

- The bounded R = 1 run at N = 10 reaches only t^5. The d = 1 contradiction needs t^6, and at N = 12 the ideal is
  the unit ideal.
- These samples agree with the indicial step, which allows no other denominators.
- **Scope.** This is not a proof for all d. That proof remains the lane's exact indicial argument (rerun, read).

## Errors and overstatements

None that changes a statement. Minor points:

- `result.md`, "Evidence": "the cited computations are exact over their indicated fields". Several
  orbit-closure lengths are computed mod one or two primes and transferred by semicontinuity. That is valid for
  upper bounds (lengths at most 10 and similar), which is how they are used, but they are not exact rational
  computations.
- `position_projective_positive.txt`: see verdict 9 (label; command not documented).

## Relation to the graph

**New fact.** It settles item (b) of [4033d044] "Missing". Proposed text:

> **(R5) for algebraic orbits (X75).** Every solution of levels <= 5 with w0 != 0 whose orbit in the frame quotient
> is algebraic is Killing, at all twelve constants. This holds for real data, and over C with independent bars when
> k = K Kb is not identically 0. On the compact normalization a nonconstant k has a pole, and X73's three pole types
> [58f63063] are each excluded at level 5:
>
> - alternative 2 (k ~ -4/sigma^2, Laurent in complex arclength) by six exact rational unit identities;
> - alternative 1 with hF != 0 (bounded spin R = 1, 2; square-root spin R = 4/3, 2 with denominators 1, 2, 5) by
>   exact units;
> - alternative 1 with hF = 0, where the faces leave decay orders 1/4, 1/2, 1, by the corner unit, beta^2 = 0, and
>   three units;
> - alternative 3 at its three residues by nonzero remainders.
>
> Then [90f798f4] applies. Zeros of k need no analysis.
>
> [exact | accepted in outline] (X75 REVIEW, verdict 1). The alt-2, alt-3 and hF != 0 exclusions were cross-checked
> in the referee's own Bishop and Frenet engines (mod 2 primes; alt 3 exact over Q at the two zero-spin residues).
> The raw rows agree with the referee's moving-frame construction through relative order 10. The hF = 0 corner faces
> were re-derived exactly. Missing for ACCEPTED: [58f63063] ACCEPTED; an own parametric re-derivation of the hF = 0
> face classification. Files: `swarm/X75/result.md`, `alt2.md`, `arclength.md`, `alt1.md`, `alt1_zero.md`,
> `alt1_half.md`, `alt1_rone.md`, `alt3.md` and their certificates. Verdicts: `swarm/X75/REVIEW.md`.

**Update to [4033d044].** In "Missing", replace (b) by: "(b) settled for algebraic orbits: (R5) for algebraic
orbits (X75) [new id]". Keep (a), now narrowed by item 2 below, and (c).

**New evidence, CLAIM, no new facts proposed yet.** The graph merge may attach these to [4033d044] as notes:

1. **No trajectory approaches the principal (alternative-2) balance** at finite complex arclength, whether
   algebraic or transcendental. This rules out holomorphic sectorial ends with the alternative-2 limits.
   `principal_logs.md` is accepted in outline; `principal_asymptotic.md` is CLAIM.
2. **Transcendental counterexamples** have Zariski closure S in E_6 [145cd31a] with 2 <= dim S <= 3. Their upper
   values range over a set of dimension <= 1, which is finite when dim S = 3. Every prime divisor over k = infinity
   is invariant. The degree over the positions is <= 23 (21 if omega_F = 4). The finite truncation is order 5547.
   All CLAIM (`orbit_closure.md`; finite-prime lengths with projective transfer).

**Contradictions with the graph.** None. Verdict 9's bound "dimension <= 1" sharpens [145cd31a] (upper values of
dimension <= 4) if accepted.

## Open questions

1. Can a transcendental level-5 orbit have Zariski closure S of dimension 2 or 3 inside E_6, with Phi constant and
   every divisor over k = infinity invariant? (Rest of [4033d044] (a).)
2. Does the zero-sum residue family of `regular_position_prime.md` extend? It has c + d = 0 and
   c - d = X/sqrt(hF - X^2) at elliptic constants. Does it extend one transverse order to an actual level-5 germ?
   (The lane's idea 1; a single nonzero compatibility condition would close it.)
3. The complex strata are not touched: K Kb identically 0, and one-sided Q = 0 on transcendental orbits.
4. Can the asymptotic argument of verdict 8 be run at alternatives 1 and 3? That would exclude transcendental
   trajectories approaching those balances as well, and with them any transcendental orbit whose closure meets
   k = infinity in a polar point of these types.

## What it answers

**What the brief asked.** Primary: exclude alternative 2 at all constants. Then alternatives 1 and 3. Secondary:
work on orbits in E_6.

**What the lane did:**

- It answered the primary question completely, and alternatives 1 and 3 as well. The whole algebraic half of
  (R5), item (b) of [4033d044], is closed, up to the grade of X73's table.
- Zeros of k (the brief's fallback) turned out to be unnecessary.
- On E_6 it proved restrictions, not emptiness.

**Premise check.** The brief asked the right question. The algebraic case was the half of (R5) with a finite
structure, and closing it leaves (R5) equivalent to the absence of transcendental moving orbits in E_6.

**For (N).** (N) needs the real (R5). The only remaining real counterexample is a transcendental orbit in E_6 with
the restrictions of item 2.

## Tools and techniques

- **Moving-frame evaluation of gauge-homogeneous rows.** Evaluate the rows in any section (symmetric Frenet
  K = Kb = sqrt k, or the lane's K = 1), with jets (D ± 2 i tau)^j. Any pole type of the curvature then becomes a
  Puiseux problem in the intrinsic variables x, l, z. Reusable for every end analysis at levels 5 and 6.
- **Twisted Bishop series** sigma^(z0) f(sigma) for spinning residues (`review/pole_bishop.py`).
- **Faces through symbolic corrections** (`review/alt1_corner_faces.py`). Expand with all corrections symbolic.
  For each row or contraction, take the first coefficient that is not identically zero and check it is free of
  corrections. That coefficient is the initial face, with no Groebner basis in the corrections.

  This replaced a direct series test that needed relative order about 12 and more than 3 GB with one that needs
  4 min and 0.4 GB. It applies directly to any decay-order classification (for example X73's [58f63063] faces,
  whose ACCEPTED grade needs exactly this).
- **The lane's binary-form contractions** sum_j [y^p](1+y)^j(1-y)^(n-j) H_{j,n-j} remove the leading torsion
  powers. Without them the faces at large spin are invisible.
- **Projective semicontinuity transfer.** Fiber lengths at one prime bound characteristic-zero lengths, for proper
  families only. The lane uses it correctly and warns against the affine case.

## Important

1. **Item (b) of [4033d044] is closed (algebraic (R5) at all constants), graded accepted in outline.** The grade is
   limited only by [58f63063] (accepted in outline) and the hF = 0 face classification. Upgrading [58f63063] to
   ACCEPTED is now worth a short referee or lane task, since the faces method of `review/alt1_corner_faces.py` does
   exactly the recomputation its review asked for.
2. **(R5) now reduces to transcendental orbits in E_6, of closure dimension 2 or 3** (CLAIM bounds). That is the
   only route left to a real counterexample, and the place where (N) is decided at level 5.

## Next steps

1. **Upgrade the inputs (short).**
   - Recompute X73's leading faces of [58f63063] with the symbolic-correction faces method.
   - Recompute the hF = 0 classification of `alt1_zero.md` parametrically in r, including the strata X = 0, L = 0
     and V = 0.

   Then the algebraic (R5) fact becomes ACCEPTED. About 2-4 h, 4 cores, 3 GB.
2. **The lane's idea 1 (zero-sum boundary family).** About half a day. A nonzero compatibility condition would
   remove the only explicit surviving leading family.
3. **The lane's idea 2 (irregular divisor classification over the (c, d) plane, using the degree bound 23).**
   About a day.
4. **Transcendental orbits through polar points.** Extend verdict 8's argument to alternatives 1 and 3. Then
   combine it with the invariance of all divisors over k = infinity: a closure S that meets k = infinity has its
   polar divisors invariant, and no leaf may approach a polar point of any type. Ask whether S can then avoid
   k = infinity at all. If it cannot, k would be bounded on S, and the constant-curvature theorem plus a
   maximum-principle argument on S might finish.
5. **Level 6 as a filter on E_6 (X73 next step).** Still unexplored, and cheap to test on the orbit-closure
   candidates of `orbit_closure.md`.

## Reproduction (review)

From the repository root; times on the workstation, cores 0-3:

- `swarm/X75/review/rerun_all.sh`: all lane certificates, about 50 s in total; outputs in `review/rerun/`.
- `swarm/X75/review/rerun_secondary.sh`: orbit-closure transcripts, under 10 s.
- `swarm/sw run X75 swarm/X75/review/alt2_rows_compare.py 10`: row comparison, about 1 min.
- `swarm/sw run X75 swarm/X75/review/alt2_direct_modp.py 65521 <scratch dir>`: about 30 s.
- `swarm/sw run X75 swarm/X75/review/pole_bishop.py alt3 6 --T=-9 [--prime 0]`: alternative 3, seconds. Spinning
  residue: `--T=-57904/3711 --spin --modular 65449 --z0root 676 --prime 65449 --msolve <path>`.
- `swarm/X75/review/alt1_runs.sh` and `swarm/X75/review/second_prime.sh`: alternative 1, seconds each.
- `swarm/sw run X75 swarm/X75/review/alt1_corner_faces.py --N 12 --hzero --compare`: corner, 4 min, 0.4 GB.
- `swarm/X75/review/faces_samples.sh` and `swarm/X75/review/denominators.sh`: samples.

msolve inputs were written outside the repository; some exceed 2 MB.

## Addendum 2026-12-05: "Transverse divisors give ordinary Puiseux ends" (`orbit_closure.md`, last section): ACCEPTED

Late referee (Opus, API credits), cores 0-7. Requested as an input of X84's surface exclusion (X84 `REVIEW.md` verdict 1,
Inputs: accepted in outline there). X78 verdict 7(a) and [29f45d4d](d) state the formal-curve version of the same
step. This is a proof check; there is no new computation. The graph is unchanged.

**Statement as used.** Fix complex constants. Let S be an irreducible D-invariant subvariety of the guarded chart
(K Kbar Q Qbar w_0 != 0) with D not identically 0 on S, on which the level <= 5 rows hold in C(S), and on which
k = K Kbar is nonconstant. This holds for the Zariski closure of a moving orbit and for X84's surfaces. Let S~ be a
smooth proper model on which k: S~ -> P^1 is a morphism. Then every prime divisor H over k = infinity is invariant for
the saturated foliation of D. The section states this in all dimensions; X84 uses it for surfaces, with t = 1/k.

**Proof read line by line.** Each step was checked:
1. **Saturation.** On a smooth variety, the saturation of O D in the tangent sheaf is reflexive of rank 1, hence a line
   bundle. Its local generator v vanishes only in codimension >= 2, so v(p) != 0 at a general point p of H.
   - Invariance of H means v(u) is in (u) for a local equation u of H. It depends only on the DVR O_{S~,H} and D. So it
     is a property of the divisorial valuation and not of the model. X84 needs this: its prime is a divisorial
     valuation, which is a divisor on some smooth proper model where k is a morphism.
   - If H is not invariant, v(u)(p) != 0 at a general p.
2. **General point.** Choose p away from:
   - the other components of the divisors of the finitely many functions used (state functions, row denominators,
     guards);
   - the factor f in D = f v.

   Each of these meets H in a proper closed subset. Near p every such function is u^e times a unit.
3. **The leaf.** The leaf Delta through p is a holomorphic disc. Since v(u)(p) != 0, t = u|Delta is a coordinate on
   Delta. On Delta:
   - every function is t^e times a unit;
   - the guards are nonzero and the rows hold on Delta \ {p};
   - k = t^(-N) times a unit, with N = ord_H(1/k) >= 1;
   - D|Delta = f v(u) d/dt, and f v(u) = t^e times a unit is nonzero, so l = Dk/k is not identically 0.

   After t -> t * unit^(1/N), all functions are convergent Puiseux series in k^(-1/N), and D = l k d/dk.
4. **This is exactly the setting of the pole classification.** M137 `a_proof.md` (the ACCEPTED proof of the pole part of
   [58f63063], M137 REVIEW verdict 1) starts from "every function is a Puiseux series in k at the place, and D = l E,
   E = k d/dk, l not identically 0". It uses nothing global. So the end of Delta is of type 1, 2 or 3.
5. **The exclusions are local.**
   - Alternatives 1 and 3 (`alt1.md`, `alt1_zero.md`, `alt1_half.md`, `alt1_rone.md`, `alt3.md`) use first-exponent
     recurrences and finite-jet identities in the Puiseux field.
   - Alternative 2 needs `arclength.md`. On Delta, ord_t k = -2n, so sigma = t^n times a unit. A local square root of k
     exists. Torsion is bounded (type 2), so exp(int i tau d sigma) is a holomorphic unit and gives the Bishop lift. The
     Kovalevskaya argument (integer spectrum -1, 0, 0, 1, 1, 2, 2, 3, 4) puts the Bishop state in C((sigma)) for any n.
   - Only the last paragraph of `arclength.md` (n = 1, by a uniformizer of the global function field) is global, and
     it is not needed. `alt2.md` uses only the Laurent expansions in sigma; its line 7 says so.
   - So [c398917b] excludes the end at every choice of constants. A transverse H is impossible.

**Inputs and their grades:**
- the pole part of [58f63063]: ACCEPTED (M137 REVIEW verdict 1);
- [c398917b]: ACCEPTED (this review's verdicts 2-6; for h_F = 0, M137 REVIEW verdict 2);
- `arclength.md` without its last paragraph: ACCEPTED (verdict 2).

The X84 referee's "accepted in outline" and X78's "inherits the grades of [58f63063] and of X75's verdicts 1-6" were
set before M137 upgraded those inputs.

**Grade.** The reduction: **ACCEPTED**, for prime divisors over k = infinity, at all constants (so h_F != 0 as X84
needs, and h_F = 0 too). A transverse divisor over k = 0 gives the zero restrictions ([58f63063] (C), ACCEPTED by
M137 verdict 3) by the same argument. Those are restrictions, not an exclusion.

**A precision for the formal version** ([29f45d4d](d), X78 7(a); not used by X84, not regraded here).
- Step 3 used f|Delta != 0. That holds because p is general on a transverse divisor.
- For a formal invariant curve through a point of the polar fibre, the corresponding assumption is that D does not
  vanish identically on the curve. X78's "the unit of proportionality to D is a nonzero Laurent series" assumes this.
- A curve of stationary (Killing) states inside S along which k varies would be invariant with D = 0 on it. The guards
  do not exclude it. Such a curve is algebraic, so it is not a divergent branch.
- X78's tree-fibre argument (7(c)) should say that it excludes this case, or why it cannot occur.

**Relation to the graph.**
- [29f45d4d] (a) bundles "every divisor of S over k = infinity is invariant" with the CLAIM items of verdict 9. Proposed:
  move that clause into its own evidence entry, "[proved | ACCEPTED] Transverse divisors give ordinary Puiseux ends:
  for an irreducible D-invariant subvariety of the guarded chart on which levels <= 5 hold and k varies, every prime
  divisor over k = infinity on a smooth proper model with k a morphism is invariant for the saturated foliation, at all
  constants (X75 `orbit_closure.md`, last section; X75 REVIEW addendum 2026-12-05). Uses [58f63063] (pole part),
  [c398917b]."
- The rest of (a) stays CLAIM. (d) is unchanged.

**Effect.** This is the first input of X84's surface exclusion (X84 `REVIEW.md` verdict 1). With X73's `one_slope.md`
(X73 REVIEW addendum of this date, ACCEPTED) and X83 verdict 1 (ACCEPTED), the surface exclusion at h_F != 0 is
ACCEPTED. See the X84 `REVIEW_3.md` addendum of this date.
