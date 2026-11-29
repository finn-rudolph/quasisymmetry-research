Last updated 2026-11-28 23:58 by the R13 strategy agent (Claude Opus 5.5)

# Round 13 strategy

For the orchestrator and the user. Not refereed. Percentages and prices are my planning judgements unless a log is
cited. **[test]** marks a small run made for this note (Sec. 5; scripts and logs in `rounds/R13/strategy/`; one engine,
mod p unless said otherwise, so CLAIM level at best). **[brief]** marks a run of M120's brief writer
(`swarm/M120/brief/`, 28 Nov, not yet reviewed).

## 0. Strategy for (AX)(i) and (AX)(ii-a)

### Where things stand

Both statements are very probably true at every parameter point. What is missing is a certificate over Q at the
points that a generic certificate does not reach.

| | Exact over Q | Mod p (CLAIM) | Open over Q |
|---|---|---|---|
| (ii-a) first target | stage 15 off an implicit closed set Z', which contains h0 g0 = 0, and at the points of M112's membership list (`swarm/M112/REVIEW.md`, addendum: ACCEPTED, relative to the astra-AX exporter alone) | stage 10 on every piece at two primes, 6-37 h and 111-185 GB per plane run [f55883cb]; **[brief]** stage 15 in M112's presentation: `[1]` for both targets at both primes on the whole line rho = 1 (gamma free; 60 s, 1.9 GB) and on the lines gamma = 4, 8, -2, -4, -1/2, -3/2, 5/7 (rho free; seconds each); on h0 = 0, `[1]` at g0 = 1 | h0 = 0; Z'; an independent exporter |
| (i) | stage 10 off Z, with Z inside {h0 g0 s0 Delta = 0}, where Delta is a 1402-minor of degree <= 39,259 (M119 verdict 4; [fc3ae9bc]); five exact points, one with h0 = 0; dense open parts of the planes s0 = -2h0 and v = 0, and of the line (1, g0, 1) | stage 11 on all g0 s0 != 0 at two primes [0ff527cf, d8c90967]; stage 10: no F_p-point at 21 primes [73f54d5f]; **[test]** stage 10 is `[1]` mod 65521 on the whole line (h0, s0) = (1, 1), g0 free, in M119's compact presentation (110 s, 1.2 GB) | Z (a surface); the plane h0 = 0 |

On every line tested, then, the exceptional points of the generic certificates are artifacts mod p.

Every route over Q has stalled at the same step: the exceptional set of a generic certificate is cut out by minors of
a large matrix, and nobody could write it down.
- Precedent: X47's curve D(h, s) = 0 for (AX0)(i), a 1769-minor with deg D(3, s) >= 2600, never expanded. M108
  found its true part only on two lines mod p [6957894c].
- The one two-parameter closure over Q is M57's second target of (ii-a) on the whole plane. It worked because its
  certificates were small. Three column orders of a 210 x 210 system gave explicit denominators of degree 161-223,
  and a local intersection lemma showed that they have no common zero (`swarm/M57/theorem.md`, Lemma C; K67).

### What would settle each, for all parameters

(AX) at finite stages lets every point use its own stage. So a proof is a finite stratification of the real
parameter space, with an exact certificate at some stage on each stratum.

