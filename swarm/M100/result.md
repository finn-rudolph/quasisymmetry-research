Last updated 2026-11-26 14:13 by M100 (Claude Opus 5.5)

# M100 result: the expected-dimension count of (AX_p), even sector

**Status.** Lane stopped: items 1-4 answered. All ranks are exact mod p at random points from one engine (qslib's
pcross), so the measured counts are **CLAIM** (two primes on the generic stratum, one prime on most special strata).
Expected dimensions read from them are **heuristic** (K9). No cluster job, nothing pending.

## 0. Short answer

- **(i)** (five parameters). The stage-L system has excess eps_v(L) + L - 5, where eps_v is the vacuum excess (M40's
  cubic, PRIOR_ART Sec. 3). This was measured at stages 9-14; the stage-13 and 14 values were predicted before the runs.
  Up to stage 10 the slice map is dominant, so the failure set is expected to fill the parameter space. That agrees with
  M35's non-unit stage-10 slice. From stage 11 on the failure set is expected to be empty, with **margin 6 at stage
  11** and 17 at stage 12. The margin on every special stratum tested is 7-9.
- **(ii-a)** (s0 = 0, four parameters). Excess eps_v(L) + L - 6. Stage 10: a hypersurface of the parameter space for
  the first target and a surface for chart B. Stage 11: empty, with **margin 8** (chart B 9). On strata the margin is
  9-11.
- **A finite stage is expected to settle (AX_p) generically, and it is stage 11.** A five-parameter campaign should
  target stage 11 for (i) and (ii-a); (ii-b) already holds at stage 10, by the records and by the refined count of
  Sec. 3. Pressure costs exactly one effective unknown per stage against vacuum (Delta = 5 - k^2 instead of 4 - k^2),
  plus two parameters. Together these give the stage-11 threshold.
- **Records.** The count reproduces all vacuum records tested at stages 9-10, including the h0 = 0 and 16 h0 + g0 = 0
  strata. It also reproduces the pressure records for (i), (ii-a) at stage 11 and K7's "almost a line" (chart B at
  stage 9). Two pressure records disagree with the plain count, in the same direction: the count is **pessimistic for
  part (ii)**.
  - (ii-b) at stage 9 is explained by a forced zero, s1 = 0 from the stage-5 row. The refined count matches the records
    exactly.
  - Chart B at stage 10 is not explained.
- **Odd sector**: an engine would take about 1000-1200 lines, roughly 40 % adapted from existing code: a Cartesian
  pressure jet library from M35's cart8.py, an M40-type model, and dual-number linearisation from this lane's
  pcounts.py. That is 1-2 lane-days, mostly validation, and the compute is negligible. Not built (Sec. 5).

## 1. Method and checks

