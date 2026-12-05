Last updated 2026-12-05 10:05 by the late referee of M136 (Claude Opus 5.5, cores 8-11): addendum on ST2 and S1R3 (no
answer); before that 2026-12-03 15:11 by the referee of M136

# M136 review: the stellarator-symmetric (R5) at all constants, by stratified elimination

Scope. M136 ran its 4 h (it paused once for the cluster). This review covers `result.md` as of 5e8e235 and every
cluster answer that had arrived: L2, EQX, ST3, S1R2, S2R2, S2R3, S2C (both primes), and ST1 (65537, out of memory).
ST2 and S1R3 (both primes) are still running; they get a later addendum.

Read: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`, `INBOX.md`, `cluster/README.md`, `cluster/strat.sh`,
`lane/build_l5.py`, `lane/stratum.py`, `lane/degenerate.py`, `lane/chain.py`, `lane/s4_cofactors.py`,
`lane/pstar_control.sh`, the lane's outputs in `lane/`, the 15 cluster logs in `rounds/R15/cluster_out/M136_*/`;
`swarm/X73/review/indep_engine.py`; `swarm/M132/REVIEW.md` (addendum 3); the graph facts 4033d044, d5aef20e,
c0286807, 828a3af9, 90f798f4, fa5003f0, 85a384b9.

All runs through `swarm/sw run M136` on cores 8-11, at most 1 GB. Scripts and outputs in `review/`:

| script / command | what it checks | output | time |
|---|---|---|---|
| `lane/build_l5.py --top --nmax 9 --Kxi 8 --dump`, both primes | the top dump every stratified input is cut from | (scratchpad) | 20 s each, 0.4 GB |
| `regen.sh` | **all 80 cluster inputs** of `cluster/SHA256SUMS_strat.txt` regenerated from HEAD (S1-S4 top, S1/S2 rungs, S2C and S1c slices, EQX, S1R2 also by `build_l5.py --d 2 --tgt KC1`) | `runs/regen_sha256.txt` | 70 s |
| `indep_rows.py` | **independent derivation of the level-5 rows**: X73's referee engine (written from the definitions, no code shared with X73's export, M132's `hz.py` or M136) run along the exact X-orbit through rational Fix points; compared with the lane's rows 0..9, its N_2, N_4, its strata and its slope claim | `indep_rows_S14.txt` (65537), `indep_rows_S14_p65521.txt` | 170 s, 154 s |
| `indep_rows.py --kc` | the lane's KC1..KC4 (which define the strata) against KC from the field | `kc_check.txt` | 10 s |
| `lane/degenerate.py`, `lane/chain.py`, both primes | the pivot identities (main findings 1, 2) | `runs/exact_identities.txt` | 1 min |
| `lane/stratum.py ... 4 --run`, both primes | S4 at the top (msolve) | `runs/s4_rerun.txt` | 0.1 s |
| `s4_singular.py`, both primes | **S4 by a second solver** (Singular `std`, exact over F_p): Rabinowitsch unit, powers of KC4 in each equation, cofactor system | `s4_singular.txt` | 0.4 s |
| `lane/stratum.py ... 1|2 --plane 1 --run`, both primes | S1 and S2 on rung 1 | `runs/rung1_rerun.txt` | 9-12 s, 0.4-0.7 GB |
| `lane/build_l5.py --d 0 --consts <P*> --l4 12` | positive control at P*'s constants (the brief writer's form) | `runs/pstar_rung0.txt` | 1 s |

Not rerun: the cluster runs (9-164 GB); the L2 read-out (1.6 GB); the lane's stratum-1 form of the P* control (its
K = 12 top dump needs more than 1 GB).

## Verdicts

Notation (the lane's): Fix point (k = 1, gam, bet, rho) with symmetric constants (hF, hFF, omF, lFF, lGG); rows
r_n = (R_mFFF,n, R_mFGG,n | R_0,n) = n-th derivative along X of L5_W12 at the Fix point, linear in the symmetric
cubic (mFFF, mFGG); S_j = {KC1 = ... = KC_(j-1) = 0}, S_j^o = S_j minus {KC_j = 0}; a = g/K the slope.

**1. The brief's W_n are degenerate on KC1 = 0** (main finding 1).
- *Statement.* The coefficient minor of rows 0, 1 is c KC1 gam^3 bet^16; on KC1 = 0 the coefficient parts of rows 0
  and 1 are proportional, so every W_n = det(r_0, r_1, r_n) equals +-E1 mu_n there. Hence {KC1 = E1 = 0} lies in
  V(W_2, ..., W_n) for every n, and a rung or top input built from the W_n cannot give [1] once N_2, N_4, N_6 meet that
  set with T != 0.
- *Check.* `degenerate.py` and `chain.py` rerun at both primes: the identities hold for W_2..W_9. Independently, exactly
  over Q: at rational points of S_2 the engine's rows 0 and 1 have proportional coefficient parts, rows 2..9 do not
  (`indep_rows_S14*.txt`). That the spurious set is non-empty with T != 0 follows from L2's read-out (A) (exact,
  vdim 74,336); a point of L2's plane is a point of the top system, so LT could not give [1].
- *Grade:* **ACCEPTED** for the identities (exact mod 65537 and 65521; confirmed over Q at sample points). The
  read-out (A), (A2), (B) of L2: **accepted in outline** (logic checked, not rerun).
- *Meaning.* The W_n remain necessary conditions: every [1] obtained with them (the brief writer's rung 0, rung 1, and
  M132-style rungs) stands. Only non-unit answers lose their meaning.

**2. The exact stratified formulation** (main finding 2).
- *Statement.* On S_j (j = 1..4) the coefficient parts of rows 1..j-1 are proportional to row 0 (pure conditions
  E_1..E_(j-1)) and the minor of rows 0, j is KC_j times a unit (a constant times gam^a bet^b). Hence V5 minus Killing
  = union of V5 meets S_j^o (j = 1..4), and on S_j^o the consistency of rows 0..7 is equivalent to
  E_1 = ... = E_(j-1) = 0 and det(r_0, r_j, r_n) = 0 (j < n <= 7).
- *Proof check.* On S_j^o, r_0 and r_j are independent 3-vectors (their coefficient minor is nonzero), so rank 2 of
  the augmented matrix is equivalent to r_n in span(r_0, r_j) for all n, i.e. det(r_0, r_j, r_n) = 0. For n < j,
  r_n = lam_n r_0 + (0, 0, E_n), so det(r_0, r_j, r_n) = +-E_n mu_j. Correct. The substitutions KC_i -> hF, rho, hFF
  (and lGG for the Killing check) are affine with unit coefficients, so S_j is parametrised exactly on gam bet != 0;
  each row is scaled by one power of the unit, so proportionality and minors are kept. `stratum.py` asserts every
  proportionality and the factorisation of the pivot minor for each input it writes; all 80 inputs regenerated here
  passed these asserts.
- *Independent check* (`indep_rows.py`, both primes). (i) The lane's rows 0..9 equal n! bet^(7+2n) times the engine's
  rows, entry by entry in all three columns, at 3 random rational Fix points per prime (6 points, constants random).
  (ii) Exactly over Q, at two random rational points of each of S_1..S_4 and of the Killing set (KC_1..KC_(j-1) = 0
  solved from the field): the first non-proportional row is row j, as claimed; on the Killing set all rows 0..9 are
  proportional with every E_r = 0 (consistent). (iii) The lane's KC1..KC4 have the same zero pattern as KC from the
  field at all 15 stratum points per prime and differ from them by a unit (`kc_check.txt`). (iv) Along the same
  orbits the engine finds (H - h)_2 and L4_W11 identically zero, and the four L4_H rows have one common root
  h_FFF = Xi_4(s): the orbit code and X64's field agree with the engine through level 4. The lane's N_2, N_4 equal
  the engine's D^2 Xi_4, D^4 Xi_4 up to a unit (equal ratios at two points with the same gam, bet).
- *Grade:* **ACCEPTED** (exact mod p on every input used; the proof is elementary; the rows and the strata are
  confirmed by an independent derivation from the definitions, exactly over Q at sample points, sharing only the
  accepted field X). As polynomial identities over Q the pivot factorisations are confirmed at sample points and mod
  two primes, not proved symbolically.

**3. Strata = orders of stationarity of the slope** (main finding 2, `slope.py`, `slope_strata.py`).
- *Statement.* On S_j, D^k a = 0 at the Fix point for k < j and D^j a = KC_j times a unit (j = 1..4).
- *Check.* By hand for j = 1, 2: Da = hF - 4 gam bet + gam^2 = KC1, and on KC1 = 0,
  D^2 a = 2 i gam (2 rho + 4 gam bet - 8 bet^2 + (-hF - gam^2 + 4 gam bet)) = 4 i gam KC2. For j = 1..4, exactly over Q
  at two rational points per stratum from the orbit series (`indep_rows_S14*.txt`): D^k a = 0 for k < j, != 0 at
  k = j, and all of D a .. D^5 a vanish on the Killing set.
- *Grade:* **ACCEPTED** for j = 1, 2 (by hand); **accepted in outline** for j = 3, 4 (exact mod two primes, sample
  points over Q).
- This is the symmetric-point refinement of X73's rank formula 3 + 1_{Da != 0} + 1_{Db != 0} [d5aef20e].

**4. Stratum 4 at the top: [1]** (main finding 3).
- *Statement.* Every point of V5 with k = 1, gam bet != 0, KC1 = KC2 = KC3 = 0 is Killing, at all symmetric
  constants. On S4 every equation is divisible by KC4 (N_2, N_4, N_6, E_1..E_3 once, D_5..D_7 twice) and the
  cofactors have no common zero with gam bet != 0.
- *Check.* msolve rerun at both primes: rab [1], kill = ctl (full reduced bases, 4 elements), input sha256 as
  committed. **Second solver** (`s4_singular.py`): Singular `std` gives 1 in <eqs, 1 - z gam bet KC4> at both primes;
  the powers of KC4 are 1, 1, 1, 1, 1, 1, 2, 2, 2 as stated; the cofactor system with guard gam bet only is [1].
  The equations rest on rows confirmed by verdict 2.
- *Grade:* **CLAIM (two primes; two solvers; inputs independently confirmed).** Missing for proved: the S4
  equations over Q(i) (the generator works mod p only) and an exact char-0 certificate, or a hand proof from the
  cofactors (E1' is affine in Lam = lFF + omF^2 + gam^2 lGG with a constant coefficient).

**5. Stratum 3 at the top: [1]** (main finding 3; ST3).
- *Check.* Logs: checkout 11102bc, all three inputs `sha256sum -c` OK, controls kill = ctl (12 elements each, equal
  heads), rab "UNIT" at 65537 (358 s, 23.7 GB) and 65521 (494 s, 22.7 GB); EQX (N_2..N_8, rows 0..9, checkout 81d854e)
  [1] again (326 s, 24.3 GB). The 9 inputs are regenerated here with equal sha256.
- *Grade:* **CLAIM (two primes; inputs regenerated and independently confirmed).** Missing for more: a second solver
  or an exact computation over Q (24 GB; a cluster job).

**6. Stratum 2: V5 meets S_2^o in finitely many points** (main finding 4; corrected statement).
- *Statement as checked.* Over the algebraic closure of F_p (p = 65537, 65521): the stratum-2 system (7 unknowns
  gam, bet, rho, hFF, omF, lFF, lGG; N_2, N_4, N_6, E_1, D_3..D_7; guard gam bet; target KC2) has no point on the
  random line (rung 1), 2-plane (S2R2), 3-plane (S2R3) of its free constants, and none on each of the 7 coordinate
  slices x = c (S2C). Hence its non-Killing part has no positive-dimensional component: **V5 meets
  {KC1 = 0 != KC2} in a finite set.**
- *Check.* Rung 1 rerun at both primes ([1], 11-12 s). Logs: S2R2 (c5760ec, [1], 78-101 s, 9 GB), S2R3 (c5760ec,
  [1], 1 h 35 / 1 h 54, 148 / 164 GB; the 65537 job restarted once and regenerated its inputs), S2C (81d854e, 7 of 7
  [1] at each prime, 2 h 36 / 2 h 39, peak 108 / 102 GB on the lFF slice); all inputs `sha256sum -c` OK and
  regenerated here. The slice values are the same integers at both primes (checked). The argument (a positive-
  dimensional component has a coordinate whose image is cofinite in A^1) is correct.
- *Grade:* **CLAIM (two primes)**, with the genericity of the slice values (heuristic): each c was drawn from
  [2, p - 1), so the miss probability is about (number of exceptional values)/6.5e4 per coordinate, weaker than the
  1e6 range of the rung planes.
- See Errors 1 for the wording "isolated point of V5".

**7. Stratum 1 on rungs 1 and 2** (main finding 5).
- *Check.* Rung 1 rerun at both primes ([1], 9 s, 0.67 GB). S1R2 logs (11102bc): [1] at 65537 (556 s, 23 GB) and
  65521 (224 s, 20.5 GB); EQX s1r2 [1] (195 s). The S1R2 input is byte-identical whether built by `build_l5.py --d 2
  --tgt KC1` (as run) or by `stratum.py 1 --plane 2` from the top dump (checked here at both primes): two code paths,
  restriction to the plane before and after the prolongation.
- *Statement.* No non-Killing component of V5 in S1^o has an image of codimension <= 2 in the space of the five
  symmetric constants (generic-plane caveat).
- *Grade:* **CLAIM (two primes).**
- ST1 (the top of S1, 65537): killed for memory at 380 GB after 4 h 53 min, in F4 degree 22 with a 818,190 x
  2,842,498 matrix (log confirmed); 65521 cancelled. No answer.

**8. Positive control at P*** (main finding 6). Rerun in the brief writer's form at P*'s constants mod 65537
(`runs/pstar_rung0.txt`): level 4 (N_2..N_12) BASIS with 4 elements (P*'s pair), level 5 [1]; the symbolic W_n
agree with the numeric Hurwitz rows at 3 points. The lane's stratum-1 form (S1 not unit at level 4, 5 leading
monomials) was not rerun (memory). **CLAIM, one prime.** It shows that the stratum-1 pipeline sees a known
non-Killing level-4 point; no positive control exists for strata 2-4 (no known non-Killing point there).

**9. Costs and growth** (main finding 7, "Unfinished runs"). The measured times and peaks agree with the logs. The
comparison "rung 2: 20-23 GB against M132's 268-290 GB" is between different systems (level 4 with N_2..N_14 against
stratum 1 of level 5) and is correct as measured. The extrapolations (S1R3 300-500 GB, ST2 2-4 TB, ST1 50-100 TB)
are **heuristic**, labelled so.

**10. Incidental results** (results 1, 2, 7, 9 and "What failed"): structure and weights, the sign symmetry, the
non-reduced Killing locus of the W_n system, the H rows (no speed-up), the charts. **CLAIM**, not checked in
detail, none decisive. The H-row observation "Killing points stay consistent" is consistent with verdict 2 (iii).

## Cluster checks (input, code, read-out)

| request | checkout | inputs | answer | controls |
|---|---|---|---|---|
| L2 | 7096d3a | `sha256sum -c` OK | BASIS 1,692 (-l 44, not sound) both primes | 27 = 27 |
| ST3 | 11102bc | OK, regenerated | UNIT both | 12 = 12 |
| S1R2 | 11102bc | OK, regenerated | UNIT both | (none) |
| S2R2, S2R3 | c5760ec | OK, regenerated | UNIT both | 26 = 26 |
| EQX | 81d854e | OK, regenerated | UNIT (st3, s1r2) | 12 = 12, 27 = 27 |
| S2C | 81d854e | 14 OK, regenerated | 7 x UNIT both | (none) |
| ST1 | 11102bc | OK, regenerated | OUT_OF_MEMORY (65537); 65521 cancelled | 31 = 31 |

"kill = ctl" on the cluster rests on equal counts and heads in the logs; the local runs compare full bases.
Every sha256 in `cluster/SHA256SUMS_strat.txt` (80) is reproduced from HEAD (`runs/regen_sha256.txt`), so what ran is
what the committed generator writes.

## Errors and overstatements

1. `result.md`, main finding 4 ("every non-Killing point of V5 in stratum 2 is an isolated point of V5"), the
   summary paragraph ("on stratum 2 only isolated points of V5 can be non-Killing") and the third bullet of "What
   this says about the structure": S2 is the closed set {KC1 = 0}, and a point of V5 there can lie in the closure of
   a positive-dimensional component of V5 that lives in S1. What S2R1-3 and S2C show is: **V5 meets
   {KC1 = 0 != KC2} (k = 1, gam bet != 0) in a finite set** (each point isolated in V5 meet {KC1 = 0}).
   Correct the heuristic bullet accordingly: a counterexample is a point of that finite set, or a point of V5 in
   S1^o on a component whose constant image has codimension >= 3 (isolated points of V5 in S1^o included).
2. `result.md`, main finding 1: "a 3-dimensional one at the top" is the expected dimension (8 - 5), not computed.
   The conclusion (LT cannot give [1]) needs only non-emptiness, which L2's (A) gives. Say "non-empty (L2's (A))".
3. `result.md`, "Ideas" 3 cites `scratch/symtest.py`, which is not in git (a negative result; minor). NOTES items 3
   and 21 cite `scratch/spur.sh` and `scratch/s4fac.py` (also not in git); `lane/s4_cofactors.py` covers the latter.
4. `INBOX.md` 13:39 (orchestrator, not the lane): "peak 76.1 GB on chFF" for S2C at 65537. The log shows the lFF
   slice at 108 GB (3,336 s); `result.md` has it right.

No error found in the decisive computations.

## Relation to the graph

- **(R5) [4033d044], (R5_sigma).** New. Proposed new fact (side result, part of 4033d044, group "(R4), (R5)"):
  > **(R5_sigma) at a symmetry point, by the order of stationarity of the slope (M136).** Let a stellarator-symmetric
  > solution of levels <= 5 have k gam bet != 0 at a symmetry point (K = Kb = k, g = i gam, Q = i bet), and let
  > a = g/K. Write S_j for the points where D^k a = 0 (k < j) and D^j a != 0 there (j = 1..4); a stationary to order 4
  > is the Killing case [fa5003f0]. At all symmetric constants, over C:
  > (i) structure: on S_j the symmetric level-5 W12 system along the orbit has its first independent row at order j
  > (rows 1..j-1 proportional to row 0, the minor of rows 0, j = KC_j times a unit), and level 5 is equivalent there to
  > the pure conditions E_1..E_(j-1) and det(r_0, r_j, r_n) = 0;
  > (ii) j = 3, 4 (D a = D^2 a = 0 at the symmetry point): the solution is Killing;
  > (iii) j = 2 (D a = 0 != D^2 a): finitely many points of the level-5 set at the symmetry point (Fix), at all
  > constants together;
  > (iv) j = 1 (D a != 0, the generic case, where P* lies at level 4): no non-Killing component whose image in the
  > five symmetric constants has codimension <= 2.
  - (i): exact mod 65537 and 65521 on every input (the generator asserts it); confirmed exactly over Q at random
    rational points of each stratum by X73's referee engine run along X-orbits (independent of X73's export and of
    the lane's code; shares only the field X). D a = KC1 and D^2 a = 4 i gam KC2 by hand. **ACCEPTED** (M136 REVIEW,
    verdicts 2, 3).
  - (ii): [1] at both primes; S4 also by Singular, S3 on the cluster (24 GB). **CLAIM (two primes)** (verdicts 4, 5).
  - (iii): [1] on rungs 1-3 and on the 7 coordinate slices, both primes. **CLAIM** (verdict 6).
  - (iv): [1] on rungs 1 and 2, both primes. **CLAIM** (verdict 7). The top of S1 is out of reach for plain F4 (killed
    at 380 GB in degree 22).
  - Scope: k gam bet != 0 at the symmetry point used; V5 = level-4 conditions N_2..N_6 and the level-5 W-equation
    (rows 0..7 of L5_W12), without the H-equation (so the [1] statements hold a fortiori for levels <= 5).
  - Files: `swarm/M136/result.md`, `swarm/M136/lane/stratum.py`, `swarm/M136/lane/build_l5.py`,
    `swarm/M136/cluster/strat.sh`, `swarm/M136/cluster/SHA256SUMS_strat.txt`, `swarm/M136/lane/s4_top.txt`,
    `swarm/M136/lane/s{1,2}_rung1_p*.txt`, `rounds/R15/cluster_out/M136_{ST3,S1R2,S2R2,S2R3,S2C,EQX,ST1}/`, and this
    review's `swarm/M136/review/` (once committed by the orchestrator: `indep_rows.py`, `indep_rows_S14*.txt`,
    `kc_check.txt`, `s4_singular.py`, `s4_singular.txt`, `runs/`).
  - Uses: fa5003f0, d5aef20e, c0286807, 6ef55225.
- **(R5) [4033d044], "Missing".** After this, (R5_sigma) at k gam bet != 0 reduces (CLAIM) to two explicit places:
  the finite set in S2 and the codimension->=3 part of S1. The census corollary (brief; M132 REVIEW addendum 3,
  verdict 12 and "Important" 2) is the evidence against isolated points in both: an (R5_sigma) census at
  p = 13, 17, 29, 37, 41 (both charts), 53, 61 (k = 1 chart) finds no non-Killing point (CLAIM per prime). If the
  graph merge has not yet added it, it belongs under 4033d044 with that verdict.
- **Level 5 as first integrals [d5aef20e].** A note: at a symmetry point the rank formula 3 + 1_{Da != 0} + 1_{Db != 0}
  refines to "the first independent W12 row is at the order of stationarity of a" (this review, verdict 2).
- **No accepted fact is contradicted.** The brief writer's [1] results with the W_n (rung 0 at P*, rung 1) stand.

## Open questions

1. Is V5 meet {KC1 = 0 != KC2} empty? ST2 (running) decides it at two primes if it finishes.
2. Does S1 carry a non-Killing component whose constant image has codimension >= 3, or isolated points (as P* was at
   level 4)? S1R3 (running) measures the next rung.
3. Is there a proof (over Q, by hand) that a level-5 symmetric solution with D a = D^2 a = 0 at a symmetry point is
   Killing? S4 has a tiny cofactor system; the shape (stationarity to order 2 plus level 5 forces stationarity to all
   orders) suggests a statement of the type of X73's stationary-slope lemma, pointwise.
4. Does the same stratification hold for the non-symmetric (R5) at a general point (strata by the orders of
   stationarity of a and of b separately), and does it cut the 10-unknown top in the same way?
5. Is the S2 finite set empty for real germs? (On a real germ at a symmetry point, D a = KC1 is real; S2 means the
   real part of the slope has a double zero there.)

## What it answers

- The brief asked for the top rung of (R5_sigma) at two primes. The lane did not reach it for the generic stratum:
  ST1 died at 380 GB. It did more than a rung measurement, though: it found that the brief's input could never give
  [1] (verdict 1), replaced it by an exact stratification (verdict 2), decided two of the four strata (S3, S4) and
  reduced a third (S2) to a finite set. What remains open is S1, the generic case D a != 0, at codimension >= 3 in
  the constants, and the finite set in S2.
- The premise was right. The census the user asked for was already answered by a corollary (M132 addendum 3 confirms
  it), and the elimination with the level-5 W conditions is the decision the census only approximates. The brief
  writer's own note (a non-unit answer needs the full consistency check) anticipated the trap that the lane then
  found and resolved.
- For the equilibrium problem: (R5_sigma) gives (N_sigma) [7f470209] by M126 Cor. 3.1. The strata results do not
  yet give (N_sigma). They do say where a stellarator-symmetric counterexample at level 5 must sit: Da != 0 at its
  symmetry point (except a finite set with Da = 0), on a family of codimension >= 3 in the constants.

## Tools and techniques

1. **Stratify a determinant formulation by its pivot minors.** Any elimination input built from fixed pivot rows
   has spurious components where the pivot minor vanishes; here the pivot minors are exactly the Killing conditions,
   so the strata are natural and each is smaller (8, 7, 6, 5 unknowns). The same applies to the non-symmetric (R5),
   to level 6, and to any rank-drop formulation (X73's m-system, M126-style rows).
2. **An independent row checker along orbits** (`review/indep_rows.py`): X73's referee engine, parametrised by the
   axis series Q(s), run along the exact X-orbit (computed over Q(i) from X64's field) through any point. It checks
   level 3, L4_W11, Xi_4, the level-5 rows and the slope at once, exactly over Q, in about a minute per point.
   It is generic: any future input built along X-orbits (level-5 or, with NT = 6 and c_6, level-6 rows) can be
   checked against it. Raising the engine to transverse degree 6 is the obvious next step.
3. **Coordinate slices** (S2C) as the cheapest certificate of "no positive-dimensional non-Killing component": 7
   slices of 6 unknowns cost about the same as one rung-3 run.
4. **The KC chart** (e_i = KC_i in place of hF, rho, hFF, lGG) is a triangular automorphism on gam bet != 0 and
   halves the terms; useful for the next S1/S2 runs, but measured gains are only 1.3-1.5x.

## Important

- No accepted fact is shown wrong. The decisive computations check: inputs (80 of 80 hashes regenerated), code
  provenance, read-out, and the equations themselves by an independent derivation.
- Before the graph merge: main finding 4 must read "finitely many points of V5 in {KC1 = 0 != KC2}", not "isolated
  points of V5" (Errors 1).
- Any non-unit answer from the brief's W_n formulation (L2, and LT/LTQ/L3 had they run) is meaningless; only the
  stratified inputs give readable non-unit answers.

## Next steps

1. **Addendum for ST2 and S1R3** (running). ST2 [1] at both primes would make S2 empty; S1R3 [1] would move S1 to
   codimension >= 4. If S1R3 finishes well under 380 GB, the S1 coordinate slices (mode `S1c`, hashes already
   committed) are the next request: [1] on all 8 makes V5 meet S1^o finite too.
2. **Level 6 as extra equations for S1.** Level 5 made rung 2 much cheaper than level 4 for the same question type.
   Level-6 W rows along the orbit (from X73's referee engine at transverse degree 6, or an export of M126's engine
   with the sextupole) add new determinant conditions per order; they may lower the degree of regularity of ST1
   enough to fit. Start with a count of the new conditions at random Fix points (`indep_rows.py` extended), as the
   brief writer did for level 5 (`test2_count.py`).
3. **Exact certificates for S4 and S3.** A Q(i) version of the generator (or multimodular reconstruction with both
   embeddings i -> +-I), then a char-0 Groebner certificate of the S4 cofactor system (seconds) and of S3 (cluster).
   Or a hand proof on S4 from the cofactors (E1' affine in Lam). This would make (ii) "proved".
4. **A census of S1 with the W conditions in the enumeration** (the brief writer's suggestion): solving N_2 and one
   D_n for two unknowns cuts the cost from p^7 to about p^6 per chart; it tests isolated points of S1 at new primes.
5. The non-symmetric (R5) by the same stratification (open question 4): a brief writer's first test can count the
   strata and the sizes at rung 1 in minutes.

## Addendum 2026-12-05 10:05: ST2 and S1R3, no answer at either prime

Logs `rounds/R15/cluster_out/M136_ST2/ST2_31468437.txt` (65521), `rounds/R16/cluster_out/M136_ST2/ST2_31468436.txt`
(65537), `rounds/R16/cluster_out/M136_S1R3/S1R3_31469748.txt` (65521) and `S1R3_31469747.txt` (65537); OUT rows in
`rounds/R15/JOBS.md` (12-03 18:37) and `rounds/R16/JOBS.md` (12-03 22:33, 12-04 07:42, 12-05 09:46).

**Checks.**
- *Code.* Each of the four jobs was preempted once and restarted from scratch; the start that was read ran the pinned
  checkout of its SUB row: ST2 11102bcc, S1R3 c5760ecc.
- *Inputs.* On the node `strat.sh` printed the sha256 of the 12 inputs (kill, ctl, rab per job) and `sha256sum -c`
  against `cluster/SHA256SUMS_strat.txt` passed; the printed values are the lines of that file. Regenerated here from
  HEAD with the commands of `strat.sh` (< 1 min per prime, 1 GB): 12 of 12 equal (`review/runs/regen_st2_s1r3.txt`).
  The decisive inputs: ST2 `S2_p<P>_X6_R7_g4_rab.ms` (56d9c48d.. at 65537, 805e4343.. at 65521; 9 variables: the 7
  unknowns of S2, guard, target KC2); S1R3 `S1_p<P>_X6_R7_g4_d3_s7_rab.ms` (fd4bb2ca.., 072d0abe..; 8 variables: gam,
  bet, rho, t1..t3, guard, target KC1).
- *Read-out.* Controls (exact, -l 2): kill = ctl with 28 = 28 (ST2) and 30 = 30 (S1R3) elements at both primes,
  equal heads; they only show that the Killing component is in the input. The decisive rab (g1, -l 44) gave no answer
  in any of the four runs (empty answer files):

  | job | prime | stopped by | msolve time | peak | F4 where it stopped |
  |---|---|---|---|---|---|
  | ST2 31468437 | 65521 | the memory limit | 6 h 57 | 380 GiB | round of degree 20 (39,115 pairs, matrix 715,306 x 1,205,285) |
  | ST2 31468436 | 65537 | the memory limit | 11 h 09 | 380 GiB | the same round (715,206 x 1,205,187) |
  | S1R3 31469748 | 65521 | the memory limit | 11 h 59 | 380 GiB | past its largest matrix (degree 23, 605,814 x 899,397), in rounds of degree 20 down to 18, 271,560 pairs in the list |
  | S1R3 31469747 | 65537 | msolve timeout (160,000 s) | 44 h 27 | 332 GiB | third round of degree 20 after the same degree-23 step |

  "398 GB" in the JOBS rows is sacct's MaxRSS in kB (398.46e6 KiB = 380.0 GiB), i.e. the requested limit, not an
  overrun. In each job the two primes follow the same F4 path (equal pair counts, matrix sizes within 0.1 %). S1R3 at
  65537 ran on a slower node (another msolve build: its degree-23 step took 12.5 h against 2.9 h at 65521) and stopped
  at an earlier point of that path than the one where the 65521 run reached 380 GiB; more time alone would not have
  answered it at 380 GiB (heuristic, from the common path).

**What the missing answers mean for the verdicts.**
- No new result and no grade changes. Verdicts 1-5, 8 and 10 do not depend on these runs and stand as written.
- Verdict 6 stays as corrected: V5 meets {KC1 = 0 != KC2} in a finite set (CLAIM, two primes). ST2 would have shown
  that set empty; stratum 2 is not decided, and open question 1 stays open.
- Verdict 7 stays: no non-Killing component of V5 in S1^o whose image in the constants has codimension <= 2 (CLAIM).
  Codimension 3 is not measured; open question 2 stays open.
- Verdict 9: the extrapolations (heuristic) agree with what was measured: S1R3 (estimated 300-500 GB) needs more than
  380 GiB, ST2 (estimated 2-4 TB) more than 380 GiB already in degree 20. Per stratum: S1 0.7 GB (4 unknowns), 23 GB
  (5), > 380 GiB (6); S2 0.5 GB (4), 9 GB (5), 148-164 GB (6), > 380 GiB (7). With ST1 (killed in degree 22), plain F4
  at 380 GiB and 48 h reaches neither top (S1, S2) nor rung 3 of S1.
- The evidence named under "Relation to the graph", "Missing" for the finite set of S2 (the census corollary) is
  heuristic for that set: the census sees a point of it only through an F_p-rational reduction at one of its seven
  primes, and a Galois orbit of size d has one at a random prime with probability only about 1/d (at least 1/d, by
  Chebotarev and the orbit-counting lemma).

**Graph.** The proposed fact (R5_sigma) keeps (i)-(iv) as written. In its evidence line for (iv), replace "The top of S1
is out of reach for plain F4 (killed at 380 GB in degree 22)." by:
> Plain F4 (msolve, 380 GiB, 48 h) reaches neither the top of S1 (ST1, killed in degree 22) nor rung 3 of S1 (S1R3)
> nor the top of S2 (ST2, killed in degree 20), at either prime; so (iii) is not sharpened to "empty" and (iv) not to
> codimension >= 3 (M136 REVIEW, addendum 2026-12-05).

and add `rounds/R15/cluster_out/M136_ST2/` and `rounds/R16/cluster_out/M136_{ST2,S1R3}/` to its files. Open questions
1 and 2 go into the graph as open (not as "running").

**Next steps** (replaces item 1 of "Next steps").
- Do not request S1c: its 8 slices have 7 unknowns each, the size of ST2, and the lane's own condition for it (S1R3
  finishing well under 380 GB) failed. Do not resubmit ST2 or S1R3 at 380 GiB: they would stop at the same place. The
  KC chart (lane, Ideas 0; 1.3-1.5x on slices) is unlikely to close the gap of ST2 (estimated 5-10x; heuristic).
- If nodes with about 1 TB are available, S1R3 is the run nearest to an answer (it got past its largest matrix);
  ST2 would be the more valuable answer (all of stratum 2) but is estimated at 2-4 TB.
- Otherwise the open parts (the finite set of S2, codimension >= 3 in S1) need another formulation, not a bigger F4
  run: the hand proof (lane, Ideas 2; open question 3: S4 and S3 first, then S2 with one order of stationarity),
  level-6 rows as extra equations (Next steps 2), and the census with the W conditions inside the enumeration (Next
  steps 4). An idea for the finite set of S2 alone: a census of S2 only (hF from KC1 = 0, then N_2 and E_1 solved for
  two unknowns, five enumerated) costs about p^5 per chart against p^7 for the full census (Next steps 4), so it can
  go to larger and more primes; it still sees only F_p-rational reductions (evidence, not a decision).
