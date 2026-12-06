# X87 review, session 3 (Continuation 2: bounded curvature poles with r = -1 at level 6)

Referee: Claude Opus 5.5, 5 Dec 20:15-21:45, cores 8-11, up to 6 GB.

**What I read.** `BRIEF.md` (Continuation 2), `result.md`, `full_speed.md`, `NOTES.md`, `REVIEW_2.md`. Scripts read in
full: `full_jets.py`, `full_elim.py`, `full_scalar.py`, `pole_series.py` (`PoleSeries`), `pole_system.py`,
`natural_scalars.py`, `real_pole_system.py`, `reality.py`, `physical_cert.py`, `macaulay_pole.py`,
`slope_scalars.py`, `exceptional_core.py`, `exceptional_unit.py`, `slope_signs.py`, `paired_poles.py`,
`cluster_return.py`, `full_m23.py`. Read in part: `generic_projection.py`, `stationary_cert.py`, `complex_g0.py`.
Also X31 `fifth_theorem.md` §2 (the gauge), the cluster logs `rounds/R16/cluster_out/X87_*` and the X87 rows of
`rounds/R16/JOBS.md`.

**Reruns.** I extracted a clean copy (`git archive HEAD` into `/tmp/x87s3`, HEAD d131535; X87 has not changed since
51072d9) and ran all 35 commands of the lane's session-3 chain on it (`review/s3/rerun.sh`).
- Every transcript is identical to the lane's, apart from timings. Two committed files concatenate several runs.
- Every regenerated SHA-256 in `full_speed.md` matches: `full7`, `fullg7`, `fullscalar`, `exc0_7`, `exc1_7`,
  `exc-1_7`, `sym0_7`, `symnonzero_5`, `symnonzeroscalar`.
- All six Macaulay multiplier digests match, including the decisive real one (`31200a83…`, 3,157 terms) and `e1main`
  (`c649548e…`).
- Total time is about 9 min. The slowest steps are `e1main` (199 s), `generic_boundary` (140 s), `full_jets` (51 s),
  `real` (28 s) and `e0open` (28 s) (`review/s3/rerun/times.txt`).

**Second engine (independent from the equations on).** M23's recurrence: `engine.py`, `engine_p.py` unchanged, with
the level-6 sources through session 1's `review/m23_laurent_compare.py`. I ran it on session 2's pole chart
(`review/s2/m23_pole.py`) at r = -1. The germ is x = J(1 + Σ X_j h^j), l = J Σ P_j h^j - x. Torsion comes from M23's
Riccati, and T_j is read off M23's spin.
1. **Raw table** (`review/s3/m23_raw.py`). Eight random rational points. At each point ν, X1..X7, P1..P7 and all 25
   stored profile constants are random; the presentation quantities are independent. I compared all ten rows at every
   coefficient h^0..h^7:
   - every coefficient matches exactly (phase J for C43 and C53 only);
   - the lane's Ric rows vanish;
   - 1-2 s per point (`raw_seeds.txt`).

   The lane's own test (`full_m23.py`) set X4..X7 = P4..P7 = 0. This check does not.
2. **Eliminated equations** (`review/s3/m23_chain.py`). For each lane output and a random point of its free
   variables, I solve the lane's pivot rows in M23's engine for the same unknowns:
   - Pass A: symbolic jets, with the exact jet-weight cut of session 2. The lane solves Ric_h(j-1) for X_(j-1) and
     C32_h(j) for T_(j-2). Here torsion is Riccati's, so C32_h(j) solves X_(j-1).
   - Pass B: a numeric germ, with the upper constants symbolic.

   Profile constants that the lane leaves free get the same random values on both sides. The h^0..h^2 rows are solved
   by my own pivots, which reproduce the lane's four presentation formulas. The solution of the pivot equations is
   unique, so every remaining equation is a well-defined number. Each one is compared with the lane's remaining
   polynomial.

   | lane output | points (X1) | remaining equations | result |
   |---|---|---|---|
   | `symnonzero_5` (real part, X ≠ 0) | 5 (1, 1, -12/5, 31/3, -15/2) | 9 | all match |
   | `sym0_7` through h^5 (real part, X = 0) | 2 | 11 | all match |
   | `fullg7` through h^5 / h^6 (complex, generic) | 3 / 1 | 6 / 13 | all match |
   | `exc0_7` through h^5 (complex, X = 0) | 1 | 10 | all match |
   | `exc1_7`, `exc-1_7` through h^6 (complex) | 1 + 1 | 15 each | all match |

   The I4 identity 4νI4 = -ip - 2dp + 6di + p - dν²X holds at every point.

   Each run takes 15-50 s (`chain_*.txt`, `chain_times.txt`). In batch 1 some runs stopped on bugs in my own script,
   which were then fixed: a missing depth filter, a random X1 = 1 that falls off the generic chart, and lane-free
   constants (c12 at X = 0). Those runs were repeated in batch 2 or by hand. No run ever gave a value that differed.
