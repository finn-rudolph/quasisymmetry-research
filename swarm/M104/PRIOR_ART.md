Last updated 2026-11-26 14:50 by the prior-art check of M104 (Claude Opus 5.5)

# M104 prior art: which weights for weighted F4 (R11 U32, I75)

The question (U32 with I75, the orchestrator's prompt of 26 Nov): why does weighting the unknowns against the
parameters help (up to about x2), and when does it stop helping? Is there a rule that predicts a run's best weight
vector from its rows, without measuring on lines? Does it explain M97's Z_0 plane (x2 `[1]` in 1 h 55, DRL out of
memory at 128G in degree 18) and would it pick (3,2,4,3,5) for W11ALL? Evidence words as in `rules/COMMON.md`;
nothing here is refereed. All times are single runs on the shared workstation, so wall times are noisy (other agents'
runs); CPU times and memory are the steadier numbers.

## Closest earlier attempts

| Who | What | Outcome | Files |
|---|---|---|---|
| M60 (K70) | Kummer substitution x -> y^w (sound for `[1]`, fact 7ec0b7a5); weight search: every unknown in some top form, least maximal weighted degree (`wsearch60.py`) | (AX)(i) lines in 5-70 s where DRL died; no plane in 3 GB | `swarm/M60/result.md`, K70 |
| M61 (source of U32) | (ii-a) chart AN, generic line l1, 65521, 0.11.0, 4 threads: x1 = (2,4,1,1,2) 616 s / 4.2 GB, x2 285 s / 1.9 GB, x3 318 s, x4 507 s; h0 = 1 no change; g0 = 6 1.4x; planted control faster as prod w grows | measured, one run each (REVIEW verdict 9); the reading "pure parameter monomials in 22 of 23 DRL top forms" heuristic (verdict 14) | `swarm/M61/result.md` Sec. 1 item 8, Sec. 4-5; `REVIEW.md` |
| M61 logs (read here) | the F4 profiles of the x1-x4 runs | closing degree 23 / 31 / 40 / 49 (about 9 lambda + 13); zero reductions 32.9k / 18.9k / 18.8k / 19.1k; largest matrix 176k / 68k / 68k / 86k columns; rounds 424 / 545 / 595 / 793 | `swarm/M61/runs/log_lANr_l1234_k*`, `log_lANr_l123_k48224_p65521.txt` (line 2 of each) |
| M88's prior check, M88 | (i), stage 11, line of h0 = 3 at x1 = (2,1,3,2,5): 15.8 / 17.2 / 22.7 s for x1 / x2 / x3 (0.11.0, `-g 2 -m 300`): x1 kept. Three-parameter core: W3 = (3,2,4,3,5) from M60's search; on its line 1.8 s against 3.6 s (x2) and 2.2 s (the plane vector); W11ALL `[1]` at 65521 in 14 h 08, 161 GiB | U32 does not hold on (i); W3 chosen by search plus one line | `swarm/M88/prior/line_calibration.txt`, `swarm/M88/NOTES.md` (11:40-11:58), `cluster/README.md` T3 |
| M88 T2 | ET0 (h0 = 0, 20 unknowns) on the line s = 2: weighted (search vector WL) `[1]` 93.7 s / 1.0 GB, DRL out of memory at 3 GB | weighted against DRL only | `swarm/M88/NOTES.md` 09:17, `runs/results88.jsonl` |
| M97 | Z_0 plane (h, s symbolic, 5 unknowns): DRL out of memory at 128G in degree 18 (17-100 min), five unknowns squared (uniform x2) `[1]` at 65521 in 1 h 55, 122.5-127.7 GiB; h = 3 line 1.8x | x2 against DRL, one plane decided | `rounds/R11/JOBS.md` OUT rows 11-26 12:14-13:42, `swarm/M97/cluster/README.md` |
| M93's prior check | weight scan of the boundary at infinity of one fibre (parameters fixed): 57781 weightings, never empty; W3 a "bad compactification" (3-dimensional boundary) | another question (compactification for a lift); W3's 3-dimensional fibre boundary did not stop W11ALL: the fibre boundary does not predict F4 cost (one case, heuristic) | `swarm/M93/PRIOR_ART.md` Sec. 4 |
| R10 strategy, Route D | 200 days / 600 GB for three parameters, from (ii-a)'s DRL / 0.11.0 line-to-plane factors | a price, not a weight comparison; W11ALL's 14 h superseded it | `rounds/R10/STRATEGY_i.md` Route D |
| M72's prior check | a heavy weight on the Rabinowitsch variable shrinks line-certificate lift supports 5-20x | the only earlier use of a guard-variable weight; never in an F4 run | `swarm/M72/PRIOR_ART.md` "Ideas found on the way" |

