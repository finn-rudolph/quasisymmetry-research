Last updated 2026-11-19 21:21 by the referee of M60 (Claude Opus 5.5)

# M60 review (round 8): weighted F4 for (AX)(i); lines decided, planes not

**What I read:** `MISSION.md`, `PRIOR_ART.md`, `result.md`, `NOTES.md`, `runs/results.jsonl`, the F4 logs in
`runs/logs/`, `ms60.py`, `core60.py`, `spec60.py`, `exp60.py`, `wsearch60.py`, `autow60.sh`, `run.sh`; M31 `qexp.py`;
`qslib/msolve.py` (`format_input`, `run_msolve`, `vdim`); the (AX)(i) row and Theorem 1 of `rounds/R8/STATUS.md`;
`rounds/R8/LANES.md` item 1; K7, K18, K19, K39, K60, K63-K67; `swarm/M51/result.md`, `REVIEW.md`; CORE10
(`rounds/R8/cluster_out/M43_CORE10/`).

**How I ran things:** scratch copy of the lane's scripts in `.../scratchpad/ref_M60/` (nothing written to the
repository except this file). Cores 0-3, `ulimit -v` 3 GB, msolve 0.11 `-g 2 -l 44 -m 300`, 2-4 threads.
- Lane path, regenerated from scratch: the stage-11 export over Q (`exp60.py 11 sym sym sym`, 100 s, 1.4 GB), the
  3-parameter cores (`core60.py ... t u v --order lin`, with and without `--stages 5,6,7,8,9,10`) at 65521 and 65519
  (94 s / 1.9 GB and 31 s / 0.6 GB), `spec60.py`, `wsearch60.py`, `ms60.py --wsub`.
- Independent path: my own writer `ref_M60/my/myw.py` (no qslib, no M60 code; reads CORE10 from
  `coresym_L10.json.gz` and M50's core from `swarm/M50/runs/elim_sym.core.out`; Kummer substitution, guard
  h0 g0 s0, times (8h0 - g0) for M50, on the line; my own weight search). Every file passes `qslib.msolve.lint_file`.
  msolve was called directly. The scripts are in the scratchpad, not in git; copy `myw.py` (5 KB) to the repository
  if this evidence should be tracked.

## Verdicts

1. **Soundness of the Kummer substitution for unit tests (question a). ACCEPTED (re-derived).**
   - Let I = (F_i(x, t), G(t) z - 1) and J = (F_i(y^w, t), G(t) z - 1), with y_j^(w_j) substituted for x_j only.
     K[y] is a free K[x]-module with basis y^a, 0 <= a_j < w_j, so J ∩ K[x, t, z] = I. Hence J = (1) iff I = (1),
     over any field, in characteristic p included. No algebraic closure is needed. The lane's argument (y -> y^w is
     onto over the closure) is also correct.
   - The line parameter t and the guard variable are not substituted. `ms60.py` composes the guard with the same
     map (`gd.compose(*wimg)`). The guard is h0 g0 s0 on the line: for `spec60.py` cores there are no other guards,
     because all pivots are parameter monomials (checked below).
   - msolve: inputs from `write_input` (strict format, re-parsed); 65521 and 65519 are in (2^15, 2^16) (K60).
     With `-l 44` every row is an ideal element, so the probabilistic linear algebra cannot create a false `[1]`.
   - The lane's further claim (F4 on the substituted input is F4 in the weighted degrevlex order of the original) is
     right in outline: S-pairs and reductions stay in K[y^w]. Soundness does not need it.
   - Exact consequence, checked: vdim is multiplied by exactly prod w_j. See item 5.