`pcounts.py` runs the reference engine `qslib.engines.pcross.crossing` (M35's pcross, pressure and vacuum) unchanged.
Its coefficient base is replaced by dual numbers (`DualSerBase`): every unknown and parameter is (random value) + eps,
and each coefficient carries a value and a gradient mod p. The engine therefore returns the stage-L conditions
E_n[X^r] (n + r <= L - 1) as values and gradients at a random point of the coordinate space, not on the variety. This is
the computation `prior/counts.py` does for M40's model. Stage 12 takes 18 s and 0.1 GB, stage 14 takes 100 s.

For each stage the script reports the following.

| Quantity | Meaning |
|---|---|
| new unknowns | listed by kind |
| S | the unknowns that occur |
| R | the rows |
| r_c | the rank with the parameters fixed |
| r_P | the rank with the stratum's parameter directions added, split into core (hh, g0, s0) and profile (c0, p0) |
| fibre | S - r_c |
| overdetermination | R - r_c |

Rows that vanish identically on a stratum are dropped.

How the failure set is read off. Let d be the dimension of the stratum's parameter space.
- If R = r_c, the slice map is dominant and solutions are expected over every parameter point.
- If R > r_c, the failure set has expected dimension d - (R - r_c). Its margin is R - r_c - d (also R - r_P whenever
  the parameters add full rank, which they do here).

Checks (internal):
- **Dual numbers against the exact polynomial engine** (unpatched, every Jacobian entry compared). All five parameters
  symbolic: stage 7 (seed 1) and stage 8 (seed 2), OK. Numeric slice, unknown columns, stage 10: (i) at 65521 and
  s0 = 0 at 32003, OK (`runs/check_slice_L10_i.txt`, `runs/check_slice_L10_iia.txt`, 28 x 56 entries each).
- **Second engine for the count.** With vac = 1 the line system gives R - r_c = 5, 17, 29, 50, 71 at stages 10-14.
  These equal -eps_e of PRIOR_ART, computed in M40's model, a different engine and different coordinates. Stages 13 and
  14 are out of sample for the prior-art cubic too (`runs/vac_i_gen_L14_65521.txt`).
- **Two primes** (65521 seed 1; 32003 seed 2) on the generic stratum: every rank is equal, in all four pressure parts
  and in vacuum (`runs/*_gen_*.txt`).

## 2. Item 1: the even-sector counts (pressure line system at an axis-type point)

### 2.1 Part (i): s0 a parameter; 5 parameters (`runs/pr_i_gen_L14_65521.txt`, `runs/pr_i_gen_*.txt`)

| stage | new unknowns | S | new rows | R | r_c | r_P | fibre | R - r_c | excess | failure dim (of 5) |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | a5 s4 nr5 ni5 p2 l2 | 20 | 4 | 10 | 10 | 10 | 10 | 0 | 8 | 5 (all) |
| 9 | a6 s5 nr6 ni6 | 24 | 9 | 19 | 19 | 19 | 5 | 0 | 4 | 5 (all) |
| 10 | a7 s6 nr7 ni7 p3 l3 | 30 | 9 | 28 | 28 | 28 | 2 | 0 | 0 | 5 (all) |
| 11 | a8 s7 nr8 ni8 | 34 | 16 | 44 | 33 | 38 | 1 | 11 | -11 | **-6** |
| 12 | a9 s8 nr9 ni9 p4 l4 | 40 | 16 | 60 | 38 | 43 | 2 | 22 | -22 | -17 |
| 13 | a10 s9 nr10 ni10 | 44 | 25 | 85 | 43 | 48 | 1 | 42 | -42 | -37 |
| 14 | a11 s10 nr11 ni11 p5 l5 | 50 | 25 | 110 | 48 | 53 | 2 | 62 | -62 | -57 |

Excess = S - f - R, where f is the number of free (idle) directions: 1 at odd stages and 2 at even stages. f is
measured as the fibre at the overdetermined stages 11-14. The constant-direction test (`--idle`, two points) finds one
constant idle direction at stages 8, 10 and 12 and none at odd stages. The other is of the vacuum type, which is not
constant. At stage 10 the excess 0 is M35's "9 conditions in 9 unknowns after elimination".

From stage 11 the core directions (hh, g0, s0) add rank 3 and the profile directions (c0, p0) add 2: no parameter
direction is absorbed.

**Closed form** (measured at 9-14). Notation:
- rows of stage L: E_n[X^(L-1-n)] for n = 4, 6, ..., L-1 (n - 3 each), so k^2 new rows with k = floor((L-3)/2);
- new unknowns of stage L: a_(L-3), s_(L-4), nr_(L-3), ni_(L-3), and p_m, l_m with m = (L-4)/2 at even L, so
  S(L) = 4(L-4) + 2 floor((L-4)/2);
- eps_v(L) = -(j-3)(2j^2+6j-5)/3 at L = 2j+3, and eps_v(L) = eps_v(L-1) + 4 - k^2 at even L.

Then

    excess_p(L) = eps_v(L) + L - 5,     failure dim of (i) = 5 + excess_p(L) = eps_v(L) + L     (L >= 10).

Per stage, pressure adds exactly one effective unknown: Delta_p = 5 - k^2 against Delta_v = 4 - k^2.

### 2.2 Parts (ii): s0 = 0; 4 parameters (hh, g0, c0, p0)

The new unknowns per stage shift by one compared with (i). With s0 = 0 the stage-5 row involves only s1, nr2, ni2;
a_(L-4) enters at stage L; and p_m, l_m enter at odd L = 2m + 5. So every forced lowest deviation delays the tails by
one stage.

| stage | first target: S R r_c, R - r_c, failure dim | chart B (nr2 = 0) | (ii-b) plain (n2 = 0) | (ii-b) refined (also s1 = 0) |
|---|---|---|---|---|
| 8 | 17 10 10, 0, all | 16 10 10, 0, all | 15 10 10, 0, all | 13 9 9, 0, all |
| 9 | 23 19 19, 0, all | 22 19 19, 0, all | 21 19 19, 0, all | 17 18 17, 1, **3** |
| 10 | 27 28 27, 1, **3** | 26 28 26, 2, **2** | 25 28 25, 3, 1 | 23 27 22, 5, **-1** |
| 11 | 33 44 32, 12, **-8** | 32 44 31, 13, -9 | 31 44 30, 14, -10 | 27 43 27, 16, -12 |
| 12 | 37 60 37, 23, -19 | 36 60 36, 24, -20 | 35 60 35, 25, -21 | 33 59 32, 27, -23 |
| 13, 14 | R - r_c = 43, 63 (dims -39, -59) | | | |

Logs: `runs/pr_iia_gen_*.txt`, `pr_iia_gen_L14_65521.txt`, `pr_chB_gen_*.txt`, `pr_iib_gen_*.txt`,
`pr_iib_s1zero_gen_*.txt` (two primes each).

Closed forms (stages 10-12; first target to 14):

| part | excess |
|---|---|
| first target | eps_v + L - 6 |
| chart B | eps_v + L - 7 |
| (ii-b), plain | eps_v + L - 8 |
| (ii-b), refined | eps_v + L - 10 |

Vacuum, in the same order: eps_v, eps_v - 1, eps_v - 2, eps_v - 3.

The refined (ii-b) count is justified in Sec. 4. On s0 = n2 = 0 the stage-5 row is exactly -(16 hh + g0) s1 / 8
(printed with all four parameters symbolic). So s1 = 0 is forced off 16 hh + g0 = 0, and the count has to be taken
there (K9: "compute the rank on the stratum").

### 2.3 Special strata (stage 11 margin = -(failure dimension) inside the stratum)

| stratum (codim) | (i) | (ii-a) first target | chart B | (ii-b) plain |
|---|---|---|---|---|
| generic | 6 | 8 | 9 | 10 |
| 16 hh + g0 = 0 (1) | 7 | 9 | 10 | 10 (stage-5 row vanishes) |
| 32 hh + g0 = 0, 8 hh + g0 = 0, c0 = 0, p0 = 0, l0 = 0 (1) | 7 | 9 | 10 | 11 |
| 16 hh + g0 + 8 s0 = 0 (1) | 7 | - | - | - |
| **hh = 0** (1) | 8 | 10 | 11 | 12 |
| hh = 0 and c0 = 0; hh = 0 and 16 hh + g0 + 8 s0 = 0 (2) | 9 | 11 (first) | - | - |

Every stratum has the generic ranks except **hh = 0**, where r_c drops by one in every part from stage 10 on (stage 9
for (ii-b)). That adds a fibre direction and raises R - r_c by one, so stage 11 is still overdetermined there.
- At stage 10 on hh = 0, (i) is overdetermined by 1. Its failure set inside {hh = 0} is a hypersurface, while generic
  stage-10 solutions fill the parameter space. So solutions must escape to infinity as hh -> 0.
- This is consistent with Lemma F_p's table, where hh multiplies the leading E6_re41 coefficients (D3, D4 ~ hh^2).

Logs: `runs/pr_{i,iia,chB,iib}_{hh0,g16,g32,g8,c0,p0,l0,g16s,hh0+c0,hh0+g16s}_65521.txt` (one prime).

## 3. Item 2: expected dimensions, first empty stage, margin

| part (parameters) | stage 9 | stage 10 | stage 11 | stage 12 | first expected-empty stage, margin |
|---|---|---|---|---|---|
| (i) (5) | all | all | -6 | -17 | **11, margin 6** |
| (ii-a) first target (4) | all | 3 (a hypersurface) | -8 | -19 | **11, margin 8** |
| (ii-a) chart B (4) | all | 2 | -9 | -20 | 11, margin 9 (records: 10, see Sec. 4) |
| (ii-b) refined (4) | 3 (a hypersurface) | -1 | -12 | -23 | **10, margin 1** (as recorded) |
| vacuum (i) (3) | all (finite fibres) | -2 | -14 | -26 | 10, margin 2 |
| vacuum (ii-a) (2) | all (finite fibres) | -3 | -15 | -27 | 10, margin 3 |

**A finite stage is expected to settle (AX_p) generically: stage 11.** The margins at 11 are large (6 for (i), 8 for
(ii-a)), and no stratum tested reduces them. A five-parameter run should target **stage 11**. Stage 10 cannot work for
(i): the count says solutions are expected over every parameter point (M35 found the slice non-unit), not merely over a
thin set. Stage 12 buys margin (17) at a much higher cost.

The margin also measures how many stage-11 rows one may drop and still expect emptiness (`subsets.py`,
`runs/subsets_{i,iia}_65521.txt`):

| rows used at stage 11 | (i) failure dim | (ii-a) failure dim |
|---|---|---|
| all 44 | -6 | -8 |
| 2 of the 7 level-10 rows E10_* | -1 | - |
| no level-10 row | 1 (a curve) | **-1** |

So (ii-a) is expected empty at stage 11 even without the level-10 slaving (`--maxlevel=8`). That is a cheaper
generator, and an untested prediction.

## 4. Item 3: check against the records

| record | count | agrees? |
|---|---|---|
| vacuum (i) stage 9: 535 points per slice; stage 10 holds | finite fibres; margin 2 | yes |
| vacuum (i) on h0 = 0 at stage 9: "apparently a curve" (K7) | failure dim 1 in the (g0, s0)-plane | yes |
| vacuum (ii-a) stage 9: 338 jets per slice (M52, K9); stage 10 holds | finite fibres; margin 3 | yes |
| vacuum (ii-a) on h0 = 0 at stage 9: finitely many g0 (b99154b5) | dim 0 on the line | yes |
| vacuum chart B stage 9: a curve E_q / C_B (d5eeb6cf, M52) | dim 1 | yes |
| vacuum (ii-b) stage 9: holds off g0 (16 h0 + g0) (M31 exact); <= 248 points on 16 h0 + g0 = 0; stage 10 holds (M54) | refined: margin 1 off the line; on the line (stage-5 row vanishes) dim 0; stage 10 margin 5 | yes |
| (AX_p)(i) stage 10 non-unit on (1,6,1/2,-1/3), s0 = 3/2, "square, 9 in 9" (M35) | all; excess 0 | yes |
| (AX_p)(i) stage 11 on 5 slices (incl. hh = 0, 16 hh + g0 = 0) and a point of 16 hh + g0 + 8 s0 = 0 | margins 6, 8, 7, 7 | yes |
| (AX_p)(ii-a) stage 10 slice: 13 conditions in 12 unknowns after elimination (M35) | R - r_c = 1, fibre 0 | yes |
| (AX_p)(ii-a) stage 11 on 3 slices | margin 8 (9 on 16 hh + g0 = 0) | yes |
| K7: chart B at stage 9 non-unit at 100 of 101 points of an hh-line | all | yes |
| chart B at stage 10 on lines (hh-line, g0-line, hh = t g0) | dim 2 in 4-space: lines miss it | yes |
| **chart B at stage 10 on 7 whole (c0, p0)-planes** (M47 R2, R5) | the profile directions alone make the map dominant, so every plane should meet the failure surface in finitely many points | **no**: count pessimistic, cause not found |
| **(ii-b) at stage 9: holds on 18 slice runs, fails at 16 p0 on a line** (M35) | plain: all | **no**; refined (s1 = 0 forced): a hypersurface, **yes** |
| (ii-b) stage 10: s1 for all four parameters; nr3 chart on planes; hh = 0, 32 hh + g0 = 0 (G4, G4G) | refined: margin 1; on 16 hh + g0 = 0 (no forcing) dim 0 | yes |

Why the plain count fails for (ii-b) at stage 9 (`iib9_structure.py`, `runs/iib9_structure.txt`).
- On a generic slice the reduced system is 9 polynomials in 11 unknowns, so the plain count expects solutions. But
  msolve gives the base ideal **(s1, nr3, ni3)**: the zero set is the Killing family only.
- Row 0 is c·s1. Once s1 = 0, rows 1-8 no longer involve a5, p2, l2 (they entered only through terms with s1), so 8
  rows remain in 7 unknowns (nr3, ni3, a2, a3, a4, p1, l1).
- Row 1 is linear in n3 with constant coefficients, and row 2 has coefficients affine in a2 only.
- The plain count, at a random point where s1 != 0, credits a5, p2 and l2 as useful unknowns. On the forced locus they
  are not.

**General reading.** In parts (ii) the conditions vanish on the Killing family (s = n = 0 with a, p, l free), which is
much bigger than the expected dimension. Near it they are triangular in the lowest deviations. A generic-rank count is
reliable only after the forced zeros are imposed. For (i), s0 != 0 is a parameter, there is no Killing component, and
the count is validated by every record.

K10 (isodynamic guard). Isodynamic jets (F = F(psi) along the line) have F'(x0) = p'(x0) = 0 at a = 0, hence
K(x0) = 0. (AX_p)'s normalisation K(x0) = 1 therefore excludes them; no guard is needed (heuristic argument, one line).

## 5. Item 4: the odd sector (not built)

**What depends on vacuum.** All of M40's engine (`swarm/M40/m40_engine.py`, 373 lines) is built on the vacuum (chi, u)
witness system: M16's `vj.py` (351 lines), M21's `gen21.py` and `lib21.py` (175 lines); M36's `jetsys.py` (164 lines,
independent) is vacuum too. Specifically:
- B = grad chi with a harmonic basis for chi;
- the bilinear structure, which M40 uses for exact first-order odd arithmetic through G·d²F/dchi du;
- the normal form jet2 (Hess chi, grad u);
- the level structure (u_k at level k + 1), and the syzygy div[u,B] + B.grad div u = 0.

