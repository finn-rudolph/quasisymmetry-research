Last updated 2026-11-26 21:21 by the prior-art check of M106 (Claude Opus 5.5)

# M106 prior-art check: Route D for (AX0)(i) (R11 I96)

Question (orchestrator, 26 Nov): is I96 feasible, what would it decide (strata, guards; relation to Z_0 and to
319e2825's open strata), what does it give Theorem A0, and what would it cost? Check run 26 Nov 20:45-21:21 on cores 0-3.

## 0. The answer: the first test decided it

**The first test answered the question.** Route D is not a pipeline that needs a lane, and it needs no cluster job.

M48's own model-J input for chart AN, with (h, s, g_1) all symbolic, is the input that C10SYM ran. C10SYM gave no
answer at 84000 s on 32 cores (46 GB). Weighted by Kummer substitution it gave `[1]` on the workstation:
- the unknowns (k3v1, k3v3, k4v4) -> (3, 2, 4), the covering vector of `swarm/M104/wsearch104.py`;
- the guard zg0 -> zg0^16;
- msolve master (qslib's admitted `msolve-master-ws`), `-g 2 -l 44 -m 300`, 4 threads.

| p | input (plain = C10SYM's) | weighted input | wall | CPU | peak | F4 |
|---|---|---|---|---|---|---|
| 65521 | 14e4d06d... | 937967b9... | 206 s | 624 s | 4.07 GB | 1700 rounds, degree 34 |
| 65519 | 00e04aa1... | 74aa4a84... | 213 s | 623 s | 4.08 GB | 1700 rounds, degree 34 |

Chart B (Q = 0) is already `[1]` at both primes (M48, 46 min / 15 GB on the cluster). In the same weighting it gives
`[1]` in 13 s at 0.49 GB at both primes (6b25c452..., 5250f2ec...).

**The consequence (CLAIM, not yet refereed).** (AX0)(i) holds at stage 10 mod 65521 and 65519 in model J, for all
(h, s, g_1) with s g_1 != 0. The pieces:
- chart AN (this check);
- chart B (M48; reproduced here);
- the guard plane h = 0 (M48 result #6, both primes);
- g_1 = 0 is outside (AX0) (a double zero of W, (AX0_2), 946b76e8);
- s = 0 is the conclusion.

This is the outcome that `swarm/M48/REVIEW.md` ("Meaning once both charts are `[1]`") laid out in advance.

Evidence:
- every run's output: `runs/first_test106.txt`, `runs/results106.jsonl`;
- the volume and chart-B logs, answers and F4 profiles: `runs/vol5_w324_k1_g16.txt`, `runs/vol5p19_w324_k1_g16.txt`,
  `runs/B3_w324_k1_g16.txt`, `runs/B3p19_w324_k1_g16.txt`;
- the hashes: `runs/inputs106.txt`.

## 1. Closest earlier attempts

- **M34** (round 7). The (AX0) normal form and Theorem A0's reduction, on X29's exporter (model J). AX0P1 (stage 9,
  (h, s)) gave no answer at 20000 s, 26-28 GB. AX0P1s10 (stage 10, g_1 free under a Rabinowitsch guard) gave no answer
  at 11 h, 38 GB (`knowledge/attempts.md`, (AX0)(i)).
- **M48** (round 8). g_1 was promoted to a parameter (K59). The top-down elimination has monomial pivots only (all 18
  pivots are constants times s, h, s g_1 or h s g_1). That leaves a 17-equation core in 3 unknowns, which
  `swarm/M48/REVIEW.md` verdicts 1-2 ACCEPTED as a construction. Two charts on its smallest equation E0 = c h^3 g_1 Q
  k3v1 + r0 cover h s g_1 != 0:
  - chart B (Q = 0) for all (h, s, g_1): `[1]` at both primes (43c16443);
  - chart AN (Q != 0), C10SYM: no answer at 84000 s, 32 threads, F4 degree 21, 46 GB (0.11.0, DRL; Addendum
    2026-11-20). It was not resubmitted.
  The other results: the planes s = 1, s = 2, h = 1 and the guard plane h = 0 at both primes (d5c9a75c), and a census
  at p = 101-113. The first test of I96 ("are the pivots monomials?") was already answered there, and it is confirmed
  here (Sec. 4).
- **M61** (round 9) found the weighted order to be the lever on (ii-a)'s split chart AN. It named "M48's C10SYM chart
  AN" as the obvious next use (`swarm/M61/MISSION.md` l. 85, `result.md` Sec. 5 N1). The run was never made.
- **M97** (round 11, Z_0, 98b7cf3a). F1..F4 have no common zero on (AX0)'s stage-9 jets in M40's model, mod 65521 and
  65519: a weighted x2 plane at about 2 h and 125 GiB on 32 cores. With M97's argument this gives (AX0)(i) at stage 10
  in M40's model (ea4faafd, the CLAIM entry of M97's REVIEW verdict 2), with two provisos:
  - g_1 != 0 is read as kappa_6 != 0, and kappa_6 = 30 g'(x0) is a numerical identity (68342c39);
  - the two models agree only on slices (the stage-9 curve on two h-lines mod 65521 and at 14 points mod 101).
  "Model J's chart AN itself not rerun (weighted is the next try, K70)" (`knowledge/attempts.md`).
- **M60 / M88** (Route D for (AX)(i), 0ff527cf). A monomial-pivot core, a covering weighted order, master, PASSIVE
  and DMTCP: 14-28 h and 161 GiB per prime for three parameters. M88 measured line -> plane 60-90x and plane ->
  volume about 410x in time (K63).
- **M104 / M105** (K70, f254848b). Kummer weighting of the guard variables, calibration on lines. M105 is running: a
  default of g = 4 with a g = 1 / g = 4 line check.

## 2. What is new

- **The weighted volume for (AX0)(i).** No one had weighted M48's model-J chart AN. Its three-parameter volume closes
  on the workstation in 3.5 min per prime. DRL on the cluster took more than 23 h and 46 GB without an answer.
- **Model J decided directly**, with g_1 a genuine parameter. This removes both provisos of the M40-model route
  (Sec. 5).
- Chart B reproduced in 13 s. With M48's h = 0 run (2-3 min), the whole of (AX0)(i) mod p in model J is now a
  10-minute local computation per prime. A referee can rerun all of it.
- Nothing new about Z_0, about 319e2825, or over Q (Sec. 5).

## 3. Expected failure mode (before the test), and what happened

Expected:
- The model-J core is dense: degrees 13-37, up to 13587 terms, h-degree up to 32, and "the cost sits in h" (K59).
- M88's factors (60-90x line -> plane, 400-1000x plane -> volume) could put the volume at cluster scale, and the
  guard factor Q contains an unknown (k3v3^2).
- A covering vector might not exist (none exists for E_T, K63).

What happened:
- A covering vector exists: (3, 2, 4), found in seconds.
- The guard weight carried from planes to the volume.
- The factors were 20-50x smaller than M88's (Sec. 6).
- The only wall met is the workstation's memory for heavier or lighter guard weights at the volume (Sec. 4).

## 4. The first test (measured)

Inputs (`gen106.py`). It builds M48's core with `j48.build_raw` and `j48.eliminate` (read-only import), forms chart AN
or B exactly as `swarm/M48/chart.py`, and specialises the finished symbolic chart, guard row included (K59: never
rebuild at a point).
- **Byte-identical to C10SYM.** All four three-parameter inputs equal C10SYM's: AN 14e4d06d / 00e04aa1, B 6b25c452 /
  5250f2ec (M48 REVIEW Addendum).
  - 65519 and 65521 were rebuilt from git, without M48's cache (25-33 s, 0 non-monomial pivots, guards g1 h s).
  - E0 is the equation with 170 terms; its pivot is k3v1, with monomial part h^3 g_1. Q has degrees (k3v3 2, h 2,
    s 3, g1 1).
- **Kummer files.**
  - `kumcheck106.py` (its own parser, standard library, no qslib) checks that each weighted file is the plain file
    with the exponents multiplied: 66094 / 66092 terms at the two primes, OK for the AN volumes and the B volumes. A
    wrong guard weight is detected (fault injection).
  - `swarm/M104/prof104.py --rekummer` (M104's reviewed tool) writes the same files byte for byte (g16 at both
    primes, g8 at 65521; `scratch/twin/`).
- **Soundness.** A Kummer substitution keeps `[1]` (7ec0b7a5). `-l 44` at a prime in (2^15, 2^16) is sound for `[1]`.
  The answer files read `[1]:` with "length of basis: 1 element", and `python -m qslib.msolve answer` gives UNIT.

Lines (two random generic lines in (h, s, g_1); about 1 s each; `runs/first_test106.txt`):

| form | g = 1 | g = 4 | g = 8 | g = 16 |
|---|---|---|---|---|
| plain (DRL unknowns) | 4 CPU s, 0.19 GB, matrix 37529 x 37996 | 2 s, 0.09 GB, 10215 x 10682 | | |
| covering vector (3, 2, 4) | 1 s, 0.05 GB | 0 s, 0.04 GB | 0 s, 0.04 GB | 0 s, 0.04 GB |

The two-weight line check (g = 1 against g = 4, as M105's) says "weighted": 2x in CPU, 2x in memory, a 3.7x smaller
matrix. The lines are too small to rank g = 4, 8 and 16 (CPU in whole seconds). cal104's scale statistic gives
lambda* = 2; uniform x2 beats x1 on the line (4x).

Planes (CPU s / peak GB):

| form | plane s = 1, (h, g_1) symbolic | generic plane |
|---|---|---|
| plain x1 g1 (C10SYM's DRL form) | unfinished: 2.6 GB cap at 34 s, F4 degree 18 | |
| x2 g1 / x2 g2 / x2 g4 / x3 g4 / x1 g4 | 73 / 1.53; 56 / 0.95; 88 / 0.72; 89 / 1.20; 200 / 1.65 | |
| (3,2,4) g1 / g2 / g3 / g4 | 53 / 0.81; 22 / 0.42; 29 / 0.37; 8 / 0.15 | g4: 113 / 0.51 |
| (3,2,4) g8 / g16 | 3 / 0.09; 3 / 0.10 | 79 / 0.44; **30 / 0.39** |
| (3,2,4) x2 g8 | 118 / 0.76 | |

The volume, chart AN, (3, 2, 4) (4 threads):
- g16: `[1]` at both primes (Sec. 0). Under the 2.6 GB cap it is unfinished at 93 s.
- g8: unfinished at the 4.8 GB cap after 305 s (degree 31, largest matrix 58855 x 158954).
- g32: unfinished at the 4.8 GB cap after 206 s (degree 39).

So no second weighting of the volume fits the workstation. That second formulation (a twin) would be a cluster job
of minutes, at about 8-16 GB (heuristic). It is not needed for the reasons in Sec. 7.

Positive controls (`ctl106.py`, mod 101, `-l 2`). They are at M48's census hits (91, 1), (68, 8), (23, 5), with g_1
an unknown:
- **Stage 9:** plain vdim 1 and weighted vdim 384 = 1 x 3 x 2 x 4 x 16 at all three points. The weighted path detects
  a zero, and the vdim identity (K70, Controls) holds.
- **Stage 10:** `[1]` in both forms.

## 5. What it decides, and what it does not

**Decided (CLAIM mod 65521 and 65519, pending the short referee).** Take model J (X29's exporter driven as in M34,
the model in which Theorem A0's reduction was proved). For every (h, s, g_1) over the closure of F_p with s g_1 != 0,
there is no stage-10 (AX0) jet. Strata and guards:

| stratum | how | state |
|---|---|---|
| h s g_1 != 0, Q != 0 | chart AN, guard zg0 h s g_1 Q - 1 | `[1]` both primes (M106) |
| h s g_1 != 0, Q = 0 | chart B, Q appended, guard h s g_1 | `[1]` both primes (M48/C10SYM; here again in 13 s) |
| h = 0, s g_1 != 0 | M48's native h = 0 core | `[1]` both primes (M48 #6; also no stage-9 jet in M40's model, c4630cbc) |
| g_1 = 0 | outside (AX0): W has a double zero | (AX0_2) proved at stage 10 (946b76e8) |
| s = 0 | the conclusion of (i) | |

Charts AN and B use the same E0 and the same single Q; Q is irreducible mod 65521 (M48 REVIEW verdict 2). So they cover
h s g_1 != 0.

**Against Z_0 and M97's route.** Z_0 (98b7cf3a) is strictly stronger: it is a statement on stage-9 jets in M40's
model, and stage 10 adds F5. Through M97's argument it gives (AX0)(i) in M40's model, with g_1 read as kappa_6 (a
numerical identity) and the models matched only on slices. Route D gives (AX0)(i) directly in model J, with g_1 a
parameter. With it:
- the kappa_6 proviso and the model-matching proviso leave the (AX0)(i) entry;
- the decisive statement has two independent engines on its whole domain at both primes: M40's model through Z_0, and
  model J here. That meets the cross-check rule of `rules/COMMON.md` (Standards) better than the slice legs did.
Route D does not give Z_0.

**Against 319e2825 and I82.** None of 319e2825's open strata is touched. Those are kappa_6* = 0, P5* = 0 with t g
unbounded, unbounded levels 3-5, h* s* = 0, and (N). 319e2825 assumes Z_0, not (AX0)(i). Its strata are about (AX)(i)
jets escaping at g0 -> 0, which is another question. The I82 remainder and I92 (Z_0 over Q) are unchanged.

**What it gives Theorem A0 (881d8f5d).** A0 is proved as an implication from (AX0), and (AX0)(ii) is proved exactly.
With Route D, (AX0)(i) is a CLAIM mod two primes on its whole parameter space, in A0's own model, with a second model
agreeing. ea4faafd stays open: two primes are a CLAIM (`rules/COMMON.md`). What is missing is only characteristic 0, as
for (AX)(i) and Theorem 1. So Theorem A0 now waits only on lifting one three-parameter mod-p unit to Q.

## 6. The price

- **Route D itself: about 4 minutes and 4.1 GB per prime on 4 workstation cores**, done. The DRL form (0.11.0, the
  C10SYM job log) ran 84000 s on 32 threads, up to 2.7M core-s, and reached 46 GB with no answer. The weighted form
  took 624 CPU s: more than 4000x in core time, of which master accounts for 4-6x (K81).
- **The factors on this system** (CPU, (3,2,4) g16):
  - line (0.3 s, 0.04 GB) -> generic plane (30 s, 0.39 GB): about 35x in time and 10x in memory;
  - generic plane -> volume (624 s, 4.07 GB): 21x and 10x;
  - from the coordinate plane s = 1 (3 s, 0.10 GB): 200x and 40x.
  M88's factors (60-90x, 400-1000x) overestimated this volume by 20-50x. The factors depend on the system (U42).
- **No cluster job is needed.** The optional twin (Sec. 7) is minutes.

## 7. Caveats for the short referee

1. **Provenance of qslib.** The runs used the shared working tree, in which `qslib/msolve.py` carries M105's
   uncommitted changes (+398 lines; K87). This cannot have changed the result:
   - the plain inputs are byte-identical to C10SYM's (written by the older qslib);
   - the Kummer files pass an independent parser, and prof104 writes them byte for byte;
   - the answers are read raw (`[1]:`).
   Rerun on the committed qslib all the same.
2. **One weighting, one engine at both primes.** Both primes ran the same Kummer form, and other weightings of the
   volume did not fit in 4.8 GB. The second engine for the whole statement is M97's (M40's model, with the kappa_6
   proviso), plus M48's slice legs: model A at stage 10 on slices with msolve and Singular, and Singular on chart B of
   h = 1.
   - If the referee wants a second formulation in the same model: on the cluster, `gen106.py --full 1` plus
     `prof104.py --rekummer ... --w k3v1=3,k3v3=2,k4v4=4,zg0=8`. Hashes: 267bceea... at 65521, 456d143f... at 65519.
     Run with `gen_solve.sh -G g2 -l 44 -m 300`, 16 cores, 32-64 GB, 2 h, at both primes.
   - Expected: `[1]` in minutes (heuristic).
   - Not required: the substitution is proved sound and the inputs are checked.
3. **To rerun** (about 4 min and 4.1 GB per prime, 4 cores):
   - `swarm/sw run <ID> swarm/M106/gen106.py --prime P --out DIR --full 1` (add `--chart B` for chart B);
   - then `SW_MEM_GB=5 swarm/sw run <ID> swarm/M106/run106.py DIR/AN3_P.ms --par h,s,g1 --guard zg0 --w
     k3v1=3,k3v3=2,k4v4=4 --variant k=1,g=16 --cap 4.8 --timeout 1200`.
   - `run106.py` writes into `swarm/M106/scratch/runs/` and appends to `swarm/M106/runs/results106.jsonl`. Copy it for
     a scratch run.
4. **The chart cover and h = 0 are M48's, already ACCEPTED or CLAIM there.** Check that the h = 0 run (M48 #6) and the
   charts' E0 and Q are the ones this check used: they are, by the hashes above.

## 8. Observations for other work (for the referee to carry into K70, K63, K18 and U41-U42)

- **The guard weight** (K70, M105's rule, U41).
  - Here the best guard weight was 16 at the volume. g8 and g32 both exceeded 4.8 GB.
  - On planes, g8-16 beat g4 by 3-4x and g1 by 10-18x.
  - Under (3,2,4) the median unknown weight is 3, and K70's median rule would pick g = 3. On the plane s = 1 that is
    10x slower than g8.
  - M105's draft default (g = 4; a line check of g = 1 against g = 4) would pick g = 4. That is 3.8x slower than g16 on
    the generic plane; at the volume g4 is untested, and g8 already failed at 4.8 GB.
  - The lines (1 s) cannot see the difference. cal104's "double while the heaviest wins", on a plane, found the weight.
- **The covering vector against a uniform scale.** (3,2,4) at g4 took 8 CPU s against 88 for x2 at g4 on the plane
  s = 1, 11x. Uniform x2 is what lambda* = 2 suggests.
- **K18 and K63 list C10SYM chart AN as undecided.** It is now decided weighted, so the entries need rewriting. K59's
  "the full chart Q = 0 took 46 min and 15 GB" is now 13 s weighted.

## 9. Ideas (not briefed here)

- **(AX0)(i) over Q.** This is the only gap of Theorem A0. The three-parameter unit is the smallest in the project:
  3 unknowns, 3 parameters, 4 min per prime. So it is the natural first test-bed for I67's lift (K84's thick-boundary
  Nakayama step, 2e47fe33, 0ccb5a02).
  - First test: a census of the volume at about 20 primes in (2^15, 2^16) (about 1.5 h locally, evidence of no
    p-torsion only).
  - Then the boundary at infinity of the weighted chart mod p.
  - Over Q, K67 has no three-parameter method, and K23 warns against whole-system lifts.
  Heuristic; a candidate exploration or target lane for the user.
- **Route D's other uses.** M88 Sec. 8 names one more three-parameter candidate, (AX_p). For any three-parameter run,
  plane -> volume should be measured per system, not taken from M88.

## 10. Required reading (for the referee or any follow-up)

- `knowledge/attempts.md`, section (AX0)(i).
- K59, K63, K70, K18, K81.
- Facts ea4faafd, 43c16443, d5c9a75c, 98b7cf3a, 68342c39, 7ec0b7a5, 881d8f5d, 946b76e8.
- `swarm/M48/REVIEW.md` (verdicts 1-2, 6, 9-10, Addendum 2026-11-20), `swarm/M48/cluster/README.md`.
- `swarm/M97/REVIEW.md` verdicts 1-2.
- This directory: `gen106.py`, `run106.py`, `kumcheck106.py`, `ctl106.py`, `runs/`.

## 11. Recommendation

**Do not launch a lane.** The check answered the question: chart AN, the only open piece of (AX0)(i) mod p, is `[1]`
at both primes in 3.5 min each. What remains is the short referee of this check (Sec. 7; about an hour, with a local
rerun). After it come the graph and knowledge changes:
- a new evidence entry on ea4faafd, "Missing" reduced to "over Q";
- possibly a part fact "(AX0)(i), chart Q != 0, all (h, s, g_1)" beside 43c16443;
- K18, K59, K63 and K70 rewritten.

What the brief gave up or changed against the question:
- I96's plan was "price the volume from a line and a plane by M88's factors, then a pipeline lane".
- The first test ran the volume itself, because the plane came out at seconds. That made both the pricing and the
  lane moot.
- No cluster job is specified as needed. One optional twin is in Sec. 7 item 2.
- The open question that is left is (AX0)(i) over Q (Sec. 9). It is a different question; the user may brief it.