2. **Stage 10, unsplit core + guard h0 g0 s0, weighted order: `[1]` on four lines, every point with h0 g0 s0 != 0 over
   the closure of F_p. CLAIM (two primes, three cores, two writers).**
   - (t, -7, 2), the h-line, where unweighted F4 fails (K63):
     - lane path (`r10hl_w21324`, weights (s1v, nr2, nr3, ni2, ni3) = (2,1,3,2,4)): 15.4 s / 157 MB at 65521, 13.2 s
       at 65519. The F4 profile is identical to the lane's log (top matrix 12961 x 17828).
     - other weights (2,1,3,2,5): 14.5 s.
     - CORE10, my writer, weights (s1v, s2v, nr2, nr3, ni2) = (2,4,1,3,2): 14.8 s / 151 MB (65521), 12.7 s (65519).
       This is the core and the line on which K63 records the failure: M51 crashed at 3 GB, F4 degree 16.
     - M50's core (independent exporter e50), weights (2,5,1,3,2): 21.4 s / 195 MB at both primes.
   - (3+5t, -7+2t, 2+11t), the generic line:
     - CORE10 (3,5,2,4,3): 70.6 s / 213 MB (65521), 70.9 s (65519);
     - M50's core: 62.8 s (65519);
     - lane's core: 66 s / 69 s (lane's logs; not rerun at stage 10, but rerun at stage 11, item 3).
   - (3, t, 2) and (3, -7, t), coordinate lines: CORE10, weights (1,4,1,3,1) and (2,4,1,3,2): 7.2 s and 5.1 s at both
     primes. The lane decided these two only at stage 11; stage 10 is new here.
   - (1, -2, t), M51's line: lane 6.4 s, one prime. It agrees with M51's refereed unweighted `[1]`.
   - **Is it the right system (question c)? Yes.**
     - The stage <= 10 conditions of the L = 11 export are identical over Q to the L = 10 export: 55 conditions, same
       stages (`my/cmpstage.py`). So `--stages 5..10` is the genuine stage-10 system.
     - Rebuilt stage-10 core: 24 polys in s1v, nr2, nr3, ni2, ni3. 18 pivots, all constant x t^a u^b v^c; guards t,
       u, v only. Polys 0-2 are scalar copies, which is harmless. So it is the unsplit core and `spec60.py` is valid
       wherever h0 g0 s0 != 0.
     - CORE10 and M50's core are the refereed unsplit cores (M51 review, item 1).
     - h0 = 0 lies in the guard locus: one point each on the h-line and the generic line, not covered (row
       (AX)(i) "Missing": AXh0). g0 = 0 and s0 = 0 are outside (i).
3. **Stage 11, lane's core, weighted: `[1]` on (3,t,2), (3,-7,t), (t,-7,2), (3+5t,-7+2t,2+11t). CLAIM (two primes).**
   - Reproduced: the generic line in 21.9 s / 212 MB at 65521 and 22.1 s at 65519, with the lane's top matrix
     (10495 x 15046). Other weights (3,2,4,3,6): 39.7 s. The g-line in 3.6 s and the h-line in 6.8 s.
   - The rebuilt stage-11 core matches the lane's description: 52 polys, 22 monomial pivots, guards t, u, v.
   - These four results are now implied by item 2: stage 11 contains stage 10.
4. **Unweighted comparisons, stage 12 on the h-line, the lane's stage-12 export failures (result rows 3-4). Accepted
   as measurements.** Checked against `results.jsonl` and the logs; not rerun.
