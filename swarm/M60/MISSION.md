Last updated 2026-11-19 19:10 by the orchestrator (Claude Opus 5.5)

# M60: (AX)(i) at all parameters: stage 11 and a structural reduction of the Q != 0 part (round 8)

You are lane M60 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`, `rules/CLUSTER.md`. Read first `PRIOR_ART.md` in
this directory (it measured the leads and re-ordered this brief; its scripts `stage_line.py`, `stage_gline.py`,
`norm_deg.py`, `grading.py`, `s2v.py`, `rerun.py` and logs are in
/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/prior_M60/: copy what you need into
this directory). Then `rounds/R8/STATUS.md` rows (AX)(i) and Theorem 1, `rounds/R8/LANES.md` "Promising directions"
item 1, `KNOWLEDGE.md` K7, K18, K19, K63, K64, K66 (K65, K67: the exactness pipeline), M51 (`swarm/M51/result.md`,
`REVIEW.md`: the identities, the chart Q = 0 / Q != 0, the LP monomial rescaling of item 8), M31's `qexp.py`, `qslib`
(`lin_elim`, `msolve.write_input`), X37 (`swarm/X37/`: the stage-11 chart that decided (ii-a) on 8h0 + g0 = 0), M40
(`result.md`, `REVIEW.md`: (R_A)), the panel (`rounds/R8/panel/answer_astra.md` idea 4), M18 `theorem.md`.

## Question

(AX)(i) for ALL real parameters (h0, g0, s0) with g0 s0 != 0, at any finite nominal stage (the orchestrator checked:
M27 Theorem A applies (AX) to the jet of an analytic field, so stage 11 serves Theorem 1 as well as stage 10; STATUS
already counts (ii-a) at stage <= 11). Known: generic validity over Q at stage 10; census over F_p^3 (M41); the line
(1, -2, s0) at stage 10 (M51); at stage 11, the h-line (t, -7, 2) is `[1]` at 65521 and 65519 (PRIOR_ART, unsplit, in
257 s / 1.34 GB, where stage 10 dies at 3 GB). Not decided in 3 GB: a generic line at stage 11 (F4 degree 16, 682
pairs left) and the plane h0 = 3 at stage 11 (degree-14 wall, as stage-10 chart B). K7: stage L+1 is often cheaper.

A result counts if it achieves one of:
- (R2) one parameter plane of (i) decided locally in 3 GB, at stage 11 or 12, in some chart or coordinates (K63's
  reopen criterion); then one cluster request for all parameters at that stage, with the plane as calibration;
- (R1) a reduction of (i) to statements in at most two parameters plus exact lemmas (these then go through K67);
- (R3) a criterion lighter than stage 10 whose failure set is explicit and of dimension <= 2 (the K7 pattern).

## Leads, in order (your own ideas are welcome, in particular structural ones)

1. Stage 11 (and 12) on the plane h0 = 3, then a generic line: the chart split Q = 0 / Q != 0 at stage 11 (the
   analogue of M51's split of CORE10), the M51 referee's LP monomial rescaling, `-m 100`, stage 12 on the h-line and
   the plane, and promoting unknowns to charts as X37 did for (ii-a). Read the F4 degree and pairs left of every run;
   a formulation that lowers the degree on the plane is progress even before it finishes.
2. Structure behind the stage-11 gain: why the h-line closes at stage 11 and not at 10 (which stage-11 equations the
   unit certificate uses; whether they reduce the Q != 0 part to a smaller system). A structural explanation may
   carry to all parameters.
3. Optional (about 40 min): panel Astra idea 4 (differentiate along the symmetry line before expanding stage 10),
   judged only by the F4 degree on h0 = 3.
4. Only if you find a formulation of "v in Pi" lighter than stage 10 on a line: M40's (R_A) as the K7 pattern. Do not
   run a dimension census of its failure locus (PRIOR_ART: a curve is indicated; making it explicit is the hard part).
Dropped by PRIOR_ART: norms over the 536-point cover (t-degree about 6000 already on the cheapest line).

## Deliverable, controls and stop

- Deliverable: `swarm/M60/result.md` (and `theorem.md` for any exact lemma), scripts in this directory, evidence
  levels. Controls: a planted non-unit point for every Gröbner run of a new formulation; a K64 control (stage 9 plus
  one stage-10 polynomial, same options) before trusting a plane `[1]`; every `[1]` at a second prime.
- No time limit; your context is the limit. Drop a lead only for a measured reason (a size wall, a counterexample, a
  proof that it cannot give (R1)-(R3)) and record it in NOTES.md. Post one line on the bulletin after each lead's
  first test.
- At most one cluster request (`swarm/sw ask`), and only after a plane is decided locally, with its measured cost.
  Do not rerun direct F4 on CORE10 planes or the unsplit stage-10 core (K63); no sign or positivity probes over R (K66).
- If nothing gives a gain: write the negative result with scope (stage, chart, coordinates, 3 GB, F4 degree). It is the
  starting point of the Fable or Astra lane after 22 Nov; do not overstate ("not decided in these coordinates within
  3 GB", not "undecidable").
- Stop when your context is nearly used up; hand back with NOTES.md.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 0-3 (at most 4 threads); 3 GB per run (`ulimit -v`).
M59 runs on cores 8-11 at the same time. Delete large local files after use (the /tmp quota is 7.7 GB and shared).