With pressure the unknowns change and the system stops being bilinear. The new unknowns are (B, psi) with
u = (B + grad psi x B)/F and the profile Taylor coefficients p_n, l_n. The system (S) has cubic terms (F u) and profile
compositions P(psi), l(psi).

**What carries over.**
- M35's referee script `swarm/M35/review_checks/cart8.py` (259 lines) already computes the residuals of (S) in Cartesian
  coordinates (python-flint mpoly), and `v3_cartesian.py` (122) does too.
- M40's parity bookkeeping and output format (inv, odd, ranks C and M).
- This lane's dual-number base, which replaces M40's bilinear trick. The odd directions are the epsilons, and the
  derivative is exact to first order for any polynomial system.

**Estimate.**

| part | lines | content |
|---|---|---|
| (a) Cartesian jet library for (S) | 300-400 | residuals by level, profile composition, the per-level linear solve with constant pivots (pline's pivots n·kappa, K, constants) |
| (b) axis-type normal form with pressure | ~80 | 2-jet in (h0, g0, s0, p0, l0), from M35 theorem.md Sec. 5: a1 = g0/2 - 2 hh + 2 s0, K(x0) = 1, m_v(x0) = 1 |
| (c) M40-type model | ~350 | sigma parity of B, psi; kernel bases per level (expected n + 7 per level, M19/X32: vacuum + 2); first-order odd part by dual numbers; inv and odd rows; rank C, rank M |
| (d) tests | ~250 | listed below |

Tests for (d):
1. The even sector must reproduce this lane's tables (S, R, r_c at stages 4-12, generic and strata), an independent
   check of pcross.
2. P = l = 0 must reproduce M40's even and odd ranks (PRIOR_ART table, stages 8-12) and the 5 + 4 idle directions
   (bcdabf6c, 176699ef).
3. Fact 1_p: the Killing family with arbitrary profiles satisfies every condition. The Solov'ev jet (M35 v6) does too.
4. cart8-style residuals vanish at constructed jets.
5. Two primes.

In all ~1000-1200 lines, about 40 % adapted. One lane of 1-2 days, mostly validation; compute is negligible (stage 12
in minutes with dual numbers).

An alternative is a non-symmetric extension of pline/pcross: about 500 lines, but the slaving and the gauge
normalisation would have to be re-derived for the opposite-parity coefficients. It is riskier.

Prediction for that engine (heuristic). Odd conditions per stage unchanged (C_o = m^2), as for the even rows
(Prop. 1(b); measured: R is the same with and without pressure). If the odd kernel gains on average one coordinate
per level, like the even sector, the general count (AXG_p) would be about +1 at stage 10 and about -18 at stage 11, so
stage 11 again.

## 6. What failed or was wrong

- **Bug, found and fixed during the lane (14:0x).** `point_on` drew a new random coefficient for each coordinate, so
  strata given by mixed linear forms (16 hh + g0, 32 hh + g0, 8 hh + g0, l0 = 0, 16 hh + g0 + 8 s0) were sampled off the
  stratum. The old logs are kept in `runs/old_offstratum/` and are not cited. The fix asserts that the point lies on
  every form, and those strata were rerun (part E). Single-coordinate strata (hh = 0, s0 = 0, c0 = 0, p0 = 0, and the
  vacuum's c0 = p0 = 0) were correct throughout.
- Plain count for (ii) with pressure: pessimistic in two records (Sec. 4). It was repaired for (ii-b), not for chart B
  at stage 10.
- The idle count f below stage 11 is inferred (overdetermined stages only give it directly). It affects only the
  excess column at stages 8-10, not any failure dimension.

## 7. What this says about the structure (graded heuristic unless stated)

1. **Pressure is "vacuum plus one unknown per stage plus two parameters".** The profile pair (p_m, l_m) enters every
   second stage and costs one idle direction there. The per-stage increment is 5 - k^2 against 4 - k^2. That is K9's
   "pressure needs one stage more", made exact as a count: margin_p(L) = margin_v(L) + 3 - L for (i). (The counts are
   CLAIM, stages 9-14.)
2. **Each forced lowest deviation delays the tails by one stage**: s0 = 0 delays a_n, p_n, l_n by one stage, and s1 = 0
   delays them again. This is the line-system form of Lemma F_p's indicial staircase. A count for statements of type
   (ii) must be taken after the forced zeros.
3. **hh = 0 is the only rank-dropping stratum found**, by one, in every part. It matches the hh factors of Lemma F_p's
   determinants. It does not lower any stage-11 margin.
4. The vacuum line system and M40's even sector have the same excess at every stage 9-14: the U38 cubic is confirmed
   out of sample by a second engine.

## 8. New ideas and unexplained observations

- **Unexplained:** chart B at stage 10 holds on seven whole (c0, p0)-planes (M47), although at fixed (hh, g0) the
  profile directions alone make the stage-10 map dominant (rank +2 = R). The count predicts finitely many failures per
  plane. There is no forced zero in the low rows: the stage-5 row is s1 = c·ni2. Something like Observation P (pivots
  depend on (hh, g0) only) may make the profile directions inert on the failure set.
- Idea: (ii-a) at stage 11 **without the level-10 rows** is expected empty (margin 1, Sec. 3). This would give a cheaper
  generator (`pcross.crossing(..., nmax=8)`) for the (ii-a) campaign. The analogous statement for (i) needs at least
  2 of the 7 E10 rows.
- Idea: automate the refined count by detecting rows that are monomial in one deviation (c·x), imposing x = 0, and
  recounting. This is a cheap pre-check for any finite statement of type (ii), here and for (AXG_p).
- Tool: `pcounts.py` gives Jacobian-at-a-point counts of any pcross statement at stage 14 in under 2 minutes. M40's
  model needed 110 s at stage 12. The same dual-number patch works for any engine whose base exposes +, *, is_zero.

## 9. Next steps

1. **Referee** (about 1 h). Rerun `swarm/sw run M100 swarm/M100/pcounts.py 65519 12 gen 11 [--s0zero]` and the slice
   check at stage 10 with another seed. Check the closed forms against the logs, and check the vacuum column against
   PRIOR_ART. The prior-art check's referee items (MISSION.md) for U38 stay valid, and this lane adds the second engine
   to them.
2. **A test of the count where it is least certain**: (ii-a) first target at stage 10 on a p0-line (M35's `--pelim`
   formulation). Count: finitely many exceptional p0. If none are found, the count is pessimistic for (ii-a) as for
   chart B, and stage 10 might decide (ii-a). Cluster, a few hours at 16 cores; ask when the user wants (ii-a)
   at stage 10.
3. **Campaign planning**: stage 11 for (i) (five parameters) and (ii-a) (four). Consider (ii-a) without level 10 first
   (item 8). K62's interpolation export would need the degree measured at stage 11.
4. Odd-sector engine (Sec. 5), only if (AXG_p) becomes a goal.

## Files

`pcounts.py` (the tool), `run_counts.sh` (all runs, parts A-E), `summarize.py` (tables), `subsets.py` (row subsets),
`iib9_structure.py` (the (ii-b) mechanism), `runs/*.txt` (logs; `runs/old_offstratum/` superseded), `NOTES.md`,
`prior/` (the prior-art check).