5. **Planted points and a weighted-path calibration (question d). Accepted; partly calibrated.**
   - Planted points come back with vdim exactly prod w_j. Lane: 48, 60, 72, 360. Mine: 48 (`r10hl`), 360
     (`r11rl`, both primes), 60 (M50's core), plus a planted point in CORE10.
   - **K64 control in the weighted path (mine).** CORE10 stage 9 + core[5] on (1, -2, t), weight 2 on s1v, same
     options (`-l 44 -m 300`, 4 threads): non-unit and 0-dimensional, vdim **12048 = 2 x 6024**, 226 s, 1.17 GB. The
     6024 is the unweighted vdim of M51's referee. So the Kummer path gives the exact non-unit answer on a
     6000-point line system of the decided kind.
   - **Not calibrated:** a K64 control at the decided weights. It would have 48-360 x 6024 points, out of reach
     (lane: degree 38 at 600 s, crash at 338 s). Without the guard, the weighted h-line does not return `[1]`: it
     runs to degree 37 and stops at 3 GB in 93 s. That is consistent with solutions at h0 = 0, but it is not a
     calibration.
   - What the decided lines rest on: the algebra of item 1, the vdim identity, two primes, three cores (two
     exporters), and agreement with unweighted `[1]` where unweighted finishes ((t,-7,2) at stage 11; (1,-2,t) at
     stage 10).
6. **Mod-p exporter `qexp_p.py` = exact export mod 65521 (row 6). Accepted as measured** (not rerun; no decisive
   result uses it).
7. **Planes and stage 12 not decided in 3 GB (Sec. 3, question e). Accepted as measurements.**
   - The table matches `results.jsonl`. Wording: "not decided in these coordinates (lin/CORE10-order cores, chart
     s0 = 1, parity quotient; DRL and the listed weights; msolve 0.11; 3 GB; 65521) within 3 GB".
   - My measurement: the generic line inside the plane h0 = 3, (3, -7+2t, 2+11t), with the plane's weights
     (2,1,3,2,5): `[1]` in 9.4 s / 191 MB, F4 degree 17, at most 12602 columns. The plane run at the same weighted
     degree 17 has 47666 columns, 129 rounds and about 200 new elements per round, without closing.
   - So the plane's excess is the second parameter (coefficient growth in it), not the order. The weighted order
     does not touch it.
8. **Structure (Sec. 4): the core facts accepted (rebuilt, item 2). The rest is measured and not rechecked** (ni3-linear
   block, top forms, chart s0 = 1, K55 parity). None of it carries a result.
9. **(R1)-(R3) not reached; no cluster request.** Correct reading of the brief.

## Errors and overstatements

- `result.md` line 3, title "decides every line in seconds": five lines were tested (six with mine) in 2-71 s. Say
  "decided every line tested".
- `result.md` Sec. 2, row 1, "Domain: all points of each line with h0 g0 s0 != 0": add "over the closure of F_p (mod p,
  CLAIM)". Same in Sec. 1.
- `result.md` Sec. 1, "K63's ... is a property of the DRL formulation": correct, but the lane showed it on its own core
  only. It now holds for CORE10 itself (item 2).
- The lane's K64 attempts (`rl_K64_s9p20`, `sl_K64_s9p20`) did not first check that core poly 20 is outside I_9
  (K64). This is moot: no answer.
- `result.md` Sec. 5, "K65's one-parameter certificates could make any chosen line exact over Q": untested. The
  certificate support of these systems was never measured.
- Pitfall met here, already in `rules/LANE.md`: msolve run by hand under `ulimit -v` without `OMP_NUM_THREADS`
  segfaults at once. qslib's `run_msolve` sets it.

## What the lines decide, and the all-parameter assessment

- A line `[1]` covers that line only. It can miss curves and points of the exceptional set E of (i).
- A generic line, however, meets every 2-dimensional component of E. It misses one only if the meeting points lie at
  infinity or on h0 g0 s0 = 0.
- So the generic-line `[1]` at stage 10 (two primes, three cores) is heuristic evidence that E_10 mod p has no surface
  component. What remains is curves and points, which a generic plane would see.
- **Does the weighted order change the all-parameter assessment (K63, LANES item 1)? For lines, yes; for (i) at all
  parameters, no.**
  - The "Q != 0 part" is not a wall on lines. M51's chart split is no longer needed there.
  - The bottleneck is the second parameter: no plane is decided locally in any formulation. K18's reopen criterion
    (a converging F4 log) is not met.
  - LANES item 1 should name the target as "planes (the second parameter)", not "the Q != 0 chart".

## STATUS changes (`rounds/R8/STATUS.md`, row (AX)(i))