3. **Normalization.** The lane's final forms in (A, d, p, i, N) (`real_pole_system.make("nonzero",5)`) are compared
   with the remaining equations of item 2. At three (ν, X1) and three random (I2, d, P1) each, the ratio
   remaining/form depends only on (ν, X1) (`norm_ratio.py`).
4. **Conclusion in another engine** (`cert_cross.txt`). msolve, with guard N, returns [1] at 65521 and 49157 for:
   - the nine real-part equations plus (1);
   - the nine alone;
   - the zero-slope real system.

   Singular std over Q of the ten forms hit my 900 s limit: inconclusive, and not needed.
5. **Control** (`lower_control.txt`). The six level ≤ 5 real-part equations alone are consistent: not the unit ideal
   mod 65521, positive-dimensional. Adding any single one of the three level-6 equations still leaves a non-unit. The
   contradiction therefore comes from level 6, as it must: M23's real class passes level 5 at r = -1.

## Verdicts

**1. Real profiles: no bounded full-speed (r = -1) curvature pole at level 6** (`result.md` first section,
`full_speed.md` "Real profiles at a complex place", "All physical profiles").

Setting: X28's hierarchy with pressure and current (Theorem B, phi-independent particular beta branch, I0 = 0),
B0 = η = 1, arclength s, ν ≠ 0. Take a solution of levels ≤ 6 whose lower orbit is algebraic with varying curvature.
Assume all profile constants are real: B2..B5, I2, I4, I6, j2, j4, pp, pp2, and ν. Then κ has no pole with bounded x,
l, z and r = -1, at any complex place of the compact normalization, for either J = ±i. The level-6 coefficients
through κ^0 suffice. **ACCEPTED** (exact).

The proof, checked step by step:
- **Setting.** At r = -1, x, l, z are power series in h = κ^-2, with Z = 0 and l3 = 0 (accepted in REVIEW_2,
  verdicts 2-3). So x = J(1 + Σ X_j h^j), P/(Jν) = Σ P_j h^j, T/ν = Σ T_j h^j.
- **Boundary rows.** The h ≤ 2 rows force b20, b02, c30 and pp, and they give
  - b̃11 = b20 - b02 - 1/2;
  - c̃21 - c̃03 = c30 - c12 - 1/6.

  I solved these independently in M23's engine (item 2). The stored odd strengths are physical/J. Real profiles
  therefore give b11 = 0 and c21 = c03.
- **Gauge.** One real poloidal-angle shift at order r² sets c21 = c03 = 0 (X31 §2). The degree-5 flux-angle direction
  B5 -> B5 + t v q² is invisible in the level-6 rows (REVIEW_1). It has g23-component 2, so a real t sets g23 = 0.
  Real shifts keep every profile real.
- **X is real.** The I4 identity (second engine, item 2) gives X ∈ R if d ≠ 0. If d = 0 and p ≠ 0, (1) does. If
  d = p = 0, (1) gives i = 0, and the generic Q4_h4 at b = c = 0 is 18N³ ≠ 0.
  - (1) holds on X(1-X²) ≠ 0 for all complex profiles. It comes from the exact identity in `pole_system.compact` on
    the `fullg7` rows, which item 2 validates.
  - At X² = 1 it follows from the real-part system itself (`axis_flux`, explicit remainders with N inverted).
- **The jets are real.** Ric, Q2 and C32 contain no odd quartic or quintic strength (`reality.py`, on the whole
  table). The stored rows have rational coefficients, and their pivots are units without J. So X_j, P_j, T_j are
  real, and so is P1 (pressure formula).