Every Kummer run in the repository (M60, M61, M88, M97) weights the unknowns only; the Rabinowitsch variables `zg*`
(and ET0's `z`) keep weight 1 and the parameters weight 1. No repository note covers the literature. From the
checker's memory, not checked here: Faugère, Safey El Din and Verron (J. Symbolic Comput. 2016) treat weighted
homogeneous systems: F4 after x_i -> x_i^(w_i) in DRL, with a weighted Macaulay bound when the highest weighted
components form a regular sequence. Our systems are overdetermined with empty varieties and have zeros at infinity in
every weighting (R10 T1, M93), so that hypothesis fails; it gives vocabulary, not a predictor.

## What is new

- Nobody tried to predict the vector from the rows; U32 was a recorded observation with a heuristic reading.
- New in this check (below): the reading of verdict 14 does not discriminate between systems; a cheap row statistic
  (lambda*) fits the four systems profiled so far; the weight of the Rabinowitsch variables is a second, untried knob,
  with effects as large as the scale's, in both directions.

## Cheapest decisive first test (run 26 Nov 13:51-14:50, cores 16-19, every run through `swarm/sw run M104`)

Scripts in `swarm/M104/` (docstrings give the usage): `gen104.py` (M97's Z_0 model on a line, any Kummer
weights; read-only use of `swarm/M97/prior/z0lib.py`; its h = 3 inputs are byte-identical to `gen_z0.py --h0 3`, with
and without `--kummer ...=2`: sha256 89716e11..., 735d5ff4...), `prof104.py` (row profiles; `--rekummer` re-weights
any input, guard variables included), `run104.py` (msolve master, the suite-passed workstation build, 4 threads,
`-g 1 -l 44`, no pair cap unless said, `-v 2`, F4 profile by `swarm/M88/cluster/f4prof.py`, cap 2.6 GB).
Every run: one JSON line in `runs/results104.jsonl` (input sha256 included), profile in `runs/f4_<tag>.txt`. Inputs:
Z_0 (core + F1..F4, guards s kappa_6) at 65521 on M97's calibration line h = 3 and on the generic line h = 1234 + 567 s;
(i)'s stage-11 line of M88's prior check (input b46b6227 = `swarm/M88/scratch/gen/w11h3l_65521.ms`, weights
(2,1,3,2,5)); M88's ET0 gate line s = 2 (5444d896, weights WL). "xk" = the input's unknown weights times k, "gk" /
"zk" = the guard variables' weight k, "l32" = unknowns x3 and parameter weight 2.

| System, line | weights | answer | wall s | CPU s | GB | closing degree | zero red. |
|---|---|---|---|---|---|---|---|
| Z_0, h = 3 | x1 (DRL) | `[1]` | 38.3 | 126 | 0.96 | 16 | 22.8k |
| | x2 | `[1]` | 27.8 | 84 | 1.40 | 25 | 18.3k |
| | x3 | `[1]` | 37.3 | 114 | 2.46 | 36 | 19.1k |
| | x4 / l32 / l12 (lambda 1/2) | unfinished at 2.6 GB | 74 / 56 / 41 | 210 / 153 / 109 | cap | (35 / 32 / 19) | |
| | x1 g2 / x1 g4 | `[1]` | 22.2 / 38.9 | 72 / 135 | 1.08 / 0.77 | 16 | 30.3k / 30.8k |
| | **x2 g2** | `[1]` | **11.0** | **29** | **0.70** | 25 | 12.9k |
| | x2 g4 / x2 g8 | `[1]` | 17.9 / 31.1 | 53 / 91 | 0.46 / 0.49 | 25 | 19.5k / 21.4k |
| Z_0, h = 1234 + 567 s | x1 / x2 | unfinished at 2.6 GB | 30 / 54 | 85 / 167 | cap | (15 / 19) | |
| | **x2 g2** / x2 g4 | `[1]` | **35.2** / 51.9 | **103** / 148 | **1.33** / 1.03 | 25 | 22.3k / 26.1k |
| (i), h0 = 3 line | x1 = (2,1,3,2,5) | `[1]` | 8.7 | 27 | 0.44 | 17 | 3.6k |
| | x2 / x3 | `[1]` | 8.1 / 10.5 | 23 / 29 | 0.19 / 0.22 | 29 / 41 | 5.6k / 6.8k |
| | l32 | `[1]` | 96.8 | 248 | 0.41 | 46 (5506 rounds) | 6.0k |
| | l12 (lambda 1/2) | unfinished at 2.6 GB | 160 | 527 | cap | (28) | |
| | x1 g2 / x1 g4 | `[1]` | 4.9 / 4.4 | 14 / 13 | 0.24 / 0.21 | 18 / 19 | 2.9k / 1.7k |
| | **x2 g4** | `[1]` | **3.9** | **8** | **0.07** | 30 | 1.0k |
| ET0, s = 2 (`-m 0`) | WL z1 / z2 / z4 | unfinished (cap or 400 s) | 285 / 400 / 345 | 888 / 1261 / 1020 | cap | (13 / 14 / 14) | |
| ET0, s = 2 (`-m 300`, M88's mode) | WL z1 | `[1]` | 168 | 568 | 1.0 | 13 | 6.0k |
| | WL z4 | `[1]` | 242 | 800 | 1.26 | 14 | 8.6k |
| | x2 (of WL) | `[1]` | 163 | 529 | 1.03 | 23 | 13.8k |
| | x2 z2 | unfinished at 300 s | 300 | 855 | 0.99 | (24, 1084 rounds) | |

What it shows:

1. **The scale has a U-shape and the bad side is sharp.** In all three systems x3 and beyond cost more than x2, and
   lambda < 1 (parameters heavier) or a parameter weight other than 1 (l32: unknowns x3, parameter x2) is far worse:
   unfinished on Z_0, 10x slower on (i) with 5506 one-pair-per-round F4 rounds. The closing degree is linear in the
   scale: about 10 lambda + 6 (Z_0, h = 3), 12 lambda + 5 ((i)), 9 lambda + 13 ((ii-a), M61's logs), 19 lambda + 3
   (W11ALL's line, M88's profiles). From x1 to x2 the zero reductions drop (Z_0 22.8k -> 18.3k, (ii-a) 32.9k -> 18.9k);
   beyond x2 they stay flat while rounds, matrix widths and memory grow. That is the descriptive "why" (heuristic).
2. **The reading of M61 verdict 14 is not a predictor.** (i)'s rows at x1 have a pure parameter monomial in all 48
   top forms, and their (unknown degree, parameter degree) profiles have the same shape as Z_0's (a long edge of
   slope 1, a short edge of slope 2, then the vertex of highest unknown degree; `prof104.py`), yet (i) gains at most
   1.1x from x2 (8.7 -> 8.1 s; in M88's mode x1 was 8 % faster) while Z_0 gains 1.5x in CPU. Their closing points are
   alike too (10, 6) and (12, 5). So the size of the gain is not readable from the rows' two-dimensional profile.
3. **A row statistic that fits so far: lambda*.** For a row f with terms at (U, P) (weighted unknown degree, parameter
   degree), lambda_c(f) is the least scale at which f's top form contains its highest-unknown-degree terms;
   lambda* = max over rows. Measured: Z_0 at DRL lambda* = 2 on the h = 3 line, the generic line and the plane (best
   x2); (i) at (2,1,3,2,5) lambda* = 2 (x2 ties x1); W11ALL's core at W3 = (3,2,4,3,5) lambda* = 1 on its line and its
   plane (W3 itself best, x2 2x slower); ET0 at WL lambda* = 2 (x2 ties WL: 529 against 568 CPU s at `-m 300`).
   Wherever there are data beyond lambda* (Z_0, (i), W11ALL), scaling beyond it lost. So "scale to lambda*, never
   beyond, never below 1" is consistent with every measurement; it keeps W3 for W11ALL and picks x2 for Z_0's plane.
   On the plane inputs the edge at lambda* runs from the row's highest pure parameter monomial to its highest-unknown
   part: lambda* weights the unknowns so that both have the same weighted degree, the rows as close to weighted
   homogeneous as the scale allows (a reading, heuristic). Four systems, one to three inputs each, single runs:
   heuristic. It predicts a direction, not the size of the gain; (ii-a)'s lambda* at (2,4,1,1,2) is not computed.
4. **The guard weight is a second knob, with large effects both ways.** Weighting the Rabinowitsch variables (sound
   for `[1]`: K[z'] is free over K[z], the argument of 7ec0b7a5) cut CPU 2.9x and memory 2x on Z_0's h = 3 line at x2
   (g2), 2.9x CPU and 2.7x memory on (i)'s line at x2 (g4), and made Z_0's generic line, unfinished at 2.6 GB at x1
   and x2, close in 35 s at 1.33 GB (x2 g2). Heavier is worse again (Z_0: g4, g8). On ET0 it hurt: z4 1.4x slower at
   WL, and x2 z2 unfinished at 300 s where x2 took 163 s. No rule for it yet: it must be calibrated per system.
   Mechanism unknown (heuristic: a light Rabinowitsch variable lets F4 build many low-degree z-multiples early; the
   weighted runs have 4-6x more rounds; M72 saw smaller certificate supports with a heavy one).
5. **Lines are a guide, not a price.** Z_0's h = 3 line ranked x2 over DRL by 1.5x in CPU but used less memory at DRL
   (0.96 against 1.40 GB); on the plane DRL died at 128G and x2 closed. The coordinate line h = 3 is also far easier
   than a generic line (unfinished at x1 and x2 in 2.6 GB). Calibrate on generic lines.

Not run (the hour's budget): (ii-a)'s chart AN (regenerating M61's inputs; lambda* at (2,4,1,1,2) unknown), the
dimension of the top forms' common zero set (the zeros at infinity of a weighting; a candidate predictor in the sense
of Faugère-Safey El Din-Verron, not computed), any plane.

## Expected failure mode

- The guard effect is system-dependent already on lines (ET0 lost), and it may not carry to planes, or only partly
  (the line-to-plane transfer has one decisive data point, Z_0, and memory did not transfer there). The plane A/B runs
  of the brief decide this in hours.
- lambda* may fail on the next system: it is fitted to four, with small gains on (i). A rule that predicts the size of
  the gain needs the ideal (closing point, certificate support), not the rows (item 2): do not expect one.
- A lane can drift into tuning msolve options (pair cap `-m`, threads, mode) that change rankings: the ET0 rows above
  rank differently at `-m 0` and `-m 300` (K60). Fix the mode per system.

## Required reading

K70, K60, K63, K18, K19 in full (`knowledge/methods.md`, `knowledge/mathematics.md`); fact 7ec0b7a5 (`swarm/sw facts
show 7ec0b7a5`); `swarm/M61/result.md` Sec. 1 items 2-3, 8, 10 and Sec. 4, `swarm/M61/REVIEW.md` verdicts 3, 4, 9, 14;
`swarm/M88/prior/line_calibration.txt`, `swarm/M88/NOTES.md` (T1-T3 entries), `swarm/M88/cluster/README.md` T3;
`swarm/M97/cluster/README.md`; `rounds/R11/JOBS.md` OUT rows of M88/W11ALL, M97/Z0P, M97/Z0W; this file and
`swarm/M104/runs/results104.jsonl`; `swarm/M72/PRIOR_ART.md` "Ideas found on the way".

## Recommendation

Launch, with the question changed. The first test answers the question as posed in the negative: no rule from the
rows predicts the gain (item 2), and the candidate reason of U32 does not discriminate. It leaves a cheap row
rule (lambda*, item 3) that fits all data, and it found a second knob nobody tried, with 3x gains on two systems and a
loss on the third (item 4). What decides whether plane runs finish is now (a) whether lambda* and the line-calibrated
guard weight carry to planes, and (b) a calibration step that every plane and multi-parameter run (the pressure
planes to come, M97's twins, M77's Q2PLANE, which has run unweighted since 23 Nov) can use in minutes. Both are measurements with a clear end: a target lane, model Opus (measurement and
pipeline work, `rules/ORCH.md` "Models"), effort xhigh. Brief: `MISSION.md`.

Given up against the question: "predict the best vector without measuring" (item 2 says the gain's size needs the
ideal); the brief asks for a rule for the scale (lambda*) plus a short line calibration of both knobs, validated on
planes. "Explain why" stays a side question.

If the user prefers no lane: two cluster A/B runs give most of the value without one (MISSION.md, requests P1 and
P2: (i)'s plane h0 = 3 in four weightings, minutes each; Z_0's plane at x2 g2 at 65521, about 2 h); the findings above
then go to a short referee, with a K70 rewrite if P1/P2 confirm the guard effect.
