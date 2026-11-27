Last updated 2026-11-26 21:15 by lane M105 (Claude Opus 5.5)

# M105 result: guard weights by default (Kummer weighting in qslib, the two-weight line check, the rule)

Target lane (library and measurement). Brief: `MISSION.md`; prior art: `PRIOR_ART.md`. All runs on the workstation
(i9-13900H, cores 12-15, msolve master `~/opt/msolve-master-ws`, admitted), 4 threads, single runs, 65521, through
`swarm/sw run M105`. Every `[1]` or basis here is calibration (a CLAIM mod p in another formulation); no fact changes.

## 1. In brief

- **qslib can now weight any input in one command and check the weight on a line in minutes.** New:
  `qslib/weights.py`, `qslib/calibrate.py`, `qslib/tests/test_weights.py`, `qslib/tests/test_calibrate.py`; changed
  (backward compatible): `qslib/msolve.py`, `qslib/__init__.py` (docstring), `qslib/README.md` (section "Weighted
  inputs", module, command-line and test rows). All uncommitted, for the referee and the orchestrator. Full qslib
  suite: 385 passed in 337 s on 4 cores (`runs/qslib_suite_2.txt`); msolve master suite after the `qslib.msolve`
  changes: PASS, 779 checks (`runs/msolve_suite_1.txt`; not recorded).
- **Exact identities with the tools it replaces, on real inputs** (`checks/ident105.py`, `runs/ident105_*.txt`):
  - `reweight(guard_weight=4)` writes X43's own `*_cert_g4.ms` byte for byte on seven units (X43's independent writer);
  - `reweight` equals `prof104.py --rekummer` byte for byte (Bs; a random family in the tests);
  - `reweight(zg=4)` writes the orchestrator's three M93 zg4 twins byte for byte (g0 k 3, s0 k 8, ni3 k 8);
  - `restrict_to_line` on seed 104 equals cal104's line files (Bs, utT, vtT, Z2, a2vwt, M93's g0 edge);
  - `f4_profile` equals `f4prof.py`'s totals on 17 real logs.
- **Line checks of the units not yet checked:**
  - M93 nr2 k 3 (three parameters, now possible): WEIGHTED g = 4, 2.3x less CPU (8.5 / 3.6 s), largest matrix 3.8x
    smaller;
  - M93 ni3 k 8 (three parameters): WEIGHTED g = 4, 2.2x less CPU (1056 / 481 s) and memory (1.50 / 0.68 GB),
    largest matrix 9.2x smaller;
  - M93 s0 k 8: neither weight finishes within 3.5 GB: cluster request CALM93 (30656699);
  - X43's Z2, Z2P, vtP, nr2wt, nr3wt, a2vwt: request CALX43 (30656697; inputs regenerated with X43's code and
    hash-checked in the job; tested end to end here on Bs).
- **The rule draft** (section 6) keeps "g = 4 by default, overruled by a line check" and makes two changes from the
  data: the twin criterion is the line's largest matrix (the tool computes it), and a line that does not fit the
  workstation goes to a cluster check before any twin is sent.