- **Real-part system.** All 76 raw coefficients are jointly affine in ẽ13, ẽ31, g̃41, g̃23, g̃05, which are
  imaginary. So the real part of every equation is the equation with those strengths set to zero.
- **X = 0.** The real-part system through h^5 has standard basis [1] over Q (Singular, fail-closed runner), and [1]
  at two primes in msolve (mine).
- **X ≠ 0.** The nine remaining equations of `symnonzero_5` (no division by 1 - X²) and (1) satisfy
  Σ m_j f_j = N^5 H^9 over Q. That is 3,157 multiplier terms, and the product is checked in full by
  `macaulay_pole.py`, which I read: it compares the complete polynomials over Q. At H = 1 this contradicts
  N = ν²X ≠ 0.

Evidence:
- the lane's exact certificates, rerun with identical digests;
- the raw table and all nine equations recomputed in M23's engine (items 1-3), including two points at X = 1;
- msolve agreement (item 4), and the level-5/level-6 control (item 5).

This is the standard of REVIEW_2 verdict 1: a probabilistic identity test in an engine independent from the equations
on, backing an exact certificate. Missing: nothing.

**Combined with REVIEW_2** (r = -1/2 excluded for all complex profiles; level 5 leaves r ∈ {-1, -1/2}): **for real
profiles, level 6 excludes every curvature pole with bounded tilt, speed and spin on a varying-curvature algebraic
lower orbit.** ACCEPTED. M23's zero-quadrupole class (real, r = -1) is a special case: it now fails through κ^0 by
the general certificate. Its five-power localization (REVIEW_2 verdict 4) remains correct but is no longer needed.

**2. Complex profiles, X = 0: excluded through κ^0** (`full_speed.md` "Zero slope with unrestricted complex profiles").
Three charts:
- s = p - 2i ≠ 0: pivots with determinants -139968000 W² and 864 s², then a rational product w H^17;
- s = 0, i ≠ 0: product W^4 H^6;
- s = i = 0: 5(3d - 2) - 3(5d - 4) = 2.

**Accepted in outline** (exact). The rows are validated by the second engine (`exc0_7`). Both products rerun with
identical digests, and I read `exceptional_core.py`: guarded pivots, polynomial remainders, products checked over Q.
The pivot determinant identities are asserted, not re-derived by me.

**3. Complex profiles, X = ±1: excluded through κ^-2** (`full_speed.md` "The nonzero exceptional slopes").
- The 23 residual polynomials of X = 1 and X = -1 agree under N -> -N through κ^-4 (`slope_signs.py`).
- (1) holds at X = 1 for complex profiles, by explicit remainders.
- S = L = 0 gives 1, and S = 0, L ≠ 0 gives a product L H^10.
- The charts L = 0 and E = 0 are closed by univariate resultants and gcds.
- On the open chart S L ≠ 0, a rational product s³N³B1³H^8 (8,773 terms).

**Accepted in outline** (exact). The rows are validated by the second engine through h^6 at both signs. All
certificates rerun identically, and I read `exceptional_unit.py`. I did not check `unit_resultants.py` line by line.
- This supersedes the stationary-slope exclusion (`stationary_cert.py`): a stationary slope has X = ±1. That
  exclusion stays CLAIM (rerun identical) and is not needed.

**4. Complex profiles, two places with opposite J on one orbit: excluded** (`full_speed.md` "Opposite residues").
- The boundary formulas at J and -J force b11 = 0 and c21 = c03 (then gauged to 0).
- The two slopes are equal, by I4, by (1), or (d = p = i = 0) by Q4_h4 = ±18N³ at every nonzero slope
  (`paired_poles.txt`).
- The jets agree, and adding the two equation sets cancels the odd quartic and quintic strengths by joint affinity.
  Verdict 1's certificate then applies.

**Accepted in outline**. The argument is short and correct; its inputs are those of verdict 1.

**5. Complex profiles, generic slope: exact restriction** (`full_speed.md` "Recovery of the odd lower strengths",
"A proper algebraic locus").
- B0 = 3U² - 4R - 4U - 1 ≠ 0 at every candidate, so b and c are recovered.
- Every candidate satisfies e P(u,e) = e P6(u,e) = 0, with P and P6 nonzero over Q.

