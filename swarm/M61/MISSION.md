Last updated 2026-11-21 09:21 by the brief writer of M61 (Claude Opus 5.5)

# M61 brief: (AX)(ii-a) first target, chart AN on the whole (h0, g0)-plane mod p, by weighted F4

You are lane M61 (Claude). Rules: rules/COMMON.md, rules/LANE.md, rules/CLUSTER.md.

Kind: target lane. Model: Opus at maximum effort. Cores 0-3 (`swarm/.state/M61.cores`).
Read `swarm/M61/PRIOR_ART.md` first: it measured the first tests this brief is built on.

## Question

Stage 10, (AX)(ii-a), first target (s0 = 0: no jet with nr2 != 0). Decide M52's generic chart AN (L' != 0) on the
whole region h0 g0 (8h0 + g0) != 0 mod 65521 and 65519 (fact b9112a7a). It is the one piece of the first target still
open mod p (fact f55883cb; `swarm/M52/REVIEW.md` verdict 14). The direct DRL run of this chart gave no answer at
msolve's 84000 s cap (M52/IIA10: 75 GB, F4 degree 17, 63k pairs pending); do not resubmit it (K18). The
reformulation to try is a weighted degree order by Kummer substitution (K70; idea I12), which the prior-art check
found to decide chart AN on coordinate lines locally in minutes.

## What is known (pointers)

- Chart construction: M52's split core (fact 80e146af, ACCEPTED as a construction mod p: sound for a `[1]`, not for a
  non-unit; c17 dropped, a4v and a5v eliminated with unit pivots, ratio s1v -> nr2 s1v, nr3 -> nr2 nr3, split on
  L = nr2 L' found as the factor of E0's a3v-coefficient). Charts B and AN cover a domain only if they split on the
  same E0 and L' (K59): print both and compare.