- **No plane A/B pair finished today**, so the line check's reliability on planes rests on M104's three planes
  (sign right three times). The first negative-sign plane (M93's g0 edge, line: plain+twin) has no answer at all: plain
  out of memory at 128G and at 380G (2 h 53, 398 GB), the g = 4 twin out of memory at 128G (52 min).

## 2. What is in qslib (deliverables 1-4)

| piece | where | what | checked against |
|---|---|---|---|
| `read_weights`, `guard_variables`, `unknown_variables`, `median_unknown_weight`, `lambda_star` | `qslib/weights.py` | weights as written (gcd of exponents); guard rows by shape (z in one row, one exponent d, row z^d G - c, c != 0); M104's lambda* | the shapes of M93's, X43's, Z_0's rows and five non-guards; lambda* by brute force; cal104's output on Bs (lambda* 3, same rows) |
| `kummer`, `guard_reweighted`, `reweight` | `qslib/weights.py` | v -> v^k; guards SET to weight g (`--guards g`; for d > 1: z^d -> z, then z -> z^g) | sympy's substitution (char p and 0); X43's g4 files and prof104 byte for byte; a regex reader |
| `restrict_to_line`, `random_lines` | `qslib/weights.py` | (P_i) = (a_i + b_i t) for any number of parameters; refuses a row that becomes constant (non-zero: guard locus) or vanishes; seed 104 = cal104's line | evaluation at 20 points of the line (1-3 parameters), sympy, char 0 with rationals, cal104's line files; fault injection |
| `format_input(..., guard_weight=1, target_weight=1)` | `qslib/msolve.py` | guard rows g*zg^w - 1; default byte-identical | a pinned literal text; = `reweight` of the plain file |
| `Run.cpu_seconds` | `qslib/msolve.py` | user + system CPU of the msolve process from `os.wait4` (also when killed) | stub that burns a set CPU time |
| `f4_profile`, `F4Profile`, `F4Segment` | `qslib/msolve.py` | per-segment totals (a fresh start is not added to the run before it; restores add), markers anywhere in a line (a complete row before a glued marker counts), largest matrix, finished flag, f4prof's text | synthetic logs in both driver forms; f4prof.py on 17 real logs |
| CLI `weights`, `reweight`, `profile` | `python -m qslib.msolve` | prints weights/guards/median/lambda*; both sha256 and lint; the profile | tests |
| the line check | `python -m qslib.calibrate` | g = 1 against g = 4 at the input's weights on one (`--lines 2`: two) generic lines in the run's mode; per run answer, wall, CPU, GB, closing degree, zero reductions, rounds, largest matrix; slack 3; verdict; `--grid` (cal104's grid); `--write`; `--json`; `--print-cluster` | stub msolve (slack, pick, verdicts, warnings, grid doubling, CLI, exit status); live end to end; on utT and Bs against the prior-art numbers (the same F4 counts) |

What a weighted answer means (README table, pinned by live tests): `[1]` (g = 1, 2, 4, 8), membership and contractions
of guard-free polynomials (Singular: plain and zg^4 forms agree on five polynomials, three in the ideal only through
the guard and two not in it) are the input's; vdim is multiplied by exactly prod w (x4 for zg^4, x8 with x -> x^2 as
well, at 65521 and 65519); bases, leading ideals and points are the weighted ideal's; never weight solve mode.

Design decisions (mine, for the referee to weigh):
1. `reweight --w v=k` multiplies exponents (Kummer, = prof104); `--guards g` SETS each detected guard's exponent to
   g, so "guard weight 4" means zg^4 whatever the input had (idempotent; the invariants hold against the input as
   given, since z^d -> z is the inverse of a Kummer substitution on a one-row variable).
2. CPU in the check is the process's (`os.wait4`), not the F4 log's sum in whole seconds (M104 REVIEW verdict 8's
   hazard); the log's F4 CPU is kept as `f4_cpu`.
3. The calibrator measures guard weights at the input's own unknown weights (scale 1) by default; scales only in
   `--grid`. It refuses inputs without a guard row (the question does not arise there).
4. A warning INCONSISTENT when two weights of one line give different exact answers ([1] against a basis): a Kummer
   substitution keeps `[1]`, so one run is wrong. Not seen in any run.
5. New public names only; no existing signature changed (`Run` gained a defaulted last field).

## 3. Identity checks (exact; `checks/ident105.py`)

Every check prints OK or DIFF; all are OK (0 DIFF):
- `runs/ident105_x43.txt`: seven X43 sources = `hashes.txt`; `reweight(guard_weight=4)` = X43's seven `*_cert_g4.ms`;
  five line restrictions = cal104's line files;
- `runs/ident105_m93.txt`: three M93 sources = `cluster_gate_inputs.txt`; `reweight({'zg': 4})` = the orchestrator's
  twins `unitedge_g0_k3_zg4.ms` (d455f3f3), `unitedge_s0_k8_zg4.ms` (29c59d9d), `unit3_w21322_ni3_k8_zg4.ms` (47df6b3c,
  prefix only in JOBS); the g0 edge's line (36.8 MB plane, three parameters' worth of terms) = cal104's (cdc5e749);
- `runs/ident105_prof.txt`: `f4_profile` totals (rounds, pairs, new, zero, closing degree, largest matrix, F4 CPU) =
  `f4prof.py` on the 17 logs of the prior-art check and of the s0 reference run.

## 4. Line checks (deliverable 6; exact `-g 2 -l 2`, no pair cap, the units' mode; seed 104)

CPU s (process, 4 threads) / peak GB; largest matrix rows x cols; verdict by the rule of section 6.

