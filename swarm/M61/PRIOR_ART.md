Last updated 2026-11-21 09:21 by the brief writer of M61 (Claude Opus 5.5)

# M61 prior-art check: chart AN of the (ii-a) first target on the whole (h0, g0)-plane, mod p

Measured on cores 0-3 under `swarm/sw run` (3 GB address-space cap), msolve 0.11 through `qslib.msolve`, mod 65521
(65519 where said). Inputs from `prior/chart61.py`, a copy of `swarm/M52/chart.py` (sha256 49d674a7...) with four
additions (a line (a + bt, c + dt), an appended linear form, a Kummer substitution, an output directory); without
them it writes byte-identical inputs to M52's cluster job IIA10 (plane chart AN: sha256 fbc9658e...; line h0 = 1:
4bf14a95...). The core is M52's `work/core_iia_L10_nr2_top_allow.json` (sha256 f45b0a4a..., not in git; `core.py`
rebuilds it in 45 s). Scripts and logs: `prior/` (`chart61.py`, `run61.py`, `eval61.py`, `w61.py`, `log_*.txt`,
`eval61_*.txt`). The 1393 point evaluations and the `.ms` inputs (up to 2.3 MB) stayed in the scratchpad;
`eval61.py` regenerates the evaluations in about 20 min on two cores, `chart61.py` the inputs in seconds.
Everything below is mod p, one engine (qexp + M52's split core), a probe, not evidence for the graph.

## Closest earlier attempts

- **M52 (round 8), the same chart in DRL.** Split core, charts B (L' = 0) and AN (L' != 0), full 23-row charts in the
  ratio form. Cluster IIA10: chart AN on h0 = 1 `[1]` at 65521 and 65519 (629-796 s, 8.6 GB, 32 cores); plane chart
  AN no answer at 65521 (84000 s cap, 75 GB, F4 degree 17, 63k pairs pending, 92 % zero reductions, about 1.3 busy
  cores), cancelled at 65519. Locally (3 GB) no chart AN line closed in any form (subsets, ratio, threads, `-m`);
  chart AN on g0 = 6 was never decided (M52 REVIEW, Open ends 4). Structure: V9 has 338 points over each point and is
  likely irreducible; 6 of 13 stage-10 rows vanish on V9; three informative rows suffice at points (U1).
  `swarm/M52/result.md` Sec. 3, 6-8; `REVIEW.md` verdicts 7-9, 14.
- **Unsplit and other charts on the plane.** M27 AXP2 (unsplit): OOM at 96 GB, then no answer in 24 h at 380 GB.
  X37's first chart at stage 11 (AX11R): no answer in 23 h at 130 GB. M48's C10SYM chart AN ((AX0)(i), three
  parameters): no answer at 84000 s. K18: the generic chart of a split core does not close; reformulate, do not
  resubmit.
- **Weighted F4 (K70; M60, round 8)** on (AX)(i): lines in 5-71 s where DRL died, no plane in 3 GB (weighted degree
  17-19, about 30k pairs); never on the cluster, never on (ii-a). `swarm/M60/result.md`, `REVIEW.md`.
- **Generic fibre plus special locus (I11, I4).** The one-parameter version worked: M41's CEN3 on h0 = 0 (stage-9
  eliminant of degree 1316 in u = g0^2, then stage 10 with it appended: `[1]`). For two parameters nothing was run.
  M60's prior-art check dropped norms over (i)'s 536-point cover: the norm of one stage-10 polynomial has t-degree
  about 6000 on the cheapest line (M51 REVIEW item 1). In (ii-a) the closest measured object is M52's curve C_B
  (V9 meets L' = 0, L' of degree 3): degree >= 1124 (1124 points on g0 = 5 and on g0 = 6, 837 on h0 = 2). Over Q,
  K67 closed two-parameter statements with bivariate certificates of moderate degree (M57, M59); the brief writer of
  X38 (B1, (AX)(i) at all parameters) measured the analogous certificate degree for (i) on a generic line (`swarm/X38/prior/`).