- **(ii-a): two parameters (h0, g0), g0 != 0.** Theorem 1 needs only g0 (g0 - 4h0) > 0.
  - On h0 != 0, in M112's coordinates (rho, gamma) = (h0^2, -g0/(2 h0)):
    - the generic certificate (done);
    - an explicit finite list of curves containing Z';
    - on each curve, a one-parameter certificate, with finitely many exceptional points. Parametrise the curve if it
      is rational; otherwise work over Q[rho, gamma]/(f). Where the stage-15 matrix drops rank along a whole curve,
      use other multipliers or stage 16 there;
    - each real leftover point decided by itself, at any stage. One rank mod p plus the generic upper bound does it
      when the point is off the rank-drop locus (M112's membership test).
  - The line h0 = 0 needs its own presentation: the experiment's pivots are not units there. Then a one-parameter
    certificate over Q(g0), with its exceptional g0 found from the gcd of two minors and each fibre decided. Template:
    M119's `ZERO_H_SAMPLE.md` (80 s at its size).
- **(i): three parameters, s0 != 0.** The same with one more level: surfaces, then curves, then points. The plane
  h0 = 0 (two parameters) needs a presentation of its own.

The question is how to make the exceptional sets explicit. Four ways, with what is known about each:

| Way | Status |
|---|---|
| Minors (determinantal locus) | Works for one parameter (`ZERO_H_SAMPLE`: minors of degree 714 and 750). For two or three parameters the minors have degree in the thousands (X47; M119's bound 39,259). Do not use. |
| **Pivots and contents of a recorded fraction-free elimination of the full Macaulay matrix over Z[params]** | Wherever no recorded polynomial vanishes, the rows set aside stay in the row space and have nonzero pivots, so the rank lower bound holds. Their irreducible factors give an explicit curve list. **[test] T4:** for M112's (ii-a) A_O (2396 x 1394), the 813 pivots have total degree at most 34 (most at most 16) and at most 50 terms, in 13 s. For M112's (i) at stage 15 in three parameters, the 478 pivots have total degree at most 24. **[test] T5:** the full A (4812 x 4430) has rank 3849 = n - nu at the test point mod 32003. Its elimination over Z ran out of 3.5 GB after 7 min with the experiment's dense layout, so it is unfinished. **The most promising way.** |
| Groebner basis over the parameter field (Groebner cover) | **[test] T3:** Singular std of the 17 polynomials plus the Rabinowitsch row over F_32003(rho, gamma) gave no answer in 18 min. Expensive; second choice. |
| One identity with no exceptional set, (rho gamma)^a r2^m in the ideal (and the analogue for (i)) | Mod p it is cheap on lines (above). Over Q it needs a certificate whose degree in the parameters is probably in the hundreds or more: no route yet. Keep it as a CLAIM-level map of where the true failure set is empty. |

If the recorded elimination gives factors of high degree, fall back to M57's shape. That means two or three
certificates with explicit low-degree denominators, from other column orders or other multiplier sets, plus a proof
that they have no common real zero.

### Route, in order

1. **(ii-a) first.** It has two parameters, a precedent (M57), and the biggest payoff per step. With it, Theorem 1's
   container form [30948700] needs no open input: the whole case s0 = 0 is excluded, and a field's crossing data must
   lie in pi(E_T(R)), inside M119's hypersurface. Order:
   - the explicit curve list for Z' (recorded elimination);
   - h0 = 0;
   - a certificate on each curve;
   - the real leftover points.
2. **Independence in parallel.** No (ii-a) result counts until an exporter independent of astra-AX's agrees
   (`rules/COMMON.md`). An independent lane working from `statements/AX.md` also gives a second certificate with a
   different exceptional set, which is what M57's shape needs.
3. **(i) next, by the same method, once (ii-a)'s curve step has worked.**
   - First the explicit surface list, from M112's stage-15 (i) certificate (its upper-bound pivots have total degree
     <= 24 in (alpha, gamma, rho), **[test] T4(i)**) or from M119's stage-10 matrix.
   - Then the plane h0 = 0, a two-parameter problem to which the (ii-a) method applies unchanged.
   - The surfaces' own certificates (two parameters each) come after these.
4. **Then (AX0)(i) on X47's curve D(h, s) = 0** (Theorem A0), by the same method: it has the shape of (ii-a)'s plane.

### Odds and price

- (ii-a), explicit curve list for Z' with all factors of degree <= 50: 65%.
- (ii-a) on h0 = 0, exact, this round: 55-70%.
- (ii-a) at every real point:
  - 20-30% this round;
  - about 50% within three lane sessions of about 10 h each.
  - Cluster only for a large elimination (if the full A does not fit 6 GB) or for a multimodular reconstruction (M57
    needed 64-90 primes and wrote 37-162 MB per certificate).
- (i) at every real point: under 5% this round; 20-30% over the next three rounds. T4(i)'s low degrees are
  the reason for the upper end; three levels of strata are the reason it is not higher.
- With both, and an independent exporter for each, Theorem 1 [c288533e] holds with no open finite input, under its
  own hypotheses: vacuum, stellarator symmetry, nested tori, an elliptic axis, a crossing in normal form (W != 0
  there).

## 1. Recommendation: lanes to start now, in order

1. **M120, with the changes of Sec. 2.1: (ii-a) at finite stages.**
   - Setup: in the repository, Claude Fable xhigh, cores 0-7, at most 6 GB, 10 h, cluster by request.
   - Steps:
     - (a) The explicit curve list: record pivots and contents of a fraction-free elimination of M112's full A over
       Z[rho, gamma] (T5's `pivot_full.c` with a sparse row layout, or over F_p[rho, gamma] first for the factor
       list), and factor them.
     - (b) h0 = 0 at stage 15 or 16 over Q(g0).
     - (c) A certificate on each curve.
     - (d) The real leftover points.
   - Stop rule: if a factor of degree above about 100 appears, or (a) does not fit 6 GB in two hours, price M57's shape
     instead. Do not try to compute minors.
2. **X59: an independent second engine for (ii-a).**
   - Setup: an independent lane outside the repository (`rules/INDEPENDENT_LANE.md`), Codex Astra at xhigh or ultra,
     cores 8-11, 6 GB with `OOMPolicy=continue` (R13 lesson), 4-6 h.
   - Give it `statements/AX.md`, part (ii-a) only, and the task: the first target at finite stages for every real
     (h0, g0) with g0 != 0, h0 = 0 included, at any stage, with exact certificates.
   - Tell it that the generic case is known at some stage, but give it none of M112's code or coordinates.
   - Ask it to export its equations and its conclusions at five rational points named by the orchestrator, for the
     comparison.
   - This is the format of the user's astra experiments: R13 `LESSONS.md`, "Fresh agents on clean statements".
3. **No (i) lane yet.** Start it when M120's step (a) has produced the curve list, or at once if the user wants two
   proof lanes. Setup: in the repository, Fable or Opus xhigh, cores 12-15, 4 GB, 8 h. Order: the explicit surface
   list (a recorded elimination of M112's full (i) matrix), then the plane h0 = 0, then the surfaces.
   - Meanwhile, an optional cluster request maps the true failure set of (i) mod p: msolve on M119's ten residuals
     with (h0, g0, s0) as unknowns and guard h0 g0 s0, mod 65521 and 65519, plus the planes h0 = 1 and h0 = 3
     (`rounds/R13/strategy/t1_m119_unit.py`; 32 cores, up to 200 GB, 24 h).
   - It is not a step towards a proof over Q. Skip it if cluster time is short.
4. **Keep the fourth slot for referees:** M120's referee, the comparison of X59 with M112, and cluster checks.

## 2. Assessment

### 2.1 M120 as proposed

*What it would settle:* (ii-a) at finite stages at every real (h0, g0). Hence [30948700] with no open input (Sec. 0).
The proposal targets the right statement in the right order (Z', then h0 = 0). Four changes:

1. **How to make Z' explicit.** As a determinantal locus Z' is out of reach. It is where a 4812 x 4430 matrix of rank
   3849 drops rank. The entries have degree up to 21 in (rho, gamma) **[brief]**, so a single minor has degree in
   the thousands, as X47's D did. Use instead the pivots and contents of a recorded fraction-free elimination of the
   full matrix. They give an explicit curve list containing Z' (Sec. 0). T4 says that their degrees are probably
   small. T5 says that the experiment's dense layout needs more than 3.5 GB for the full matrix.
2. **M119's dual-functional bound** is an upper-bound tool. It explains the generic nullity (the length of the scheme
   at infinity), but it says nothing about where the rank drops; that is the lower-bound side. Optional.
   - M119's zero-h route is the right template for h0 = 0.
   - **[brief]** on h0 = 0, the 29 unscaled equations are `[1]` at g0 = 1 in 0.2 s; with g0 free, the run ran out of
     3 GB. So step (b) needs a better elimination order, as M112 said.
3. **The second exporter inside M120 would be internally checked** (`rules/COMMON.md`: one's own checks are never
   independent). Put it in X59.
   - Fallback if X59 fails: a separate agent in the repository compares the 29 coefficients with the M119 referee's
     direct engine (`swarm/M119/review/direct_engine.py`, written from the statement's definitions).
   - The comparison is at stage 15, s0 = 0, at rational points, through the dictionary between line data and
     harmonic Cauchy data.
4. **10 h covers steps (a) and (b), and the first curves.** All curves plus the leftover points are probably a second
   session.

*First decisive test:* step (a) on the full A, 1-2 h. *Odds:* in Sec. 0. *Price:* 10 lane-hours; the cluster only if
the full elimination does not fit.

### 2.2 X58's four lanes (`swarm/X58/strategy.md`, written 27 Nov, before M112's check and M119)

The premises are mostly right as of 27 Nov, but X58's Theorem 1 row is outdated.
- It treats both inputs as open in characteristic zero with whole-domain two-prime units only, and points to the
  one-prime lift (X43).
- Now the (ii-a) first target is exact at stage 15 off Z', and (i) has an explicit containing hypersurface. For both,
  the rational certificate route replaces the one-prime lift.

None of the four lanes serves (AX)(i) or (ii-a) directly.

| Lane | What success settles | Premise check | Verdict |
|---|---|---|---|
| 1. A0 over Q on model J's charts (rank-four algebra), Codex xhigh, 2-4 lane-days | Theorem A0 [881d8f5d]; its last finite input is (AX0)(i) on X47's curve D(h, s) = 0 [6957894c] | Right: (AX0)(i) is exact on h = 0 and off D; the rest is mod p only [ea4faafd]. It is the same problem as (ii-a)'s plane: an implicit exceptional curve over a two-parameter base. | **Park** until M120's step (a) shows whether recorded eliminations give low-degree curves; then run that method on A0, or X58's algebra if it does not. X58's first-result odds (45-65%) look high to me: 40-55%. |
| 2. Conserved differential at the exceptional crossings (I116), Fable xhigh, 0.5-2 lane-days | Theorem 1 through the containers, by a first integral of an actual field (not a finite-stage statement) | Partly outdated. M65's real E_T jet is already excluded at stage 10 [13aaadad]. M92's E_A jet [5b284e96] matters only while (ii-a) is open: settling (ii-a) makes E_A irrelevant. | **Park.** Revisit only if the certificate route leaves real exceptional points that it cannot decide. |
| 3. Pressure velocity on the actual lower system (I124/U44), Codex xhigh, 2-4 lane-days | Theorem A_p [190c9e49], one step of three | Correct; the user parked pressure | **Park.** X58's full odds: 2-5%. |
| 4. Strained general-vacuum sheet (I125), Fable xhigh, 2-4 lane-days | Theorem G for curves [313adedb] | Correct; an exploration | **Park.** X58's full odds: 3-8%. |

### 2.3 X58's other programmes

- **I119 (direct rational membership by F4 provenance):** the way to build the one-identity certificate (Sec. 0) if
  that is ever wanted. Park it with A0.
- **I121 (Hermite signatures):** keep it for the last step. The statement is about real jets, so at a leftover point
  where complex jets survive, a count of real solutions can still close it. Not needed before leftover points exist.
- **I120/I117, I122/I109, I123, I126/I113:** park (A0, pressure, G*).
- **X58's dependency list:** agreed that a slice census, one more prime, or a duplicate of X43's boundary work
  changes nothing.

### 2.4 A better lane?

None for this round beyond M120 (changed) and X59. If the user prefers, X59 can be run exactly in the format of their
own experiments, which produced the best results of the last two days in 1-2 hours each: a one-paragraph brief plus
the statement.

## 3. Drop or park

- **Drop:**
  - the one-prime and modular-lift routes for (i) and (ii-a): X43's plane at 65521 (I65; M112 idea 5), follow-ups
    of W11ALL's edges (X45, X48, X51);
  - more primes, censuses and slices on (AX);
  - any attempt to expand a determinant circuit (X47's D, M119's Delta, M112's minors).
- **Park:**
  - X58's four lanes (Sec. 2.2), and I116-I126 except I121;
  - sampling of E_T(R) and E_A(R) (M81-style). It decides nothing without a completeness argument (K66, K88) and
    becomes unnecessary if the certificates succeed.
- **Later:** (AX0)(i) on D(h, s) = 0 by the method M120 establishes; pressure (AX_p) after Theorem 1.

## 4. Rules and process

- `swarm/sw run ORCH` gives cores 16-17 only (there is no `swarm/.state/ORCH.cores`), not 16-19.
- `SW_MEM_GB` must be an integer: `3.5` makes `swarm/sw` print `integer expected` and skip its check against the
  available RAM. The scope still gets the cap.
- swarm.slice has one memory limit for all agents' runs (9 GB on 28 Nov). At 23:11 my plane test (3.5 GB) and the
  M120 brief writer's test A (3.3 GB) reached it together, and the kernel killed both: neither is a result.
  - The brief writer's test A (the (ii-a) plane with the parameters as unknowns, mod p) should be rerun when nothing
    else is running.
  - Before a test of more than 2 GB, check `free` and the other agents' runs.
  - The orchestrator could give each concurrent agent its own memory share.
  - (A lesson for R13's `LESSONS.md`, if the orchestrator agrees.)

## 5. Tests run for this note

All ran through `swarm/sw run ORCH` (cores 16-17). msolve is the machine's admitted master build.

| Test | What | Result | Log |
|---|---|---|---|
| T1 point | M119's ten stage-10 residual numerators (A, B, C, Y, Z = a40, a41, a42, a30, a31; necessary conditions wherever h0 g0 s0 != 0, M119 verdict 4) at (h0, g0, s0) = (1, 1, 1), mod 65521 | `[1]`, 0.1 s (a calibration; known exactly) | `t1_point_111.txt` |
| T1 line | the same with g0 an unknown, (h0, s0) = (1, 1), guard g0 | `[1]`, 110 s, 1.2 GB: on this line every exceptional g0 of M119's certificate is an artifact mod p | `t1_line_h1_s1.txt` |
| T1 plane | g0 and s0 unknowns, h0 = 1, guard g0 s0 | killed by the slice memory limit at 3.5 GB after 4.5 min: not a result | `t1_plane_h1.txt` |
| T3 | Groebner basis of M112's 17 stage-15 (ii-a) polynomials plus z r2 - 1 over F_32003(rho, gamma) (Singular std) | no answer in 1100 s (0.24 GB): not a result. A generic GB over the parameter field is expensive. | `t3_std_Fp.txt` |
| T4 (ii-a) | the experiment's fraction-free elimination of A_O over Z[rho, gamma] (`pivot_degrees.c`, a copy of `parameter_rank.c` that prints the pivots' degrees) | exit 0 (the bound 813 holds again); 813 pivots, 809 of positive degree, total degree <= 34 (the last one; most <= 16), <= 50 terms, <= 143-bit coefficients; 13 s | `t4_pivot_degrees_iia.txt` |
| T4 (i) | the same for M112's (i) at stage 15 over Z[alpha, gamma, rho], with the experiment's stored schedule | exit 0 (the bound 478 holds again); 478 pivots, 253 of positive degree, total degree <= 24, <= 188 terms, <= 145-bit coefficients; 708 s on two cores | `t4_pivot_degrees_i.txt` |
| T5 | the full A (4812 x 4430) of the (ii-a) certificate: a schedule mod 32003 at (7, 5), then the recorded elimination over Z[rho, gamma] (`pivot_full.c`) | the schedule has 3849 = n - nu steps (95 s); the elimination over Z ran out of its 3.5 GB cap after 7 min: unfinished, not a result | `t5_explicit_Zprime.txt` |

Inputs:
- M119's residuals: `full_residuals.txt`, written by `swarm/M119/review/gen_full.py` (sha256 f75c7748...;
  regenerate as in T1's docstring, 4 s; 2.9 MB, not in git).
- M112's matrices: built by the experiment's own code (`swarm/M112/astra/`) through `swarm/M112/review/pipeline.py`.
  The (ii-a) parameter_rank input has sha256 5084e4f0..., as in M112's `pipeline.txt`.