| unit (plane jobs) | g = 1 | g = 4 | rounds | largest matrix g1 / g4 | verdict | file |
|---|---|---|---|---|---|---|
| M93 g0 k 3 (prior-art check) | 408 / 1.06 | 491 / 1.06 | 1613 / 5017 | 386340 x 397098 / 139185 x 145850 (7.6x area) | PLAIN, twin g = 4 | `prior/cal_g0e.txt` |
| M93 nr2 k 3 (3 parameters) | 8.5 / 0.44 | 3.6 / 0.44 | 294 / 782 | 31705 x 32940 / 16047 x 17322 (3.8x) | WEIGHTED (2.33x) | `runs/cal_nr2.txt` |
| M93 s0 k 8 | unfinished (3.5 GB at 695 s, deg 30) | unfinished (3.5 GB at 1059 s, deg 35) | | | BOTH locally: CALM93 | `runs/cal104_s0e.txt` |
| M93 ni3 k 8 (3 parameters) | 1056 / 1.50 | 481 / 0.68 | 1226 / 4636 | 379783 x 407192 / 123723 x 135294 (9.2x) | WEIGHTED (2.20x) | `runs/cal_ni3.txt` |
| X43 Bs (this tool) | 126 / 1.33 | 61 / 0.49 | 129 / 282 | 847554 x 851992 / 78372 x 81156 (114x) | WEIGHTED (2.07x) | `runs/calx43_local.txt` |
| X43 utT (this tool) | 91 / 1.09 | 40 / 0.32 | 245 / 594 | 10.4x | WEIGHTED (2.29x) | `scratch` (smoke test), prior `cal_utT.txt` |
| X43 Z2, Z2P, vtP, nr2wt, nr3wt, a2vwt | | | | | CALX43 | `cluster/README.md` |

The median unknown weight (K70's old rule) against these lines: 3 on all three M93 units (g = 3 was run only on g0,
where it lost 1.59x to g = 1); the lines' best of {1, 4} was 1 on g0 and 4 on nr2 and ni3.

Profiles g = 1 -> g = 4 on the six finished line pairs (`runs/line_profiles.txt`; ni3: 1226 -> 4636 rounds, 9.2x):
the rounds grow 2.2-3.8x and the largest matrix shrinks 3.8-114x in area on every one, but the CPU sign differs (g0:
1.2x worse; the five others 2.1-2.3x better), and the shrink does not order them (g0 and vtT both 7.6x). The guard
weight trades large matrices for more rounds; when that pays is not readable from these totals (R11 U41, out of
scope).

## 5. Plane outcomes against their line's sign (as of 21:15; JOBS.md)