- **I13.** X37's first chart (M31's exporter, r2 != 0) decides 8h0 + g0 = 0 at stage 10 in 662-771 s / 3.15 GB (M52's
  referee); its stage-10 "no answers" on g0 = 6 were 180 s caps. Never rerun with time. The question calls it a
  second-exporter leg; it is one against M27's engine (where M52's referee used it), but against M52's core it shares
  the exporter (both start from M31's `qexp`): a second elimination and chart, not a second engine (K57). The
  independent exporter at hand is pcross (`qslib.engines.axis`), whose line system died at 3 GB in DRL (M52 Sec. 5).

## What is new

The weighted order on (ii-a)'s split chart AN (never tried), and the measured size of I11's interpolation (never
measured). Nothing else in the question is new; I13 is a rerun with time.

## Cheapest decisive first tests (run; about 55 min of compute on cores 0-3)

| Test | Result |
|---|---|
| Control: V9 (chart AN, stage-9 rows) at (3, 5), `--at` | vdim 338 in 0.3 s; with Kummer weights (2,4,1,1,2) vdim 5408 = 16 x 338 (the Kummer degree): the weighted writer path is right (`log_ctrl35_*.txt`) |
| **I12: chart AN on h0 = 1, weighted** (a2v, a3v, s1v, nr2, nr3) = (2, 4, 1, 1, 2), `-t 2 -l 44 -m 300`; the IIA10 input (4bf14a95...) Kummer-substituted | **`[1]` at 65521 in 139 s, 0.92 GB, and at 65519 in 137 s, 0.92 GB**, weighted F4 degree 17. DRL needed 629-796 s on 32 cores and 8.6 GB on the cluster, and did not fit 3 GB locally (`log_lANr_h1_k24112*.txt`) |
| **I12: chart AN on g0 = 6, weighted** (2, 5, 1, 1, 2) (the covering vector there; same E0 = c4 and the same L' as chart B on g0 = 6, so the two charts cover the line) | **`[1]` at 65521 in 322 s, 2.49 GB**, weighted F4 degree 21 (`log_lANr_g6_k25112.txt`). New: chart AN on g0 = 6 was open (M52 Open ends 4); with M52's chart B on g0 = 6 at both primes, the first target on g0 = 6 is decided at 65521 (one prime, one engine, a probe) |
| I12: chart AN on the generic line (h0, g0) = (1234 + 567t, 891 + 2345t), weighted (2, 4, 1, 1, 2), 2 threads | no answer: timeout at 720 s (2.3 GB, weighted degree 19, 65 pairs left; `log_lANr_l1_k24112_720s.txt`); rerun alone on the cores: SIGSEGV at the 3 GB cap after 592 s (RSS 2.66 GB), and with one thread after 675 s (RSS 2.86 GB), both with the identical trace, after a weighted-degree-20 round (matrix 84k x 88k) while starting a degree-21 round with 8 pairs left (`log_lANr_l1_k24112_t{2,1}_segv.txt`). After a growth phase at weighted degree 13-14 (all pairs new, list up to 17769) every pair reduced to zero (17769 -> 9): the end-game shape M52 saw on h0 = 1 before the cluster's `[1]` (but traces do not predict answers, M52 Sec. 7.5) |
| Weights for the plane (`w61.py`, unknowns 1..5, parameters weight 1) | the same vector (2, 4, 1, 1, 2) is best (max weighted degree 25, as in DRL: DRL's top forms contain only s1v, nr2, the parameters) |
| **I11: minimal polynomial of w = 3a2v + 5a3v + 7nr2 + 11nr3 on V9 along the generic line**, msolve `-P 1` at 1393 points (two seeds of 700), rational reconstruction checked on the unused points (`eval61.py`) | 1.7 s per evaluation (one core). Coefficient of w^337: deg num 299 / deg den 294, stable from 600 points at both seeds; of w^336: 339 / 329 (700 points); of w^300, w^169, w^1, w^0: **not reconstructed from 1393 points, so t-degree >= ~675** (`eval61_*.txt`) |
| I11 directly: V9 on the line plus w = c, count the points | no answer: SIGSEGV at 475 s at the 3 GB cap (F4 degree 20, matrix 137k x 159k; `log_l1_s9N_w.txt`) |

Reading of the I11 numbers (heuristic where stated):
- The RUR of V9 over F_p(h0, g0) has coefficients of total degree D >= 675 in (h0, g0) (a generic line sees the total
  degree). Interpolating it needs at least (D + 1)(D + 2)/2 >= 2.3 x 10^5 point RURs (twice that with unknown
  denominators), i.e. >= 110-220 core-hours, and stores >= 10^8 residues per coordinate polynomial. By I11's own
  criterion ("hundreds: worth a lane") this is borderline; the evaluation itself is cheaper than I11 assumed
  (1.7 s, not tens of seconds).
- The decisive weakness is the step after it, not the RUR. Over the generic point chart AN is empty: that is what the
  point tests already say (M52's six points, M31's slices, M41's census), so the generic-fibre computation adds no
  new information; the whole content of "all parameters" is the special locus. That locus contains the curves where
  the RUR does not specialise (its denominators: degree >= 294-329 on this line, larger for higher coefficients; the
  discriminant of m) and the resultant curves Res_w(m, r_j) of the informative rows, whose degree is the number of
  points of V9 meeting one stage-10 row over a line; for L' (degree 3) that number is >= 1124 (C_B), for rows of
  degree 16-25 it is larger (thousands, as M60 found for (i)). These are not lines: "each a one-parameter problem"
  is true only in dimension. The calibration for "stage 10 over one implicit curve of degree about 1124" is M52's
  plane chart B: 5-8 h at 84 GB on the cluster. Explicit curves of degree D need resultants of degree about D^2
  (10^6-10^7) to intersect. Moreover two informative rows meet on V9 over finitely many points of the plane (the
  dimension count of K19 (5)), so any certificate must use three rows jointly.
- So M60's reason for dropping norms transfers in kind: on (ii-a)'s 338-sheeted V9 the explicit eliminant objects on
  a generic line already have t-degree in the high hundreds (RUR) and the special curves are of degree >= 300 to
  thousands. I11 as a route to deciding the plane is dead at this scale (measured lower bound plus a heuristic count),
  unless someone finds a special locus that is a union of a few low-degree curves.

## Expected failure mode

The weighted order turns chart AN lines from cluster jobs (8.6 GB) into local runs of 2-5 min (coordinate lines),
but the generic line is harder (it dies at the 3 GB cap in its last rounds, 8 pairs from the end, after about 10 min)
and K70's measurement for (i) is that the plane's cost is the second parameter, not the order. Most likely stop:
the weighted plane does not finish locally (certain at 3-6 GB) and either finishes on the cluster in hours (the
hoped-for outcome: the DRL plane ran 23 h at 75 GB with about 1.3 busy cores; on h0 = 1 the weighted run took 4.5x
less elapsed time on 2 threads than DRL on 32 cores, at most 280 s of CPU against 3625 s, and 9x less memory, on
different hardware) or again stalls in a large pair list at weighted degree about 17-21. A second failure mode: the
3 GB cap on lines that are not coordinate lines (the generic line), which `SW_MEM_GB` up to 6 (`rules/LANE.md`, one
run at a time) may resolve.

## Required reading

- `knowledge/INDEX.md` "Tool pitfalls"; entries K70 (weighted F4: soundness, controls, vdim x prod w), K18, K19
  (item 5: send the full chart), K59 (specialise split charts with `--at`, never rebuild them at a point; charts
  cover only if they split on the same factor), K60 (`-l 44`: a `[1]` is sound, a non-unit is not; judge by CPU time),
  K63, K7, K64 (positive control on a line), K62 and K67 (what interpolation and two-parameter certificates cost),
  K20.
- `knowledge/attempts.md`, section "(AX)(ii-a) first target"; facts `swarm/sw facts show b9112a7a`, `f55883cb`,
  `621bd608`, `ae723db4`, `80e146af` (M52's split core).
- `swarm/M52/result.md` (Secs. 1-3, 6-8), `swarm/M52/REVIEW.md` (verdicts 2, 3, 5, 7-9, 14; Open ends 1, 4),
  `swarm/M52/chart.py`, `core.py`, `cluster/gen.sh`, `cluster/README.md`; `swarm/M60/result.md` Secs. 1-3 and
  `REVIEW.md` items 1, 5 (weighted path, controls); `rounds/R9/IDEAS.md` I11-I13, U1-U3.
- This file's `prior/` scripts and logs.

## Recommendation

**Launch, with the brief rebuilt around I12.** The weighted order is the first formulation that moves chart AN at
all: both coordinate lines tried close locally in minutes (h0 = 1 at two primes; g0 = 6, never decided before, at
65521), where DRL needed the cluster or failed. That justifies a calibrated attempt at the plane, ending in at most
one cluster job per prime, and it gives the lane a likely small deliverable (g0 = 6 at two primes, cross-checked by
I13's second formulation).
Changes against the question:
- I11 is demoted from a route to a bounded measurement (at most about 2 hours, optional): its first test is done
  (D >= 675) and its special locus consists of high-degree curves, so it cannot decide the plane at this scale; the
  lane records it as DEAD with scope and, for X38's template question, may measure one special-curve degree.
- I12 becomes the main route, with a gate: a generic line in the weighted order should close locally (up to 6 GB) at
  both primes before the plane request; if it does not fit, the request runs the generic line first and the plane
  only after its `[1]`. The local plane trace is compared with M52's DRL trace before the request.
- Cluster use is bounded: one weighted plane job per prime, 65519 only after a `[1]` at 65521; no DRL resubmission
  (K18).
- I13 stays a side leg, aimed at g0 = 6 (the line this check newly decided in chart AN), described correctly as a
  second formulation on the same exporter; the brief adds pcross in a weighted order as the independent-exporter
  try on that line.
- The deliverable stays "plane decided mod two primes, or measured sizes showing why not".