**CLAIM** (exact computations, rerun identically, not independently re-derived). The resultant logic of
`generic_projection.py` is right (fixed formal Sylvester degrees, specialization at u = 2, e = 3 with the generic
degree ranges). The number-field part (`generic_boundary.py`) I did not read. Missing for ACCEPTED: a referee
re-derivation of the B0 = 0 exclusion.

**6. Universal exclusion of r = -1 bounded poles for complex profiles** (`result.md` "Universal exclusion … is a
CLAIM"). On the generic chart through κ^-2, with all complex profiles and the guard vA(A-1), msolve gives [1] at 65521
and 49157 (cluster). With verdicts 2-3 this covers every slope. **CLAIM** (modular).
- The cluster result is checked below.
- The generic rows through h^6 are validated by the second engine (`fullg7`, depth 6).
- Missing for exact: the e = 0 lift (the lane estimates 64 GB, 4 cores, 2-3 h) and the e ≠ 0 elimination. These
  matter only for complexified problems (see "What it answers").

**7. Upper-constant rank in the five-power window** (`full_speed.md` table). **CLAIM** (rerun identical). The pivot
counts through κ^-2 are 4 at κ^2; 6 (generic), 5 (X = 0) and 6 (X = 1) at κ^0; and 7 (generic) at κ^-2. My
second-engine runs reproduce them, since every forced pivot succeeded at random points. The κ^-4 entries and the
kernel image (H = (x - J)² + h²) are not checked.

**8. Complex zero-quadrupole class** (`complex_g0.py`): exact Bézout products at α = 0 and on the I2 = 0 conic.
**CLAIM** (rerun identical). It is incidental.

## Cluster results (checked 5 Dec, 21:30)

- **fullspeed_complex, 31804001 and 31804012** (OUT 18:11).
  - Both jobs ran at checkout a6065afc. Since then only `full_scalar.py` (output options) and `natural_scalars.py`
    (new) changed in the generator path. The default `fullscalar.json` hash is unchanged (`725d45bc…`, in both job
    logs and in my rerun).
  - The msolve inputs b38c4589… and 006b33af… are regenerated identically from the current code (`cluster_return.py`,
    rerun).
  - Answer: `complex_6.out` ends in `[1]:` in characteristic 65521 and 49157, with no restart, at depth 6 (κ^-2) and
    weight-4 guard vA(A-1).
  - Read correctly. Unit at both primes: CLAIM, as the lane says (verdict 6).
- **fullspeed_real_q, 31804015**: Singular hit the driver's 6600 s limit. **fullspeed_exceptional_q, 31820058 and
  31820061**: both hit the 6600 s limit. All three are inconclusive and superseded by the exact local certificates
  (verdicts 1-3). `result.md` still says that neither exceptional job "had a posted answer"; they have now timed out.

## Errors and overstatements

No mathematical error found. Minor points:
- `result.md`, "Computations and open work": jobs 31820058/61 have since ended. Both timed out without a basis
  (JOBS.md, 20:12).
- `full_speed.md` line 25 and `result.md` "Control and structure": "M23's recurrence … agrees at two off-class
  Gaussian-rational Laurent germs" is weaker than it reads. In `full_m23.py` the germs have X4..X7 = P4..P7 = 0, so
  the dependence of the h^4..h^7 coefficients on the higher jets was untested. The referee's check (item 1) closes
  this.
- `full_m23.py`, `half_m23.py` and `reduced_m23.py` import `review.m23_laurent_compare`, an uncommitted referee file
  (`swarm/X87/review/` is not in git). The committed evidence then depends on a file outside git. Copy the two lists
  LOWER, UPPER into the lane's code.
- `cluster_return.txt` contains a stray launcher line ("[sw] 113 min since your last sync …"), which is cosmetic.
- `result.md`, first paragraph: "real profiles" should name ν among the real constants, and the gauge. The proof uses
  real I4 and ν, and the gauge c21 = c03 = g23 = 0 reached by real flux-angle shifts.
- `full_speed.md`, "Exclusion of stationary slopes": correct, but superseded by the complete X = ±1 exclusion. Say so.

## Relation to the graph

None of X87's proposed facts (sessions 1-3) are merged yet (`swarm/sw facts search X87`: 0). Nothing contradicts a
fact.

**New: proposed fact (after session 2's proposed half-speed fact, REVIEW_2).**
- Title: "Pressure, level 6: no bounded curvature pole on an algebraic lower orbit with real profiles; full-speed
  poles (r = -1) excluded (X87)". Kind theorem; status proved.
- Statement:
  - Setting: X28's hierarchy with pressure and current (Theorem B, phi-independent particular beta branch, I0 = 0),
    B0 = η = 1, ν ≠ 0. A solution of levels ≤ 6 with an algebraic lower orbit of varying curvature, and a place of
    the compact normalization where κ has a pole and x = -σ, l = κ'/(νκ), z = (τ - I2)/ν stay bounded, with
    J = lim x (J² = -1) and residue r = lim l/J = -1.
  - (a) If all profile constants are real, no such place exists. The constants are B2..B5, I2, I4, I6, j2, j4, pp,
    pp2 and ν; the flux-angle gauge c21 = c03 = g23 = 0 is reached by real shifts. Level 6 through κ^0 suffices.
  - (b) For arbitrary complex profiles, no such place exists:
    - when the first tilt correction X = [h](x/J) is 0 (through κ^0) or ±1 (through κ^-2);
    - when the orbit has two such places with opposite J.
  - (c) With REVIEW_2's fact, for real profiles every curvature pole with bounded tilt, speed and spin on such an
    orbit fails level 6.
  - M23's real zero-quadrupole class is a special case of (a).
- Evidence: [exact | ACCEPTED] for (a), (c); [exact | accepted in outline] for (b).
  - (a) rests on the rational multiplier identity Σ m_j f_j = N^5 H^9 for the nine real-part equations and (1) at
    X ≠ 0 (3,157 terms), and the standard basis [1] at X = 0.
  - Referee: all 35 commands rerun with identical hashes and digests.
  - Second engine (M23's recurrence, independent from the equations on): the raw rows at eight random points; every
    eliminated equation used, at 14 random points across the real, generic and exceptional charts; the presentation
    and the I4 identity derived independently; msolve [1] at two primes.
- Files: `swarm/X87/full_speed.md`, `swarm/X87/result.md`, `swarm/X87/macaulay_pole.txt`,
  `swarm/X87/physical_cert.txt`, `swarm/X87/reality.txt`, `swarm/X87/exceptional_core.txt`,
  `swarm/X87/exceptional_unit.txt`, `swarm/X87/unit_resultants.txt`, `swarm/X87/slope_signs.txt`,
  `swarm/X87/paired_poles.txt`, `swarm/X87/full_jets.txt`.
- Session 2's proposed fact lists "general r = -1 poles" under Open. Replace that by the open item below.

**Proposed open fact (CLAIM):** "Complex profiles, generic first tilt correction: is every r = -1 bounded pole
excluded at level 6?" Evidence:
- [CLAIM] msolve [1] at 65521 and 49157 on the generic chart through κ^-2 (cluster jobs 31804001/31804012, inputs
  hash-checked);
- [exact] the candidates satisfy B0 ≠ 0 and e P = e P6 = 0, with P, P6 nonzero.

This matters only for complexified statements.

**Session 1's pole table** (REVIEW_1 verdict 6, CLAIM) is unchanged. The bounded type is now closed for real profiles.
The open types for the (R6_p)-algebraic question are divergent spin, fast speed, and unbounded tilt with 0 < a ≤ 2.

## Open questions

1. **Fast speed at levels 5-6** (l ~ Jκ/(2ν), REVIEW_2 open question 3). These poles also sit at complex places
   (J² = -1). Does the reality reduction of verdict 1 apply there? It makes the jets real and kills the odd strengths
   by affinity.
2. **Divergent spin** (z ~ κ^θ, 0 < θ ≤ 1) and **unbounded tilt** (a = 2, a < 1, a = 1, 1 < a < 2) at levels 5-6:
   the same question.
3. Is (1) needed at all in the certificate? The nine real-part equations alone are [1] mod two primes (item 4); (1)
   is still used to prove X real. Does a rational certificate exist without (1)? Which two of the three level-6
   equations suffice (item 5: one is not enough)?
4. (Complex profiles only.) The e = 0 profile line, and e ≠ 0 off the known guard factors of P and P6.

## What it answers

The brief asked to exclude the bounded r = -1 poles at level 6 or name the stratum where one survives. The control,
M23's class at r = -1, had to fail there.
- **Answered for the physical problem.** With real profiles every r = -1 bounded pole is excluded at level 6 through
  κ^0, exactly. With session 2, the whole bounded-tilt, bounded-speed, bounded-spin type is excluded. No surviving
  stratum exists for real data.
- **Control.** M23's real class at r = -1 is covered by the general certificate. The level ≤ 5 part of the system is
  consistent (item 5), so the class passes level 5 and fails level 6, as required. The brief asked for the failure
  "by its five-power unit"; that localization (REVIEW_2) stays valid, but three powers already suffice.
- **Complex profiles.** The exceptional slopes and opposite-J pairs are exact; the generic slope is CLAIM.

**Premise check.** The brief asked the right question. The X75 route needs every pole type excluded, and bounded poles
live only at complex places of real orbits (`poles.md`), so the real-profile statement is exactly what the physical
problem needs. Complex profiles matter only if the programme later complexifies the constants, for instance to use
irreducibility or monodromy over C. The lane rightly kept that separate and graded it CLAIM.

**For the equilibrium problem.** Take a non-Killing germ of levels ≤ 6 on the particular branch with real profiles
and an algebraic lower orbit. By (CC_p), κ is nonconstant, so κ has a pole. Every pole is now of one of these types:
- divergent spin;
- fast speed;
- unbounded tilt with 0 < a ≤ 2 (a > 2 is excluded at level 4, accepted in outline).

Transcendental orbits, the off-branch cases (ν = 0, η = 0, resonant β) and the rank-deficient strata remain as before.

## Tools and techniques

1. **Reality at a complex place by J-parity** (X87). At a place with J = ±i, every stored row has a fixed J-parity.
   Physical reality then makes the jets real and the stored odd strengths imaginary. Joint affinity in the odd quartic
   and quintic strengths reduces the whole system to its symmetric part, which is much smaller and exactly decidable.
   With two opposite-J places, averaging does the same for complex profiles. This applies to every pole type at
   complex places (fast speed, divergent spin), and to the vacuum analogues.
2. **Rational Macaulay certificates by modular pivot selection** (X87, `macaulay_pole.py`, `linear_check`).
   - A degree-D Macaulay matrix is reduced modulo one form.
   - A prime selects a nonsingular square integer subsystem, which is solved exactly over Q.
   - The full product Σ m_j f_j = target is verified over Q.

   It produced exact units in 1-200 s where Singular std over Q failed (cluster, 6600 s; my run, 900 s). It deserves a
   place in `qslib`: a `certify_unit(polys, target, degree)` with the product check built in. It is the cheapest
   route from a two-prime CLAIM to an exact certificate on small scalar systems.
3. **Same-pivot recomputation in a second engine** (referee, `review/s3/m23_chain.py`). Validate an elimination output
   by solving the lane's pivot rows for the same unknowns in an independent engine at random points. The remaining
   equations are then uniquely defined numbers, comparable exactly, without matching the lane's code. It takes
   15-50 s per point here, and it checked every eliminated system the lane used.

## Important

- Verdict 1 is **ACCEPTED**: for real profiles, bounded r = -1 curvature poles are excluded at level 6. With REVIEW_2
  this closes the whole bounded pole type for physical data. The proposed fact above can enter the graph, together
  with sessions 1-2's proposed facts, none of which is merged yet.
- No accepted fact is wrong or incomplete because of this lane. Nothing URGENT.

## Next steps

1. **Lane: fast speed at levels 5-6 with the reality reduction** (open question 1). About 3-4 h, workstation.
   - Start from `fast_pole.py`'s degree-7 table and the arclength lemma (REVIEW_2 verdict 5).
   - Apply verdict 1's J-parity and affinity reduction before eliminating.
   - Close with `macaulay_pole.linear_check`.
   - Second engine: `review/s3/m23_chain.py`, adapted to the arclength chart.
2. **Then divergent spin and unbounded tilt** (a = 2 and a < 1 first), in the same way. These three types are all that
   is left of the (R6_p)-algebraic programme for real data.
3. **Tool (small, any lane or the orchestrator):** move `linear_check` into `qslib` with tests.
4. **Not recommended now:** the 64 GB cluster lift for the complex e = 0 line. It does not affect the physical
   problem. Do it only if a later argument needs complex profiles.