| plane | line verdict | plane runs | outcome |
|---|---|---|---|
| M93 g0 k 3 | PLAIN, twin g = 4 (CPU 1.20x; matrix 7.6x smaller at g4) | plain 128G, 380G; zg4 128G | plain OOM at 128G (41 min) and at 380G (2 h 53, 398 GB); zg4 OOM at 128G (52 min); zg4 never tried above 128G. **Undecided**: no form finished |
| M93 nr2 k 3 | WEIGHTED (2.3x) | plain only | plain finished: 74 s / 536 CPU s / 5.2 GB (16 threads); no twin, so no test |
| M93 s0 k 8 | none yet (CALM93) | plain 380G (30644422), zg4 192G (30644430) | plain OOM at 128G (1 h 50); both running |
| M93 ni3 k 8 | WEIGHTED (2.2x CPU and memory; matrix 9.2x) | plain 380G (30644425), zg4 192G (30644431) | plain OOM at 128G; both running: **the next sign test** (the line says zg4) |
| X43 utT, vtT | WEIGHTED (2.2x, 2.1x) | g4 only | finished in 31 s / 1.1 GB and 27 s / 1.3 GB |
| X43 Bs | WEIGHTED (1.9-2.1x) | g4 (g1 cancelled on the line's evidence) | g4 OOM at 128G (47 min), running at 380G (30646653) |
| X43 Z2 | none (CALX43) | g4 | finished: 451 s, 43.5 GB |
| X43 utP | X43's g0 = 6 line: g4 decisive | g4 | OOM at 128G (61 min); 380G running (30648316) |
| X43 rtP | X43's line: tie | g4 | OOM at 128G; 380G running (30646655) |
| X43 Bn | X43's line: g1 1.5x | g1 only | OOM at 128G (1 h 23); 380G running (30652716) |
| X43 nr2wt, nr3wt, vtP, Z2P | none (CALX43) | g4 at 380G / 192G | running |

Reading: no plane ran both forms to the end today, so none tests a line sign. What the day does show: 8 of the 12 runs
requested at 128G (M93's gate and X43's PLANEBOUND) ran out of memory, at either weight; the g0 edge needs more than
380G plain. For memory-bound planes the line's CPU sign is the wrong number to send by; the largest matrix is the
line's best memory signal (g0: 7.6x smaller at g4), which is why the rule keeps a twin there.

## 6. The rule (deliverable 5; a draft for the orchestrator and the user; `rules/` not edited)

Changed from the check's draft: (a) the twin criterion is the one the tool computes (g = 4's largest matrix on the line
1.5x smaller), not "likely memory-bound"; (b) a line that does not fit the workstation gets a cluster check, with g = 4
sent meanwhile, instead of "both forms" at once (twins cost the per-user memory: X43's request was 8 TB with them);
(c) the tool's command lines are named.

> *rules/CLUSTER.md, Submitting:* **Weights of plane-sized and multi-parameter msolve runs** (K70). A request for an
> msolve run with two or more symbolic parameters, or one expected above 32 GB, names its weights: the unknowns' vector
> and scale, and the guard weight g (each Rabinowitsch variable z -> z^g; `python -m qslib.msolve reweight IN OUT
> --guards g`, in the generator step, printing both sha256). The default is g = 4. Before a run requested at 128G or
> more, the line check decides (`python -m qslib.calibrate IN --par ... ` in the run's own mode: g = 1 against g = 4
> on one generic line; minutes):
> - VERDICT PLAIN (g = 1 takes less CPU by more than 1.2x): send g = 1; "plain+twin" (g = 4's largest matrix at least
>   1.5x smaller on the line): send g = 4 as a twin as well;
> - VERDICT BOTH (the line does not finish on the workstation): send g = 4 and run the same check on the cluster
>   (`--print-cluster`; 16 cores, 64-128G, hours at most); send g = 1 only if that check says PLAIN, or if it does
>   not finish either;
> - VERDICT WEIGHTED: g = 4 alone.
> Keep the previous weighting as a twin only when the run decides a statement and the per-user memory allows. Never
> weight solve mode; read bases, leading ideals and vdim of a weighted run as the weighted ideal's (`qslib/README.md`,
> Weighted inputs).
>
> *rules/LANE.md, Cluster requests, item 1:* for an msolve run with two or more parameters, state the weights and the
> line check's table (`python -m qslib.calibrate ... --json`), or why it was skipped.