- **mod p column**: after "...calibrated controls on that line (...) (`swarm/M51/REVIEW.md`)" insert:
  "; four more lines, stage 10, every point with h0 g0 s0 != 0: (t, -7, 2), (3, t, 2), (3, -7, t), (3+5t, -7+2t,
  2+11t), unsplit CORE10 + guard in a weighted order (Kummer substitution x_j -> x_j^w_j of the unknowns, equivalent
  for unit tests): `[1]` at 65521 and 65519 in 5-71 s, <= 0.25 GB (referee's writer); second cores on (t, -7, 2) and
  the generic line: M60's own core (both primes) and M50's core (h-line both primes, generic line 65519); stage 11
  on the same four lines (M60). Weighted-path control: CORE10 stage 9 + core[5] on (1, -2, t), weight 2 on s1v,
  vdim 12048 = 2 x 6024; no K64 control at the decided weights (out of reach) (`swarm/M60/REVIEW.md`)"
- **Missing column**: replace "the unsplit core (chart Q != 0) fails on a coordinate line" by "the unsplit core fails
  on a coordinate line in DRL but decides lines in 5-71 s in a weighted order (M60); no plane in 3 GB at stage 11 in
  eight formulations, DRL and weighted (M60: weighted degree 17-19, ~30k pairs; the in-plane generic line closes at
  degree 17 in 9 s); stage-12 export > 3 GB for a plane".

## KNOWLEDGE entries

### K70. Weighted F4 by Kummer substitution: lines cheap, planes not
- Lesson: msolve has only DRL. Substituting x_j -> y_j^(w_j) for the unknowns gives F4 in a weighted order, and
  `[1]` is unchanged: K[y] is free over K[x], so J ∩ K[x] = I. Choose weights so that every unknown occurs in some
  weighted top form (`swarm/M60/wsearch60.py`).
  - On (AX)(i) it turned DRL failures at 3 GB into `[1]` in 5-70 s at about 0.2 GB on every line tried, at stages
    10-11, with three cores (M60's, CORE10, M50's).
  - It did not move planes (weighted degree 17-19, ~30k pairs at 3 GB). The in-plane generic line closes at the
    same degree in 9 s, so the plane's cost is the second parameter, not the order.
  - Controls: vdim is multiplied by exactly prod w_j. A K64 control at the decided weights is out of reach; use the
    vdim identity at small weights (CORE10 on (1, -2, t): 12048 = 2 x 6024).
- Scope: msolve 0.11, 3 GB, 65521/65519; (AX)(i) lines at stages 10-11. Not tried: Singular `std` in `wp` (slower on
  the h-line), the cluster.
- Evidence: soundness exact (algebra); runs CLAIM mod p. Source: `swarm/M60/result.md`, `REVIEW.md`; added
  2026-11-19 by the referee of M60
- Reopen if: a formulation removes the second parameter's cost (e.g. a generic-fibre certificate plus finitely many
  special lines, K65/K67), or a plane log converges.

**Update to K63** (append): "Update (M60 referee, 19 Nov): the line failures were an artefact of DRL. In a weighted
order (K70) the unsplit CORE10 decides (t, -7, 2) in 15 s and a generic line in 71 s. The plane wall stands: eight
stage-11 formulations, DRL and weighted, at 3 GB (M60). Reopen criterion unchanged."

## Open ends

- **Cluster measurement of the plane h0 = 3, stage 11, weights (2,1,3,2,5) (question f): not recommended.**
  - At 3 GB the run is still inside weighted degree 17: 129 rounds, 11.5k elements, about 200 new per round, pairs
    7k -> 31k. Columns roughly double per degree (6.6k, 12k, 23k, 48k at degrees 14-17).
  - One or two more degrees would need tens of GB. There is no sign of closing, so there is no basis for a time or
    memory estimate (K18).
  - What an answer would decide: `[1]` would decide one plane mod one prime. It would still need 65519 and could
    not get a K64 control at these weights. It would not touch the third parameter.
  - No answer would repeat K18. The brief's gate (a plane decided locally) failed.
  - Ask for it only if a local run shows the pair list falling at degree 17 or 18, for example with a structural
    reduction.
- **Smallest useful next steps** (local, for the 22 Nov lane):
  1. Measure the size of a K65 certificate (cofactor support, pivot system) for a weighted line at stage 10, to see
     whether K65/K67 could carry lines and then planes.
  2. Look for the special-parameter set of a plane: the generic line of the plane is `[1]` in seconds, so a plane
     reduces to finitely many special lines once that set is explicit.
- Scratch files of this review: large files deleted; the scripts (`my/`) and logs stay in the scratchpad.