- Decided mod p (CLAIM): chart B (L' = 0) on the whole region at 65521 and 65519 (fact ae723db4); the first target on
  h0 = 1 (g0 (g0 + 8) != 0) at both primes (fact 621bd608; chart AN 629-796 s and 8.6 GB on the cluster in DRL); on
  h0 = 0 (65521, 32003) and on 8h0 + g0 = 0 (two primes, two exporters). Chart AN at six points (65521).
- Prior-art probe (`PRIOR_ART.md`, `prior/`; one engine, probes, not yet evidence): with Kummer weights
  (a2v, a3v, s1v, nr2, nr3) = (2, 4, 1, 1, 2) chart AN on h0 = 1 is `[1]` at 65521 and 65519 in 137-139 s and
  0.92 GB on two threads; with (2, 5, 1, 1, 2) chart AN on g0 = 6 (never decided before, M52 Open ends 4) is `[1]` at
  65521 in 322 s, 2.49 GB; on the generic line (1234 + 567t, 891 + 2345t) no answer: SIGSEGV at the 3 GB cap after
  592-675 s (1-2 threads), starting a weighted-degree-21 round with 8 pairs left, every pair since the degree-13/14
  growth phase reducing to zero (try it first with `SW_MEM_GB=6`). The Kummer path passed the vdim control
  (338 -> 5408 = 16 x 338). `w61.py` finds (2, 4, 1, 1, 2) best for the plane too (max weighted degree 25).
- I11 (generic fibre by interpolation) is measured and set aside: the RUR of V9 over F_p(h0, g0) has total degree
  >= 675 (the coefficients of w^300, w^169, w^1, w^0 were not reconstructed from 1393 points of a generic line; w^337:
  299/294), so the plane needs >= 2.3 x 10^5 point RURs (1.7 s each), and its special locus consists of curves of
  degree >= 300 to thousands, not lines (PRIOR_ART, "Reading of the I11 numbers").
- K70 for (AX)(i): lines in seconds, planes not in 3 GB (weighted degree 17-19, about 30k pairs); never on the
  cluster.

## What is wanted (in this order; update NOTES.md before each long run)

1. **Reproduce and control (about 30 min).** Write your own generator in `swarm/M61/` (start from
   `prior/chart61.py`; do not write into `swarm/M52/`; its default output directory and `eval61.py`'s are this
   check's scratchpad, so pass `--outdir` / set `M61_SCR` to a scratch directory of yours). Check that without
   weights it reproduces the IIA10 inputs byte for byte (plane AN fbc9658e..., line h0 = 1 4bf14a95... at 65521).
   Rerun weighted h0 = 1 and g0 = 6 at both primes. Controls, as K70 says: the vdim identity at a point (`--at`,
   stage-9 rows: 338 x prod w); and on a line a planted set in the weighted path, e.g. M52's control (chart B of the
   stage-9 rows on g0 = 6: 1124 points at 65521, `swarm/M52/result.md` Sec. 4) with small weights, exact linear
   algebra (`-l 2`), vdim = 1124 x prod w. If the planted line control is out of reach in 3-6 GB, say so and use the
   point identity plus agreement with the DRL `[1]` on h0 = 1.
   Deliverable 1: the first target on g0 = 6 mod 65521 and 65519 (chart B from M52, chart AN weighted; same E0 and
   L'), CLAIM.
2. **Side leg I13 and a second engine on g0 = 6 (at most 1.5 h).** X37's first chart on g0 = 6 at stage 10: copy
   `swarm/X37/generate.py` into `swarm/M61/` with its output directory changed, `--line g6 --level 10 --form chart`,
   msolve `-t 2 -g 2 -l 44 -m 300` for up to 30 min with `SW_MEM_GB=6`; also in a weighted order (weights from
   `w61.py`). Note: X37's chart uses the same exporter as M52's core (M31's qexp); it is an independent elimination
   and chart (a second formulation), not a second engine (K57). For an independent exporter, try pcross
   (`qslib.engines.axis`, as in `swarm/M52/engine_line.py`: its stage-10 line system with the nr2 target, no split
   needed) on g0 = 6 in a weighted order; in DRL it died at 3 GB on h0 = 1 (M52 Sec. 5). A `[1]` of either at both
   primes is a cross-check of deliverable 1.
3. **Gate: generic lines.** Weighted chart AN on at least two random lines that move both parameters, at both primes.
   Try weight vectors (also parameter weights 2), `-m 300` / `-m 100`, 2-4 threads, `SW_MEM_GB` up to 6 (one run at a
   time), up to 30 min per run. The plane request (step 4) needs at least one generic line `[1]` at both primes, with
   its time and memory; if no generic line fits 6 GB, the request may instead run a generic line first and the plane
   only after that line's `[1]` (a dependent target), and says so.
4. **The plane.** Local calibration first: the weighted plane chart AN under 6 GB for up to 30 min, and the DRL plane
   for the same time; record weighted degree, pairs pending, matrix sizes and RSS against time; compare with M52's
   IIA10 trace (`rounds/R9/cluster_out/M52_IIA10/IIA10_65521_AN_29648037.txt`). Then one cluster request (format:
   `rules/LANE.md`, generator command plus targets; base it on `swarm/M52/cluster/gen.sh`, core rebuilt on the
   cluster, inputs hashed): target 1 a generic line (calibration), target 2 the weighted plane chart AN at 65521
   and 65519 (whether both primes run at once is the orchestrator's decision at submission, `rules/CLUSTER.md`). Propose the resources from your calibration (M52's DRL plane used 75 GB and about 1.3
   busy cores; a `-t` of 8-16 is likely enough) with msolve's 84000 s cap; state what each answer means. No DRL
   resubmission, no second weighted plane job at the same prime with another vector unless the first log shows why.
5. **Optional, while the cluster runs (at most 2 h): the template measurement for X38 (B1).** One special-curve degree for
   I11 on the same generic line: the number of points of V9 meeting one informative row (c15, the a5v-free one), by
   msolve under 6 GB (`prior/chart61.py --stage 10 --core_keep 0,...,11,15 --chart N --line ...`) or by evaluating
   Res_w(m, r15) at points with `prior/eval61.py` extended. Do not interpolate anything on the plane.

## What we learn

- If the weighted plane is `[1]` at both primes: the first target of (ii-a) is decided mod p on every piece, so
  (AX)(ii-a) at stage 10 is complete mod p (second target exact). And the weighted order, not a structural
  reduction, is what moved the generic chart of a split core: the obvious next uses are M48's C10SYM chart AN
  ((AX0)(i)) and an (AX)(i) plane on the cluster (K70 "Reopen if").
- If it fails: K70's "planes not" extends to (ii-a) and to cluster scale, with a trace that says where (degree, pair
  list, memory per hour); g0 = 6 is still gained. With step 5 the "generic fibre plus finitely many special curves"
  template is measured for a two-parameter statement (RUR degree, special-curve degree): the number X38 and
  (AX0)(i)'s chart AN need.

## Standards and controls

- A `[1]` mod p is a CLAIM; two primes (65521, 65519). msolve `-l 44`: a `[1]` is sound, a non-unit is not (rerun
  with `-l 2` before reading any non-unit). Kummer substitution: sound for `[1]` (K70, ACCEPTED); substitute the
  target (nr2 and L') with the same weights; parameters and zt unweighted.
- Inputs only through `qslib.msolve.write_input` (lint every other input); record every input's sha256 in the log.
  Send the full 23-row chart (K19 item 5: no row subsets chosen at points).
- Coverage: the region is covered by charts B and AN only where both split on the same E0 and L'; for lines, compare
  the printed L'. The guards h0, g0, 8h0 + g0 are other facts' pieces.
- Second engine for a decisive plane `[1]`: agreement of its restrictions with the decided lines (h0 = 1, g0 = 6, the
  generic lines), pcross at points (`swarm/M52/engine.py`: stage-10 nr2 target `[1]`) and on a line if step 2 got it
  to run; X37's chart on g0 = 6 is a second formulation on the same exporter.
- Logs as `.txt` in `swarm/M61/runs/`, nothing over 2 MB (`.ms` inputs stay in a scratch directory and are
  regenerated; record their hashes).

## Limits and stop criterion

- 3 GB per run by default; `SW_MEM_GB` up to 6 for one run at a time; local runs at most 30 min each. One heavy process
  at a time. Cluster: the request of step 4 only (one job per prime).
- Stop when (a) the plane chart AN is `[1]` at both primes with the controls and cross-checks above; or (b) the
  cluster's generic line or plane target answers no (or the generic line is not `[1]` locally and the orchestrator
  declines the dependent request): write the measured negative with scope (stage 10, M52's chart AN in ratio form,
  msolve 0.11, weights tried, memory and time) and the lines decided; or (c) context runs low. Do not start a
  structural reformulation of chart AN beyond the weighted order: note candidates in `result.md` instead.

## Required reading

`PRIOR_ART.md` (this directory) and its `prior/` scripts; `knowledge/INDEX.md` "Tool pitfalls"; K70, K18, K19,
K59, K60, K63, K64, K7, K20 in full; `knowledge/attempts.md` "(AX)(ii-a) first target"; facts b9112a7a, f55883cb,
621bd608, ae723db4, 80e146af (`swarm/sw facts show <id>`); `swarm/M52/result.md` Secs. 1-3, 6-8, `REVIEW.md`
verdicts 2, 3, 5, 7-9, 14 and Open ends; `swarm/M52/chart.py`, `core.py`, `engine.py`, `cluster/gen.sh`,
`cluster/README.md`; `swarm/M60/result.md` Secs. 1-3 and `REVIEW.md` items 1, 5; `rounds/R9/IDEAS.md` I11-I13,
U1-U3.