Open in the rule: the 1.2x and 1.5x thresholds are set from about ten line pairs and no plane pair with a negative
sign; the next plane A/B pairs (M93's s0 and ni3, running) should set them.

## 7. Price on today's jobs (PRIOR_ART.md Sec. 7, updated)

| jobs | weighting now | line check | saving / cost |
|---|---|---|---|
| X43 PLANEBOUND | g = 4 first wave; Bs's g1 companion cancelled (19:44) on this check | Bs, utT, vtT WEIGHTED; Z2 g4 plane closed (43.5 GB); six more by CALX43 | utT, vtT closed at g4 in under a minute (no companion); Bs's companion (192G, up to 48 h) saved; nr2wt, nr3wt, vtP, Z2P companions (4 x 380G) wait for CALX43 |
| M93 gate g0 k 3 | plain 380G + zg4 128G | PLAIN with twin | both forms OOM; the twin was right to send (the line's matrix signal), but at 128G it could not show anything. A zg4 run at 380G is the untried form (orchestrator's call) |
| M93 gate s0, ni3 k 8 | plain 380G + zg4 192G | ni3 WEIGHTED 2.2x; s0 by CALM93 | twins already sent; for ni3 the zg4 form (192G) is the line's choice, and the plain 380G run would be the one to drop if memory were short |
| M93 gate nr2 k 3 | plain | WEIGHTED 2.3x | none (the plane closed in 74 s); a zg4 plane would be a one-minute test of a positive line sign on M93's family |
| Q2PLANE | DRL | Q2L (30628081, still running; partial output `rounds/R11/cluster_out/M104_Q2L/`, 21:05): at guard weight 1, scales 1, 2, 3 on both lines (h0 = 1 and the seed-104 line) all unfinished at 3000 s / up to 150 GB; the scale cut the memory (generic line: 150 GB at degree 8 for k = 1, 72 GB at degree 11 for k = 2) but closed nothing; the guard-weight stage had not reported | none yet: no weighted variant closed a line, so no weighted Q2PLANE input is written (brief item 6's condition not met) |
| M88 ET0 | WP, g = 1 | both lines g = 1 | none |

## 8. Unfinished runs and pending requests

- CALX43 (submitted 21:05, 30656697): X43's six units, 16c/64G/6h. Each unit's VERDICT decides its held g = 1
  companion (WEIGHTED: never worth sending; PLAIN: send it if the g = 4 plane fails; BOTH: no change). Runs
  `cal104.py` (same check) while the qslib diff is not in the checkout.
- CALM93 (submitted 21:05, 30656699): M93's s0 k 8, 16c/128G/8h; its sign against 30644422 / 30644430.
- Q2L (30628081, running): its guard-weight stage. Only if a weighted variant closes Q2's generic line: the weighted
  Q2PLANE input with `python -m qslib.msolve reweight` (the request then follows M104's Q2L plan).
- Plane runs to set against their line (section 5): M93 ni3 (line WEIGHTED) and s0; X43's g4 units at 380G.
- Workstation use: about an hour of runs on cores 12-15 (s0's reference line 30 min, ni3 8 min, three suite runs,
  identity checks), at most two heavy processes at a time. No local run is left going.

## 9. What this says about the structure (heuristic)

- The guard weight works by trading a few huge F4 matrices for 2-4x more, much smaller ones: on all six finished
  line pairs the largest matrix shrank 3.8-114x in area at g = 4 while the rounds grew 2.2-3.8x. Whether that pays in
  CPU depends on the family (M93's g0 edge: no), and the line's totals do not say which.
- Guard-weighted planes and lines agree in sign where both were run (M104: three of three); today added no pair.
- On M93's family the line sign is not uniform: the g0 edge (k 3) prefers g = 1, the nr2 and ni3 charts g = 4 by
  2.2-2.3x. The guard row is a parameter monomial in all three (zg t v, zg t u v), so the guard's shape alone does not
  decide.
- The day's 128G failures (8 of 12 runs, at either weight) say the memory of these planes is not predicted by their
  lines' peaks at all (0.3-1.5 GB): the largest matrix is the only line number that relates to it.

## 10. New ideas and unexplained observations

- **I-M105a (cheap test).** M93 nr2 k 3 at zg^4 on the plane: about a minute on 16 cores; the plain plane took 74 s /
  536 CPU s. It would test the line's positive sign (2.3x) on M93's family, the family where the g0 edge's line was
  negative. For the orchestrator (the brief excludes plane A/B runs here).
- **I-M105b.** The g0 edge's zg4 form has never run above 128G; its line matrix is 7.6x smaller in area than the plain
  form's, which ran out of memory at 380G.
- **U-M105.** Why the g0 edge's line loses CPU at g = 4 although its largest matrix shrinks as much as vtT's (which
  gains 2.1x): unexplained (54 rows against 26; 1613 rounds at g = 1 already). Belongs to R11 U41.
- **Tool uses beyond guards.** `restrict_to_line` works for any number of parameters, so three-parameter runs (M93's
  charts, W11ALL-type volumes) can now be calibrated on lines; `qslib.calibrate --grid` also covers scales.

## 11. Next steps

1. When CALX43 and CALM93 answer: their verdicts into the tables of sections 4, 5 and 7 (10 min); set them against the
   plane runs as they end (M93's s0 and ni3 pairs are the next sign tests).
2. The referee's review of the qslib diff; then the orchestrator commits it (cluster line checks of three-parameter
   families need `qslib.calibrate` in the checkout; CALX43 and CALM93 do not, they fall back to cal104.py).
3. If the rule is adopted: `knowledge/methods.md` K70's calibration paragraph points to `qslib.calibrate` instead of
   `cal104.py`, and its "median" sentence goes (the referee's or the orchestrator's edit).
4. Q2PLANE: when Q2L ends, a weighted Q2PLANE input with `python -m qslib.msolve reweight` (its sha256 equal to
   `cal104.py --write`'s) if a weighted variant closed the generic line; by the partial output (scales 1-3 at g = 1
   unfinished at 3000 s / 150 GB) that is unlikely (10 min of work if it happens).
