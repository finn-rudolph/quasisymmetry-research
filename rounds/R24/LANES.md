Last updated 2026-12-17 11:25 by the orchestrator

# Round 24: lanes

Last merge commit: `7ed063716a086199ede30c38b91ce3ef0ce6f49f` (2026-12-13 19:34, "[ORCH] Close R23 with shorter angular rigidity proofs and smooth QA shells").

Status: opened 13 Dec 20:30 after round 23's close. The [aim](aim.md) is to determine the restrictions imposed by exact quasisymmetry on finitely many flux surfaces of a real-analytic MHD equilibrium.

Astra persistent completed the [survey](related_problems/README.md) on 14 Dec, 17:27–17:44, on 6–7, stopping early. Hodge was the closest of [Clay's four unsolved problems](https://www.claymath.org/millennium-problems/). No credible route emerged. The earlier [biharmonic CMC draft](related_problems/bmo.md) passed a separate [Astra xhigh review](related_problems/bmo_review.md) on 4–5. Classification and priority are outside that verdict.

## Open items carried over

- The [QS.N comparator](N_comparator.md) job 32790516 ended out of memory on 14 Dec. Statement match and axiom whitelist passed. No independent replay succeeded. [Logs and preserved exports](JOBS.md).

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, each removed when launched or dropped; kept clean
(`rules/ORCH.md`, A lane's life). Source in brackets.

### Lean proof organization

The user approved the [staged cleanup](../../swarm/X252/result.md) and
[calculation index](../../lean-pressure/CALCULATIONS.md) on 15 Dec.
On 16 Dec the user requested consolidation across the pressure proof only.
Use mathematical boundaries. Drop unnecessary intermediate steps and
keep brief applications in Proofs. No file size target.

The inventory at `84c0b1c` covers 2,288 Proofs, 1,395 Lib and 39 Data files.
The counts include applications and mixed modules. They identify what to
inspect, not how many files to remove.

| Area | Scope and action |
|---|---|
| 23 | X254 checks the 391 X209 and X225 outputs. Use X240 for both endpoints. Defer X250’s shortcut unless blocked. |
| 13 | After 23, X261 checks the 304 X204, X226 and X227 files, including the 142 outputs of X227’s generator. |
| 14 | After 13, X263 checks the 55 X190, X201 and M245 files and nine M245 RankRows helpers in Lib. Check shared uses in 15. |
| C43 and other registered inputs | X262 checks M213’s divisions of A, B, S and Wv, and the remaining package generators including the row lift. |
| Pending branches | X257 combines eight files into two fifth-order rows, coordinated with X245. X228 and X246 remove redundant generator limits. |

The smaller X222, M212 and M233 groups showed no size-driven splits.
Follow the [large calculation policy](../../lean-pressure/README.md#large-calculations)
on every branch at integration.

### Remaining pressure proof work

Launch only the work needed for the formalization. Check each group against
the latest combined axiom audit and the active lanes before assigning it.

- For 13 use [X226](../../swarm/X226/result.md) and [X256](../../swarm/X256/result.md).
  Coordinate with X261 on moves of shared modules.
- For 20 use the [list of local tests](../../swarm/X224/result.md#what-remains-on-20).
  Check the angular axis, vertical cases, tilt and
  isolated direction. Use [the signed lift](../../swarm/X265/result.md) for the star and secondary tests.
- For 25 check the [integer tests](../../swarm/X241/certificates.md)
  and the remaining local comparisons after the direct inputs are available.
- For 20–22 and 24–30 group witnesses by the common example. Use the reviews of
  [20–23](../../swarm/X178/REVIEW.md), [24–26](../../swarm/X179/REVIEW.md),
  [27–28](../../swarm/X180/REVIEW.md) and [29–30](../../swarm/X181/REVIEW.md).
  Reuse X264’s helix for 26 and 29. Share X164’s controls across 24, 25,
  28 and 29, X158’s example across 20 and 26, and the conics across 21–23.
  The definite physical example for 30 can proceed independently.

### Proposals for analytic fields

- **Finiteness of QS tori.** Check [M180’s referee extension](../../swarm/M180/REVIEW.md#open-questions-and-next-steps)
  on degenerate accumulation. The case of all lines closed, constant pressure and an axis with only flat
  defining labels is [open](../../knowledge/graph/d26e56f8.md).
- **Two-surface vacuum bound.** Can two tori give a uniform fourth-order estimate?
  See [X166’s referee](../../swarm/X166/REVIEW.md#next-steps) on the two-ellipse residual.
- **Analyticity from a common return period.** Check the [M187 referee's proposed extension](../../swarm/M187/review/product.md) to force-free fields, including the resonant cable.
- **Transverse vacuum traces.** Check the [six exceptional radii](../../swarm/M188/review/modes.md) and [mirror criterion](../../swarm/M188/review/paraboloid.md) from the M188 referee, then assess the nonlinear problem.
- **Analytic action and isolated tori.** Check [M189’s referee extensions](../../swarm/M189/review/extensions.md), especially the proposed removal of the rank condition in a filling.
- **Early transport for closed lines.** [M189’s referee](../../swarm/M189/REVIEW.md#open-questions-and-next-steps) suggests a shorter argument for the all-closed case with a definite Hessian.
- **Shear at a resonance.** [X170’s referee](../../swarm/X170/REVIEW.md#next-steps) suggests studying cancellation near a simple zero at the threshold of the bandwidth bound.
- **Two pressure tori.** [X169’s referee](../../swarm/X169/REVIEW.md#next-steps) proposes searching for profiles satisfying the simultaneous mixed and signed constraints of R11.

[Other R23 proposals](../R23/LANES.md#follow-ups-from-r23) remain in the closed round.

### Smooth follow-up to X186

- **Start rotation from one isodynamic torus.** Check [the referee’s argument](../../swarm/X186/review/one_leaf.md) for an infinitely flat isodynamic torus of revolution in a QS collar. At finite transverse order it is open whether one such torus suffices. No such input is needed in a filling.

## Lanes

Time lost to the usage interruption from 15 Dec 15:30 to 16 Dec 10:48 was restored for X224, X238, X218 and X241.

The workstation was suspended 13:46–14:17 EST on 15 Dec. X214, X241, X244, X250, X239 and X251 were allowed the lost 31 minutes.

Credit X290, X291 and X292 the workstation interruption from 00:16 to 03:24 EST on 17 Dec when resuming.

From 14 Dec 19:41 use Astra xhigh for all new work, retries and referees. The four unstarted proof briefs moved from M258–M261 to X187–X190.

X236 reserved for [pressure-only checker optimization](../../swarm/X236/BRIEF.md), Astra xhigh, deferred until full-proof profiling.

Next free IDs: M273 (Claude, on hold), X310 (Astra). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| M187 | Spatial analyticity through the axis in X144 and X148 | repository, Opus xhigh, 8-11, 1 GB, cluster | 2026-12-13 20:52, 4 h | ENDED. [Analyticity of all four physical fields accepted with corrections](../../swarm/M187/REVIEW.md). Use the referee’s interior proof. Lane 105 turns, 4,355,715 ms, $16.33 reported. Referee 4,068,829 tokens. |
| M188 | A transverse non-resonant QS torus in a non-axisymmetric vacuum filling | repository, Fable 5.2 xhigh, 12-15, 1 GB, cluster | 2026-12-13 20:55, 4 h | ENDED. [Special exclusions and conditional formal shear result accepted](../../swarm/M188/REVIEW.md). General question open. Lane 221 turns, 8,115,157 ms, $50.27 reported. Referee 9,920,865 tokens. |
| X170 | Does an isolated angular QS torus force zero shear in an analytic filling? | repository, Astra persistent, 4-7, 1 GB, cluster | 2026-12-13 20:56, 5 h | ENDED. [Partial exclusions accepted](../../swarm/X170/REVIEW.md), including the Gardner family. General question open. Lane 85,495,158 tokens. Referee 10,725,392 tokens. |
| X169 | Two isolated angular QS tori in one real-analytic filling | repository, Astra persistent, 0-3, 1 GB, cluster | 2026-12-13 21:14, 5 h | ENDED. [Partial rigidity and pair exclusions accepted](../../swarm/X169/REVIEW.md). Both general versions open. Lane 83,831,530 tokens. Referee 10,668,788 tokens. |
| M189 | Shorter analytic proof of Question 1, including invariance of the tori | repository, Fable 5.2 xhigh, 8-11, 1 GB, cluster | 2026-12-13 23:27, 4 h | ENDED. [Analytic shortcut accepted](../../swarm/M189/REVIEW.md), with further simplification if one line fails to close. Lane 75 turns, 4,153,041 ms, $21.08 reported. Referee 7,480,913 tokens. |
| X171 | public statements of smooth pressure rigidity | worktree, Astra xhigh, 12-15, 2 GB raised to 4 GB | 2026-12-13 23:39, 4 h | ENDED. [41–44 and three witnesses faithful](../../swarm/X171/REVIEW.md). 15 files frozen, proofs open. Astra 10,613,576 tokens. Fable 5.2 xhigh 92 turns, 1,406,015 ms, $11.78 cumulative reported. |
| M190 | finite pressure identities and certificate performance | worktree, Opus xhigh, 12-15, 4 GB | 2026-12-14 00:20, 4 h | ENDED. [Guarded identities and replay](../../swarm/M190/result.md), no new placeholders. Physical derivation open. 432 turns, 7,847,645 ms, $28.07 cumulative reported. |
| M191 | angular determinant for continuation at zero pairing | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 00:50, 4 h | ENDED. [Factored proofs](../../swarm/M191/result.md). All six kernels passed four first-factor theorems. No new placeholders or gap. Lane 186 turns, 2,159,328 ms, $9.47 reported. |
| X172 | joint Boozer charts, angular action and defect | worktree, Astra xhigh, 8-11, 4 GB | 2026-12-14 01:29, 4 h | ENDED. [01–03 and three witnesses faithful](../../swarm/X172/REVIEW.md). Nine files frozen, proofs open. Astra 8,500,580 tokens. Fable 5.2 xhigh 80 turns, 1,282,248 ms, $12.22 cumulative reported. |
| M192 | proofs of the two explicit fillings | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 02:09, 5 h | ENDED. [Vacuum and varying-pressure witnesses proved](../../swarm/M192/result.md) with the three permitted axioms. [All six replays passed](../../swarm/M192/replay/verified.txt). Lane 75 turns, 2,085,509 ms, $10.17 reported. |
| X173 | closed curves, periodic moments and magnetic time | worktree, Astra xhigh, 4-7, 4 GB | 2026-12-14 02:18, 4 h | ENDED. [08, 10, 31 and witnesses faithful](../../swarm/X173/REVIEW.md). Nine files frozen. Astra 9,840,051 tokens. Fable 5.2 xhigh 79 turns, 1,201,230 ms, $10.80 cumulative reported. |
| M193 | optimize the largest guarded pressure identity | worktree, Opus xhigh, 12-15, 4 GB | 2026-12-14 02:36, 4 h | ENDED. [Smaller proof of the same guarded row N](../../swarm/M193/result.md), all six replays within 4 GiB address space. 225 turns, 4,497,242 ms, $14.71 reported. |
| X174 | the axis extension and singular Hessian ranks | worktree, Astra xhigh, 0-3, 4 GB | 2026-12-14 02:36, 4 h | ENDED. [04–07 and four witnesses faithful](../../swarm/X174/REVIEW.md). 15 files frozen. Astra 11,691,598 tokens. Fable 5.2 xhigh 132 turns, 2,170,799 ms, $19.59 cumulative reported. |
| M194 | the angular defect argument on a given action | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 02:47, 5 h | ENDED. [03 proved](../../swarm/M194/result.md), including zero speed. [All six replays passed](../../swarm/M194/evidence/replay.txt). 148 turns, 2,401,971 ms, $13.10 cumulative reported. |
| M195 | closed curves with constant Frenet data | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 02:55, 5 h | ENDED. [08 and witness proved](../../swarm/M195/result.md), [all six replays passed](../../swarm/M195/evidence/replay.txt). 59 turns, 1,155,737 ms, $5.35 reported. |
| M196 | joint Boozer charts and the primitive line | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 03:16, 5 h | ENDED. [Witness and reduction accepted](../../swarm/M196/REVIEW.md). 01 open on flow_smooth. 200 turns, 4,506,004 ms, $20.89 reported. Astra xhigh 1,042,728 tokens. |
| M197 | an exact eight-row determinant in Lean | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 03:30, 4 h | ENDED. [Eight-row determinant at one jet](../../swarm/M197/result.md) verified, [both replays passed](../../swarm/M197/replay/verified.txt). 360 turns, 5,812,211 ms, $20.03 reported. |
| X175 | the disk coordinates and pressure equations | worktree, Astra xhigh, 0-3, 4 GB | 2026-12-14 03:33, 5 h | ENDED. [17–19 and three witnesses faithful](../../swarm/X175/REVIEW.md). 17 files frozen. Astra 14,045,374 tokens. Fable 5.2 xhigh 129 turns, 2,659,828 ms, $24.16 cumulative reported. |
| M200 | faster certificates for all three reduced pressure rows | worktree, Opus xhigh, 12-15, 4 GB | 2026-12-14 03:52, 5 h | ENDED. [Three rows optimized](../../swarm/M200/result.md), six kernels passed combined export. All 898 statement dependencies matched. 220 turns, 4,865,692 ms, $15.44 reported. |
| M198 | smooth dependence of the flow on initial conditions | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 04:36, 5 h | ENDED. [Smooth flow theorem and 01 proved](../../swarm/M198/result.md). [All six replays passed](../../swarm/M198/evidence/replay.txt). 135 turns, 1,838,903 ms, $10.88 reported. |
| X176 | periodic moments and circularity at rank zero | worktree, Astra xhigh, 0-3, 4 GB | 2026-12-14 04:41, 5 h | ENDED. [09, 11 and their witnesses faithful](../../swarm/X176/REVIEW.md). Five files frozen. Astra 9,045,565 tokens. Fable 5.2 xhigh 126 turns, 2,071,867 ms, $15.67 cumulative reported. |
| M202 | the smooth angular action on a regular band | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 05:09, 5 h | ENDED. [Angular action 02 proved](../../swarm/M202/result.md) using 01. [All six replays passed](../../swarm/M202/evidence/replay.txt). 148 turns, 1,648,713 ms, $10.16 reported. |
| M199 | a force-free example with nonconstant multiplier | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 05:11, 5 h | ENDED. [Non-vacuum force-free witness proved](../../swarm/M199/result.md) with field scaled by 1/4. [All six replays passed](../../swarm/M199/evidence/replay.txt). 64 turns, 1,226,152 ms, $6.56 reported. |
| M201 | the algebraic model from smooth pressure profiles | worktree, Opus xhigh, 12-15, 4 GB | 2026-12-14 05:15, 5 h | ENDED. [Smooth model proved from data of 19](../../swarm/M201/result.md). Identification of four input rows open. 122 turns, 1,509,438 ms, $9.08 reported. |
| X177 | the rank-one disk and its two kernel orientations | worktree, Astra xhigh, 0-3, 4 GB | 2026-12-14 05:32, 5 h | ENDED. [12–16, witnesses and definitions faithful](../../swarm/X177/REVIEW.md). 16 files frozen. Astra 17,411,510 tokens. Fable 5.2 xhigh 149 turns, 2,187,861 ms, $20.52 cumulative reported. |
| M203 | strength and pairing near the axis | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 05:35, 5 h | ENDED. [04 proved by a shorter maximum principle and flow argument](../../swarm/M203/result.md). [All six replays passed](../../swarm/M203/evidence/replay.txt). 148 turns, 3,644,612 ms, $16.64 reported. |
| M204 | periodic moment rigidity | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 05:39, 5 h | ENDED. [Witness and constant case accepted](../../swarm/M204/REVIEW.md). Two mixed-arc lemmas open in 10. [All six witness replays passed](../../swarm/M204/evidence/replay.txt). 112 turns, 2,184,969 ms, $11.19 reported. Astra xhigh 1,316,569 tokens. |
| M205 | input polynomials of the pressure equations | worktree, Opus xhigh, 12-15, 4 GB | 2026-12-14 05:42, 5 h | ENDED. [Q₂, C₃₂ and Q₃ accepted](../../swarm/M205/REVIEW.md). C₄₃ open. 261 turns, 6,462,172 ms, $25.41 reported. Astra xhigh 3,583,775 tokens. |
| M207 | Taylor series of smooth pressure data | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 06:23, 5 h | ENDED. [Taylor library and transfer accepted](../../swarm/M207/REVIEW.md). One formal lemma needed for the alternative proof of 10. 125 turns, 1,900,274 ms, $11.36 reported. Astra xhigh 1,418,917 tokens. |
| X178 | the particular pressure branch | worktree, Astra xhigh, 0-3, 4 GB | 2026-12-14 06:39, 5 h | ENDED. [20–23, witnesses and definitions faithful](../../swarm/X178/REVIEW.md). 11 files frozen. Astra 15,414,992 tokens. Fable 5.2 xhigh 123 turns, 2,324,996 ms, $20.77 cumulative reported. |
| M208 | extension of the action across the axis | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 06:40, 5 h | ENDED. [05 proved](../../swarm/M208/result.md). [All six replays passed](../../swarm/M208/evidence/replay.txt). 305 turns, 7,906,434 ms, $33.34 reported. |
| M206 | the action, defect and strength witnesses | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 07:03, 5 h | ENDED. [Witnesses 02–04 proved](../../swarm/M206/result.md). [All six replays passed](../../swarm/M206/evidence/replay.txt). 140 turns, 1,619,802 ms, $10.45 reported. |
| M212 | periodic rigidity through formal mixed arcs | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 07:33, 5 h | ENDED. [Reduction of 10 accepted](../../swarm/M212/REVIEW.md). Four open lemmas. Opus 240 turns, 6,820,952 ms, $31.94 reported. Astra xhigh 2,818,964 tokens. |
| M209 | time and memory of degree-three input checks | worktree, Opus xhigh, 2-3, 5 GB | 2026-12-14 07:45, 5 h | ENDED. [Degree-three benchmarks](../../swarm/M209/result.md) and helper integrated. [Measurements](formalization/benchmarks.md). Opus 285 turns, 6,129,320 ms, $24.13 reported. |
| X179 | the active clock and cubic transport | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-14 07:46, 5 h | ENDED. [24–26 and witnesses faithful](../../swarm/X179/REVIEW.md). Seven files frozen. Astra 13,572,592 tokens. Fable 5.2 xhigh 88 turns, 2,513,054 ms, $15.61 cumulative reported. |
| M213 | the quartic input for C₄₃ | worktree, Opus xhigh, 12-13, 4 GB | 2026-12-14 07:46, 5 h | ENDED. [Last quartic input proved](../../swarm/M213/result.md). [Cluster check](cluster_out/M213_full_check/full_check_33064148.txt) and workstation check passed. Opus 373 turns, 6,763,370 ms, $27.67 cumulative reported. |
| M210 | analyticity in magnetic time | worktree, Opus xhigh, 14-15, 4 GB | 2026-12-14 07:47, 5 h | ENDED. [31 proved](../../swarm/M210/result.md). [All six replays passed](../../swarm/M210/evidence/replay.txt). Opus 357 turns, 7,846,536 ms, $31.76 reported. |
| X180 | the independent clock | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-14 09:07, 5 h | ENDED. [27–28 and witnesses faithful](../../swarm/X180/REVIEW.md). Five files frozen. Astra 11,506,376 tokens. Fable 5.2 xhigh 106 turns, 2,002,229 ms, $17.06 cumulative reported. |
| M211 | the transverse Hessian ranks | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 09:10, 5 h | ENDED. [06 proved](../../swarm/M211/result.md). [All six replays passed](../../swarm/M211/evidence/replay.txt). Opus 208 turns, 5,112,596 ms, $23.05 reported. |
| M215 | defect estimates at a singular axis | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 09:48, 5 h | ENDED. [07 proved](../../swarm/M215/result.md). [All six replays passed](../../swarm/M215/evidence/replay.txt). Opus 158 turns, 5,092,800 ms, $16.72 reported. |
| X181 | the definite branch and its circular axis | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-14 09:59, 5 h | ENDED. [29–30 and witnesses faithful](../../swarm/X181/REVIEW.md). Five files frozen. Astra 15,191,085 tokens. Fable 5.2 xhigh 151 turns, 1,813,444 ms, $17.13 cumulative reported. |
| M220 | reducing the cost of the quartic proofs | worktree, Opus xhigh, 12-13, 5 GB | 2026-12-14 10:03, 5 h | ENDED. [Smaller quartic checks integrated](../../swarm/M220/result.md). Largest process 27.88 to 4.67 GiB. Opus 669 turns, 7,102,302 ms, $42.29 reported. |
| M218 | extension of the valuation at infinity | worktree, Opus xhigh, 14-15, 4 GB | 2026-12-14 10:14, 5 h | ENDED. [Pole existence proved](../../swarm/M218/result.md). Opus 117 turns, 3,108,539 ms, $10.95 reported. |
| M214 | examples for the action and the two singular ranks | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 10:45, 5 h | ENDED. [05 witness accepted and 06–07 reduced](../../swarm/M214/REVIEW.md). [All six replays of 05 passed](../../swarm/M214/evidence/replay.txt). Four geometry lemmas remain. Opus 181 turns, 4,677,163 ms, $15.44 reported. Astra 1,194,298 tokens. |
| M216 | physical moments at rank zero | worktree, Opus xhigh, 2-3, 4 GB | 2026-12-14 10:58, 5 h | ENDED. [Reduction of 09 accepted](../../swarm/M216/REVIEW.md). Four open lemmas. Opus 312 turns, 6,333,124 ms, $26.29 reported. Astra review 2,069,529 tokens. |
| M217 | assembling circularity at rank zero | worktree, Opus xhigh, 14-15, 4 GB | 2026-12-14 11:07, 5 h | ENDED. [11 assembled from 08–10](../../swarm/M217/result.md). 09–10 open. Witness proved. [All six witness replays passed](../../swarm/M217/evidence/replay.txt). Opus 94 turns, 1,610,243 ms, $5.51 reported. |
| X182 | resonant bands and continuation at nonzero pairing | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-14 11:09, 5 h | ENDED. [32–33 frozen](../../swarm/X182/REVIEW.md). Both witnesses proved. [All six witness replays passed](../../swarm/X182/evidence/replay.txt). Astra 16,588,736 tokens. Fable 5.2 xhigh 82 turns, 1,453,911 ms, $11.72 reported. |
| M219 | coefficient equations for periodic rigidity | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 11:20, 5 h | ENDED. [Three coefficient claims proved](../../swarm/M219/result.md). Opus 156 turns, 2,446,534 ms, $11.85 reported. |
| M221 | the local power rule over a finite function field | worktree, Opus xhigh, 14-15, 4 GB | 2026-12-14 11:37, 5 h | ENDED. [Local power rule proved](../../swarm/M221/result.md). Opus 72 turns, 1,984,644 ms, $7.75 reported. |
| X186 | Angular rigidity with arbitrary isodynamic levels | repository, Astra xhigh, 0-1, 2 GB, cluster | 2026-12-14 12:00, 5 h | ENDED. [Both versions accepted](../../swarm/X186/REVIEW.md). Arbitrary sets of constant profiles, even with separately chosen phases. Astra xhigh 4,519,072 tokens, referee 6,032,256. |
| M222 | the differential order at infinity in three parameters | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 12:03, 5 h | ENDED. [Differential order proved](../../swarm/M222/result.md). Opus 144 turns, 2,995,888 ms, $13.97 reported. |
| X183 | zero pairing and propagation of one rotation | worktree, Astra xhigh, 8-11, 4 GB | 2026-12-14 12:11, 5 h | ENDED. [34–35 frozen](../../swarm/X183/REVIEW.md). Both witnesses proved. [All six witness replays passed](../../swarm/X183/evidence/replay.txt). Astra 8,123,958 tokens. Fable 5.2 xhigh 90 turns, 1,101,794 ms, $10.66 cumulative. |
| M225 | the strength and area disk at rank one | worktree, Opus xhigh, 14-15, 4 GB | 2026-12-14 12:13, 5 h | ENDED. [Reduction of 12 accepted](../../swarm/M225/REVIEW.md). Four physical lemmas open. Opus 244 turns, 6,448,860 ms, $21.78 cumulative. Astra review 3,111,274 tokens. |
| M227 | algebraic dependence of shear and curvature | worktree, Opus xhigh, 12-13, 5 GB | 2026-12-14 12:26, 5 h | ENDED. [Repair and reduction of 10 accepted](../../swarm/M227/REVIEW.md). Coefficient construction open. Opus 228 turns, 6,106,721 ms, $23.69 cumulative. First Astra review 2,699,995 tokens. Second Astra review 2,458,073 tokens. |
| M228 | geometry of the rank one witnesses | worktree, Opus xhigh, 0-1, 4 GB | 2026-12-14 12:37, 5 h | ENDED. [06 and 07 witnesses proved](../../swarm/M228/result.md). [All six witness replays passed](../../swarm/M228/evidence/replay.txt). Opus 147 turns, 3,011,519 ms, $10.98 reported. |
| M224 | the signed examples for rank zero | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 12:41, 5 h | ENDED. [09 witness reduction accepted](../../swarm/M224/REVIEW.md). Meridian label open. Opus 285 turns, 5,980,432 ms, $26.54 reported. Astra review 2,238,246 tokens. |
| X184 | formal rotation and the two binormal tests | worktree, Astra xhigh, 2-3, 4 GB | 2026-12-14 12:53, 5 h | ENDED. [36–38 frozen](../../swarm/X184/REVIEW.md). All three witnesses proved with M228. [All six witness replays passed](../../swarm/M223/evidence/replay.txt). Astra 19,250,451 tokens. Fable 5.2 xhigh 137 turns, 1,676,574 ms, $17.44 cumulative. |
| M226 | assembling circularity at rank one | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 12:54, 5 h | ENDED. [16 derived from 08 and open 12–15](../../swarm/M226/result.md). Opus 97 turns, 1,741,825 ms, $4.61 reported. |
| M229 | the bracket in the zero Hessian moment equations | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 13:25, 5 h | ENDED. [Bracket in 09 proved](../../swarm/M229/result.md). Opus 97 turns, 2,114,710 ms, $6.64 reported. |
| M223 | the shear flow examples for magnetic time analyticity | worktree, Opus xhigh, 0-1, 4 GB | 2026-12-14 13:28, 5 h | ENDED. [Witness 31 proved](../../swarm/M223/result.md). [Six kernels accepted all four witnesses in 31 and 36–38](../../swarm/M223/evidence/replay.txt). Opus 42 turns, 1,583,323 ms, $2.07 reported. |
| M231 | the transverse kernel in the rank one disk | worktree, Opus xhigh, 0-1, 4 GB | 2026-12-14 13:57, 5 h | ENDED. [Periodic part of 13 proved](../../swarm/M231/REVIEW.md). Two local lemmas open. Opus 105 turns, 2,326,965 ms, $9.93 reported. Astra review 2,864,947 tokens. |
| M232 | local rigidity for a mixed cubic | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 14:02, 5 h | ENDED. [Reduction of 14 accepted](../../swarm/M232/REVIEW.md). Five local lemmas open. New draft data row. Opus 234 turns, 6,093,510 ms, $22.91 reported. Astra review 4,575,640 tokens. |
| X185 | the zero Hessian rotation and the circular core theorem | worktree, Astra xhigh, 2-3, 4 GB | 2026-12-14 14:09, 5 h | ENDED. [39–40 frozen](../../swarm/X185/REVIEW.md). Two witnesses proved. [Both witnesses passed all six kernels](../../swarm/X185/evidence/replay.txt). Quartic one depends on the 09 witness. Astra 13,841,504 tokens. Fable 5.2 xhigh 142 turns, 2,273,172 ms, $18.02 cumulative. |
| M233 | the binormal slice without the mixed cubic | worktree, Opus xhigh, 14-15, 4 GB | 2026-12-14 14:13, 5 h | ENDED. [Reduction of 15 accepted, three open lemmas](../../swarm/M233/REVIEW.md). Opus 273 turns, 6,866,714 ms, $21.91 reported. Astra xhigh 9,258,200 tokens. |
| M235 | propagation of rotation on the regular interval | worktree, Opus xhigh, 12-13, 4 GB | 2026-12-14 14:24, 5 h | ENDED. [35 derived from 33 and 34](../../swarm/M235/result.md). Opus 56 turns, 2,083,486 ms, $3.98 reported. |
| M230 | the trace identity on the magnetic axis | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 14:29, 5 h | ENDED. [Trace identity in 09 proved](../../swarm/M230/result.md). Opus 123 turns, 3,444,783 ms, $13.28 reported. |
| M234 | coefficient construction at a place over infinity | worktree, Opus xhigh, 0-1, 4 GB | 2026-12-14 14:49, 5 h | ENDED. [10 proved](../../swarm/M234/result.md). [All six replays passed](../../swarm/M234/evidence/replay.txt). Opus 225 turns, 4,053,787 ms, $15.94 reported. |
| M236 | the meridian equation for the signed example | worktree, Opus xhigh, 12-13, 4 GB | 2026-12-14 15:01, 5 h | ENDED. [Meridian label and witness for 09 proved](../../swarm/M236/result.md). [Six replays passed for 09 and 39 quartic](../../swarm/M236/evidence/replay.txt). Opus 195 turns, 6,373,487 ms, $17.34 reported. |
| M238 | the preferred marking and helicity | worktree, Opus xhigh, 2-3, 4 GB | 2026-12-14 15:06, 5 h | ENDED. [42 reduced to the planar meridian](../../swarm/M238/REVIEW.md). Opus 207 turns, 5,649,281 ms, $14.19 reported. Astra xhigh 2,214,174 tokens. |
| M237 | the assembly of angular rigidity | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 15:28, 5 h | ENDED. [41 assembled with open inputs](../../swarm/M237/result.md). Opus 61 turns, 1,336,980 ms, $3.69 reported. |
| M239 | the force-free multiplier and joint conclusion | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 15:52, 5 h | ENDED. [43 from 41 and 44 from 41–43](../../swarm/M239/result.md). Opus 73 turns, 2,537,077 ms, $5.90 reported. |
| M240 | the resonant band in 32 | worktree, Opus xhigh, 4-7, 4 GB | 2026-12-14 15:58, 5 h | ENDED. [32 reduced to frenet_moment](../../swarm/M240/REVIEW.md). Opus 219 turns, 5,243,557 ms, $19.24 reported. Astra xhigh on 4–5, 2,587,983 tokens. |
| M241 | rotation near a circular magnetic axis | worktree, Opus xhigh, 0-1, 4 GB | 2026-12-14 16:00, 5 h | ENDED. [40 from 06, 08, 32, 33 and 36–39](../../swarm/M241/result.md). Opus 70 turns, 2,913,849 ms, $5.48 reported. |
| M242 | the quartic terms of the moment equations | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 16:37, 5 h | ENDED. [Both quartic forcing identities for 09](../../swarm/M242/result.md). Opus 113 turns, 1,906,352 ms, $10.16 reported. |
| M243 | the geometric terms of the moment equations | worktree, Opus xhigh, 14-15, 4 GB | 2026-12-14 16:39, 5 h | ENDED. [Both transverse identities for 09 proved](../../swarm/M243/result.md). Opus 154 turns, 3,027,894 ms, $13.86 reported. |
| M244 | the physical tilt equation of 12 | worktree, Opus xhigh, 12-13, 4 GB | 2026-12-14 16:49, 5 h | ENDED. [Tilt equation in both orientations proved](../../swarm/M244/result.md). Opus 108 turns, 2,286,988 ms, $9.93 reported. |
| M245 | the low degree identities for 14 | worktree, Opus xhigh, 0-1, 4 GB | 2026-12-14 16:50, 5 h | ENDED. [Two low degree identities proved in 14](../../swarm/M245/result.md). Opus 304 turns, 9,059,265 ms, $24.05 reported. |
| M246 | the definite Boozer disk | worktree, Opus xhigh, 2-3, 4 GB | 2026-12-14 16:51, 5 h | ENDED. [17 reduced to the local chart](../../swarm/M246/REVIEW.md). Opus 215 turns, 6,567,802 ms, $19.97 reported. Astra review 1,887,934 tokens. |
| M247 | variation identities for 37–39 | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 17:11, 5 h | ENDED. [All six shared variation identities proved](../../swarm/M247/result.md). Opus 239 turns, 3,997,078 ms, $17.62 reported. |
| M248 | planar winding for 42 | worktree, Opus xhigh, 14-15, 4 GB | 2026-12-14 17:32, 5 h | ENDED. [42 proved via a winding-one meridian](../../swarm/M248/result.md). [All six replays passed](../../swarm/M248/evidence/replay.txt). Opus 50 turns, 2,090,681 ms, $6.83 reported. |
| M251 | the last two moment equations in 09 | worktree, Opus xhigh, 4-5, 4 GB | 2026-12-14 17:46, 5 h | ENDED. [09 and 11 proved](../../swarm/M251/result.md). [All six replays passed](../../swarm/M251/evidence/replay.txt). Opus 45 turns, 593,618 ms, $2.24 reported. |
| M249 | continuation at nonzero pairing | worktree, Opus xhigh, 6-7, 4 GB | 2026-12-14 17:48, 5 h | ENDED. [33 reduced to a Carleman lemma and 32](../../swarm/M249/REVIEW.md). Opus 161 turns, 3,908,173 ms, $17.25 reported. Astra review 1,847,321 tokens. |
| M250 | continuation at zero pairing | worktree, Opus xhigh, 4-5, 4 GB | 2026-12-14 17:58, 5 h | ENDED. [34 reduced to two mode estimates](../../swarm/M250/REVIEW.md). Opus 315 turns, 6,418,775 ms, $27.10 reported. Astra review 3,767,984 tokens. |
| M252 | the Frenet moment on a resonant band | worktree, Opus xhigh, 14-15, 4 GB | 2026-12-14 18:09, 5 h | ENDED. [32 reduced to two jet identities](../../swarm/M252/REVIEW.md). Opus 80 turns, 2,684,336 ms, $8.16 reported. Astra review 2,252,388 tokens. |
| M253 | higher order reconstruction in 12 | worktree, Opus xhigh, 8-11, 4 GB | 2026-12-14 18:19, 5 h | ENDED. [Reconstruction reduced to jet_velocity](../../swarm/M253/REVIEW.md). Opus 242 turns, 5,134,587 ms, $24.42 reported. Astra review 3,718,391 tokens. |
| M254 | radial transport for the definite disk | worktree, Opus xhigh, 2-3, 4 GB | 2026-12-14 18:48, 5 h | ENDED. Interrupted for the model change. [Continued in X191](../../swarm/X191/BRIEF.md). Opus 126 turns, 3,309,116 ms, $14.28 reported. |
| M255 | rotation from the binormal trace | worktree, Opus xhigh, 6-7, 4 GB | 2026-12-14 19:00, 5 h | ENDED. Interrupted for the model change. [Continued in X192](../../swarm/X192/BRIEF.md). Opus 111 turns, 2,625,913 ms, $11.74 reported. |
| M256 | rotation with the binormal in the kernel | worktree, Opus xhigh, 14-15, 4 GB | 2026-12-14 19:02, 5 h | ENDED. Interrupted for the model change. [Continued in X193](../../swarm/X193/BRIEF.md). Opus 170 turns, 2,530,679 ms, $13.27 reported. |
| M257 | formal rotation near a circular core | worktree, Opus xhigh, 0-1, 4 GB | 2026-12-14 19:23, 5 h | ENDED. Interrupted for the model change. [Continued in X194](../../swarm/X194/BRIEF.md). Opus 79 turns, 1,213,840 ms, $6.01 reported. |
| X191 | radial transport for the definite disk | worktree, Astra xhigh, 2-3, 4 GB | 2026-12-14 19:46, 4 h | ENDED. [18 proved](../../swarm/X191/result.md). [All six replays passed](../../swarm/X191/evidence/replay.txt). Astra 14,987,921 tokens. |
| X192 | rotation from the binormal trace | worktree, Astra xhigh, 6-7, 4 GB | 2026-12-14 19:46, 4 h | ENDED. [37 proved](../../swarm/X192/result.md). [All six kernels accepted 32, 36 and 37](../../swarm/X192/evidence/replay.txt). Astra 22,082,176 tokens. |
| X193 | rotation with the binormal in the kernel | worktree, Astra xhigh, 14-15, 4 GB | 2026-12-14 19:46, 4 h | ENDED. [38 proved](../../swarm/X193/result.md). [All six replays passed](../../swarm/X193/evidence/replay.txt). Astra 46,021,206 tokens. |
| X194 | formal rotation at the core | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-14 19:46, 4 h | ENDED. [36 proved even without speed density](../../swarm/X194/result.md). [Replay passed](../../swarm/X192/evidence/replay.txt). Astra 20,207,985 tokens. |
| X187 | the remaining Frenet identities | worktree, Astra xhigh, 4-5, 4 GB | 2026-12-14 19:54, 5 h | ENDED. [32 proved](../../swarm/X187/result.md). [Replay passed](../../swarm/X192/evidence/replay.txt). Astra 13,132,161 tokens. |
| X188 | the local chart near a definite axis | worktree, Astra xhigh, 8-11, 4 GB | 2026-12-14 19:55, 5 h | ENDED. [17 proved](../../swarm/X188/result.md). [Replay passed](../../swarm/X189/evidence/replay.txt). Astra 24,442,709 tokens. |
| X189 | local continuation at nonzero pairing | worktree, Astra xhigh, 2-3, 4 GB | 2026-12-14 20:36, 5 h | ENDED. [Local continuation in 33 proved](../../swarm/X189/result.md). [All six kernels accepted 17 and 33](../../swarm/X189/evidence/replay.txt). Astra 17,515,082 tokens. |
| X190 | fourth degree identities in the mixed case | worktree, Astra xhigh, 4-5, 4 GB | 2026-12-14 20:38, 5 h | ENDED. [Three identities in 14 and 15 proved](../../swarm/X190/result.md). Astra 29,907,813 tokens. |
| X195 | the velocity jet in the rank one disk | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-14 20:47, 5 h | ENDED. [Reconstruction in 12 proved](../../swarm/X195/result.md). Astra 9,400,557 tokens. |
| X196 | rotation when the primitive Hessian vanishes | worktree, Astra xhigh, 6-7, 4 GB | 2026-12-14 20:59, 5 h | ENDED. [39 reduced to two analytic lemmas](../../swarm/X196/REVIEW.md). Astra 179,753,727 tokens. Astra review 5,698,291 tokens. |
| X197 | meridional geometry at a zero pairing torus | worktree, Astra xhigh, 8-11, 4 GB | 2026-12-14 21:02, 5 h | ENDED. [Meridional inputs of 34 proved](../../swarm/X197/result.md). Astra 32,664,490 tokens. |
| X198 | the pressure row equations | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-14 21:11, 5 h | ENDED. [19 proved](../../swarm/X198/result.md). [All six replays passed](../../swarm/X198/evidence/replay.txt). Astra 30,846,808 tokens. |
| X199 | algebraicity with finite Fourier residual | worktree, Astra xhigh, 2-3, 4 GB | 2026-12-14 21:14, 5 h | ENDED. [20 reduced to four named lemmas](../../swarm/X199/REVIEW.md). Astra 221,392,106 tokens. Astra review 7,588,751 tokens. |
| X200 | places of moving algebraic pressure data | worktree, Astra xhigh, 14-15, 4 GB | 2026-12-14 21:42, 5 h | ENDED. [21 reduced to 13 named lemmas, zero norm proved](../../swarm/X200/REVIEW.md). Astra 190,067,527 tokens. Astra review 7,559,302 tokens. |
| X202 | physical rows of the rank one disk | worktree, Astra xhigh, 4-5, 4 GB | 2026-12-14 22:05, 5 h | ENDED. [Physical rows of 12 proved](../../swarm/X202/result.md). Astra 4,895,131 tokens. |
| X204 | the transverse kernel invariants | worktree, Astra xhigh, 8-11, 4 GB | 2026-12-14 22:08, 5 h | ENDED. [13 constant case proved, seven moving lemmas open](../../swarm/X204/REVIEW.md). Referee audit passed. Astra 119,844,617 tokens. Astra review 4,611,490 tokens. |
| X208 | the two moving conics at P5 | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-14 22:11, 5 h | ENDED. [22 deduced from 19–21 via a new invariant](../../swarm/X208/result.md). Astra 21,108,038 tokens. |
| X209 | quartic transport and rigidity at P6 | worktree, Astra xhigh, 4-5, 4 GB | 2026-12-14 22:19, 5 h | ENDED. [23 reduced to three finite calculations and earlier inputs](../../swarm/X209/REVIEW.md). Independent arithmetic passed. Astra 171,174,563 tokens. Astra review 5,664,813 tokens. |
| X210 | the clock and the curvature field | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-14 22:39, 5 h | ENDED. [All seven claims of 24 from 19](../../swarm/X210/result.md). Astra 123,045,209 tokens. |
| X203 | the gauged disk in the rank one case | worktree, Astra xhigh, 6-7, 4 GB | 2026-12-15 01:47, 5 h | ENDED. [12 proved with the full leaves](../../swarm/X203/result.md). Astra 29,145,462 tokens. |
| X201 | formal moving arcs in the mixed case | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-15 02:03, 5 h | ENDED. [14 proved](../../swarm/X201/result.md). Astra 137,122,613 tokens. |
| X206 | fixed nonzero modes at zero pairing | worktree, Astra xhigh, 14-15, 4 GB | 2026-12-15 02:35, 5 h | ENDED. [Fixed modes of 34 proved](../../swarm/X206/result.md). Astra 26,653,983 tokens. |
| X216 | the critical mode estimate at a zero Hessian core | worktree, Astra xhigh, 6-7, 4 GB | 2026-12-15 02:59, 5 h | ENDED. [Critical mode estimate proved](../../swarm/X216/result.md). Astra 114,162,425 tokens. |
| X205 | binormal slice rigidity | worktree, Astra xhigh, 2-3, 4 GB | 2026-12-15 03:04, 5 h | ENDED. [Both local steps of 15 proved](../../swarm/X205/result.md). Astra 48,207,061 tokens. |
| X213 | dimension with an independent clock | worktree, Astra xhigh, 14-15, 4 GB | 2026-12-15 03:24, 5 h | ENDED. [27 reduction accepted](../../swarm/X213/REVIEW.md). Three calculations open. Astra 155,862,523 tokens. Referee 5,051,280 tokens. |
| X211 | excluding curvature algebraic over the clock | worktree, Astra xhigh, 8-11, 4 GB | 2026-12-15 03:42, 5 h | ENDED. [Reduction accepted](../../swarm/X211/REVIEW.md). 24 lemmas open in 25. Astra 192,155,729 tokens. Referee 6,982,110 tokens. |
| X207 | the high mode bound for propagation across zero pairing | worktree, Astra xhigh, 4-5, 4 GB | 2026-12-15 03:54, 5 h | ENDED. [High modes and proofs of 34–35](../../swarm/X207/result.md). Astra 65,494,170 tokens. |
| X230 | audit costs of the pressure proof certificates | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-15 04:26, 5 h | ENDED. [Cache equivalence accepted](../../swarm/X230/REVIEW.md). Cycle limitation in stock summaries. Astra 12,174,253 tokens. Referee 11,366,634 tokens. |
| X225 | the last three half-speed certificate proofs in 23 | worktree, Astra xhigh, 6-7, 5 GB | 2026-12-15 05:43, 5 h | ENDED. [Three half-speed checks accepted](../../swarm/X225/REVIEW.md). Astra 58,290,729 tokens. Referee 4,522,599 tokens. |
| X212 | the first cubic pair | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-15 06:05, 5 h | ENDED. [26 follows from 20 and 25](../../swarm/X212/result.md). Astra 13,999,145 tokens. |
| X223 | the boundary curve for transcendental norm | worktree, Astra xhigh, 6-7, 5 GB | 2026-12-15 06:12, 5 h | ENDED. [Boundary reduction accepted](../../swarm/X223/REVIEW.md). 17 open lemmas. Astra 184,582,854 tokens. Referee 4,541,712 tokens. |
| X235 | full axiom dependencies of all pressure proofs | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-15 06:44, 5 h | ENDED. [All 88 classifications accepted](../../swarm/X235/REVIEW.md). Astra 11,036,948 tokens. Referee 5,570,352 tokens. |
| X226 | algebraicity in the transverse kernel case | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-15 07:04, 5 h | ENDED. [Tilt and norm reduction accepted](../../swarm/X226/REVIEW.md). Six norm tasks open. Astra 193,626,431 tokens. Referee 9,589,910 tokens. |
| X217 | pressure elimination at a zero Hessian core | worktree, Astra xhigh, 14-15, 5 GB | 2026-12-15 08:14, 5 h | ENDED. [Pressure elimination, 39 and 40 proved](../../swarm/X217/result.md). Astra 88,020,216 tokens. |
| X231 | the vertical and radial rank one examples | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-15 08:32, 5 h | ENDED. [Witness 12 proved](../../swarm/X231/result.md). Astra 22,590,008 tokens. |
| X222 | signed limits on the pressure conic | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-15 08:34, 5 h | ENDED. [Signed limits proved](../../swarm/X222/result.md). Astra 62,804,741 tokens. |
| X227 | end behavior for a moving transverse kernel | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-15 08:35, 5 h | ENDED. [Five end tests proved](../../swarm/X227/result.md). Astra 142,407,225 tokens. |
| X215 | level six rigidity and a definite axis | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-15 09:17, 5 h | ENDED. [29 and 30 follow from other companions](../../swarm/X215/result.md). Astra 13,969,209 tokens. |
| X214 | four equations with an independent clock | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-15 10:22, 5 h | ENDED. [Ordinary case accepted](../../swarm/X214/REVIEW_1.md), [source fix checked](../../swarm/X214/result.md). Five slow comparisons open. Astra 199,565,040 tokens. Referee 6,640,200 tokens. |
| X237 | the compact velocity identities at the isotropic boundary | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-15 10:38, 5 h | ENDED. [Compact velocities proved](../../swarm/X237/result.md). Astra 10,875,346 tokens. |
| X241 | logarithmic balances at curvature poles | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-15 10:56, 5 h | ENDED. [Three-fifths accepted](../../swarm/X241/REVIEW_1.md), [import fixed](../../swarm/X241/result.md). Nine tests open. Astra 169,246,150 tokens. Referee 11,141,424 tokens. |
| X219 | signed limits at zero curvature | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-15 11:14, 5 h | ENDED. [Both signed zero-curvature roots proved](../../swarm/X219/result.md). Astra 62,418,911 tokens. |
| X232 | the mixed equilibrium at the quartic threshold | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-15 11:24, 5 h | ENDED. [Witness 14 proved](../../swarm/X232/result.md). Astra 28,471,750 tokens. |
| X233 | both signs of the definite primitive | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-15 12:42, 5 h | ENDED. [Witness 17 proved](../../swarm/X233/result.md). Astra 8,195,455 tokens. |
| X249 | reflected rank one examples and scaling | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-15 12:52, 5 h | ENDED. [Witness 16 and the signed disk controls proved](../../swarm/X249/result.md). Astra 12,310,719 tokens. |
| X244 | order two and slow variations on the clock curve | worktree, Astra xhigh, 6-7, 5 GB | 2026-12-15 13:01, 5 h | ENDED. [Order two and slow variations proved](../../swarm/X244/result.md). Astra 35,597,841 tokens. |
| X248 | the radial disk and local travelling wave | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-15 13:11, 5 h | ENDED. [Witness 15 proved](../../swarm/X248/result.md). Astra 11,106,857 tokens. |
| X247 | the vertical control and moving transverse arc | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-15 13:23, 5 h | ENDED. [Witness 13 proved](../../swarm/X247/result.md). Astra 9,403,261 tokens. |
| X250 | mathematical simplifications in the pressure proof | worktree, Astra xhigh, 8-11, 4 GB | 2026-12-15 13:26, 5 h | ENDED. [Five local arguments accepted with scope conditions](../../swarm/X250/REVIEW.md). Astra 29,786,859 tokens. Referee 11,685,565 tokens. |
| X239 | the geometric classification of projective directions | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-15 13:29, 5 h | ENDED. [Geometry accepted modulo the finite span](../../swarm/X239/REVIEW.md). Astra 15,763,746 tokens. Referee 2,067,801 tokens. |
| X251 | the weighted section for three projective arguments | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-15 13:37, 5 h | ENDED. [Direct weighted section accepted](../../swarm/X251/REVIEW.md). Astra 33,263,241 tokens. Referee 2,885,480 tokens. |
| X252 | publication choices for generated algebra | repository, Astra xhigh, 6-7, 3 GB | 2026-12-15 14:25, 1 h | ENDED. [Review](../../swarm/X252/result.md) and [calculation index](../../lean-pressure/CALCULATIONS.md). Direct Astra follow-up on 2–3. |
| X224 | the shorter fast point argument in 20 | worktree, Astra xhigh, 8-11, 5 GB | 2026-12-15 14:36, 5 h | ENDED. [Angular exclusion proved](../../swarm/X224/result.md). Seventeen inherited lemmas in 20. Astra 74,580,318 tokens. |
| X240 | matched timings for the generated pressure checks | worktree, Astra xhigh, 12-13, 4 GB | 2026-12-15 14:37, 5 h | ENDED. [100 comparisons accepted](../../swarm/X240/REVIEW.md). Keep the endpoints, check the transfer directly. Astra 49,943,461 tokens. Referee 5,650,109 tokens. |
| X234 | pressure disk examples for 18 and 19 | worktree, Astra xhigh, 12-13, 5 GB | 2026-12-15 14:51, 5 h | ENDED. [Both disk witnesses proved](../../swarm/X234/result.md). Astra 6,145,177 tokens. |
| X253 | the meridian via the joint atlas in 42 | worktree, Astra xhigh, 8-11, 5 GB | 2026-12-15 14:56, 5 h | ENDED. [Meridian transport via 01 proved](../../swarm/X253/result.md) in 42. Astra 10,285,588 tokens. |
| X238 | the remaining ideal memberships in 27 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-15 15:15, 5 h | ENDED. [Both ideal memberships and the fixed section proved](../../swarm/X238/result.md). [Joint check closes 27](cluster_out/X238_joint/joint_33299413.txt). Astra 32,128,377 tokens. |
| X218 | the unrestricted pressure residual in 21 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-15 15:23, 5 h | ENDED. [Unrestricted N projection and shared residual proved](../../swarm/X218/result.md). Astra 20,543,947 tokens. |
| X242 | mixed pole comparisons on the clock curve | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 11:13, 5 h | ENDED. [Mixed comparisons accepted modulo four finite tests](../../swarm/X242/REVIEW.md). Astra 47,091,625 tokens. Referee 10,677,699 tokens. |
| X220 | bounded tilt and spin corrections for 21 | worktree, Astra xhigh, 8-11, 5 GB | 2026-12-16 11:19, 5 h | ENDED. [Fast and spin corrections proved, all five roots checked](../../swarm/X220/result.md). Astra 62,389,245 tokens. |
| X243 | first branch and fractional lift on the clock curve | worktree, Astra xhigh, 6-7, 5 GB | 2026-12-16 11:25, 5 h | ENDED. [Three branch proofs and the shared expansion checked](../../swarm/X243/result.md). Astra 34,919,042 tokens. |
| X228 | two affine pole tests in 21 | worktree, Astra xhigh, 12-13, 5 GB | 2026-12-16 11:27, 5 h | ENDED. [Eight combined checks passed](cluster_out/X228_tilt2/tilt2_33312989.txt). [Both affine exclusions proved and stale limit removed](../../swarm/X228/result.md). Astra 26,362,063 tokens. |
| X256 | polar equations for the transverse kernel in 13 | worktree, Astra xhigh, 14-15, 5 GB | 2026-12-16 11:39, 5 h | ENDED. [Polar estimates proved](../../swarm/X256/result_1.md). [Only one end module still imports the norm proof](../../swarm/X256/result.md). All six checks passed in 33280268. Astra 12,114,625 tokens. |
| X221 | linear tilt at poles in 21 | worktree, Astra xhigh, 12-13, 5 GB | 2026-12-16 12:01, 5 h | ENDED. [Two linear tilt roots proved](../../swarm/X221/result.md). Astra 42,301,741 tokens. |
| X229 | pole classes and mixtures in 21 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-16 12:05, 5 h | ENDED. [All four pole tests and statement 21 passed the targeted audit](../../swarm/X229/result.md). Astra 127,357,865 tokens. |
| X257 | the shared unrestricted C42 row for 21 and 25 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-16 12:09, 5 h | PAUSED. 180 min left. [Check the six coefficients separately](../../swarm/X257/memory.md) in 33424527. Await the shared rows. |
| X255 | expansions at the two prescribed places in 28 | worktree, Astra xhigh, 6-7, 5 GB | 2026-12-16 12:37, 5 h | ENDED. [Joint import and expansion checked](../../swarm/X255/result.md). Five comparisons open. Astra 38,321,928 tokens. |
| X246 | the rational function obstructions in 25 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 13:04, 5 h | ENDED. [Both rational exclusions proved and all six outputs reproduced](../../swarm/X246/result.md). Astra 43,520,035 tokens. |
| X245 | the two harmonic filters in 25 | worktree, Astra xhigh, 6-7, 5 GB | 2026-12-16 13:17, 5 h | PAUSED. 222 min left. [Specialize before the free solve](../../swarm/X245/memory.md) in 33424579. Await X257. Preserve result_4.md. |
| X258 | the shared equations for four mixed pole tests in 25 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-16 13:29, 5 h | ENDED. [Projection accepted with two exclusions open](../../swarm/X258/REVIEW.md). Astra 22,008,728 tokens. Referee 4,372,894 tokens. |
| X259 | projective directions and the moving conic in 20 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-16 13:32, 5 h | ENDED. [Principal faces and the moving conic proved](../../swarm/X259/result.md). Astra 31,898,338 tokens. |
| X254 | moving the large checks for 23 to Data | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-16 13:41, 5 h | ENDED. Integration pending. [Production and adapted witness verified for 23. Use X254pair at 6a1dd4d](../../swarm/X254/result.md). Astra 63,932,617 tokens. |
| X262 | grouping pressure inputs by mathematical identity | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 14:14, 5 h | ENDED. Integration pending. [Regrouped inputs, 32 axiom reports and eleven replays passed](../../swarm/X262/result.md). Astra 21,658,599 tokens. |
| X261 | grouping the transverse calculations for 13 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 14:26, 5 h | PAUSED. 237 min left. [Six local elaboration budgets registered](../../swarm/X261/result.md). Pole 33394430 passed. Await 33398643 before checking all eight inputs. Preserve result_3.md. |
| X260 | support bounds in the slow branch of 28 | worktree, Astra xhigh, 4-5, 4 GB | 2026-12-16 14:47, 5 h | ENDED. [Support bounds proved for both places in both dimensions](../../swarm/X260/result.md). Astra 37,559,535 tokens. |
| X264 | quartic witnesses and the shared helix for 23, 26 and 29 | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-16 15:05, 5 h | ENDED. [Both quartic witnesses and projections to 22, 26 and 29 verified](../../swarm/X264/result.md). Astra 26,359,563 tokens. |
| X265 | the signed residual in 20 | worktree, Astra xhigh, 6-7, 5 GB | 2026-12-16 15:27, 5 h | ENDED. [Signed lift proved with exponent zero for both signs](../../swarm/X265/result.md). Astra 21,741,514 tokens. |
| X266 | the divergent integer tests in 25 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-16 15:34, 5 h | ENDED. [D1–D3 proved and bounded inputs checked](../../swarm/X266/result.md). Astra 36,663,976 tokens. |
| X263 | the mixed calculations in 14 | worktree, Astra xhigh, 8-11, 5 GB | 2026-12-16 16:00, 5 h | ENDED. Integration pending. [Full mixed disk check and 28 axiom checks for 14 and 15 passed](../../swarm/X263/result.md). Astra 59,043,405 tokens. Await X261 for 16. |
| X267 | projective curves for 13 | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-16 16:05, 5 h | ENDED. [Projective alternatives, the compact list and path classification proved](../../swarm/X267/result.md). Astra 10,164,193 tokens. |
| X268 | the two stationary tests in 20 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-16 16:13, 5 h | ENDED. [Both stationary tests proved](../../swarm/X268/result.md). Astra 24,368,147 tokens. |
| X269 | the two column tests in 28 | worktree, Astra xhigh, 0-1, 4 GB | 2026-12-16 16:23, 5 h | ENDED. [Both column projections proved](../../swarm/X269/result.md). Astra 29,727,531 tokens. |
| X272 | the normalized section through F in 13 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-16 16:38, 5 h | ENDED. Integration pending. [Center of 13 and the two secondary sites in 20 accepted](../../swarm/X272/REVIEW.md). Astra 151,010,423 tokens. Referee 6,816,631 tokens. |
| X273 | the two polynomial matrices in 25 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-16 17:09, 5 h | PAUSED. 167 min left. [One split at the parameter terms](../../swarm/X273/memory.md) in 33424951. Keep 33403879. Preserve result_7.md. |
| X274 | the two Sylvester tests in 25 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-16 18:11, 5 h | REVIEWING. [Both profiles and their applications passed](../../swarm/X274/result.md). Joint review with X273. Astra xhigh since 11:25. |
| X271 | the mixed and axial products for 20 and 13 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 18:50, 5 h | ENDED. Integration pending. [Both products and reuse in X309 accepted](../../swarm/X271/REVIEW.md). Astra 51,715,961 tokens. Referee 4,092,681 tokens. |
| X276 | the common signed N reduction for 13 and 20 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 19:33, 5 h | ENDED. [The common N comparison proved with factor 3/4 and both applications checked](../../swarm/X276/result.md). Astra 14,240,361 tokens. |
| X275 | the shared mixed matrices for 20 and 13 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-16 19:36, 5 h | ENDED. [Both mixed products proved and all four axiom checks passed](../../swarm/X275/result.md). Astra 10,294,768 tokens. |
| X280 | the signed weight-seven comparison in 13 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-16 19:47, 5 h | ENDED. Integration pending. [The signed seventh weight proved for both signs from the corrected V inputs](../../swarm/X280/result.md). Astra 23,161,730 tokens. |
| X281 | the common H1 projection for 13 and 20 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-16 19:49, 5 h | ENDED. Integration pending. [Both H1 projections and all seven axiom checks passed](../../swarm/X281/result.md). Astra 63,886,119 tokens. |
| X270 | the four bounded integer comparisons for 25 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 19:54, 5 h | PAUSED. 269 min left. [All four applications checked conditionally](../../swarm/X270/result.md). [Joint comparisons passed](cluster_out/X270_bounded/bounded_33346558.txt). Await X257. |
| X278 | the moving vertical exclusion in 20 and 13 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-16 20:17, 5 h | ENDED. [Both moving vertical tests proved and their ten axiom reports passed](../../swarm/X278/result.md). Astra 20,561,582 tokens. |
| X277 | the opposite-polarization comparison in 28 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 20:28, 5 h | ENDED. [Opposite polarization and the first pair proved](../../swarm/X277/result.md). Astra 10,597,653 tokens. |
| X279 | the two second-pair windows of 28 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-16 20:43, 5 h | ENDED. [Both square windows and statement 28 pass with X277](../../swarm/X279/result.md). Astra 18,406,741 tokens. |
| X282 | the two leading comparisons in 25 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-16 20:46, 5 h | ENDED. [Both leading comparisons proved with all guards retained](../../swarm/X282/REVIEW.md). Astra 26,880,461 tokens. Referee 671,898 tokens. |
| X283 | the exceptional phases in 25 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 21:14, 5 h | ENDED. [Both exceptional cases proved without first_zero and eight axiom checks passed](../../swarm/X283/result.md). Astra 40,525,634 tokens. |
| X284 | the isolated spin direction in 20 and 13 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-16 21:16, 5 h | ENDED. [Both isolated spin tests proved and the application in 13 checked](../../swarm/X284/result.md). Astra 37,721,596 tokens. |
| X285 | the pure beta direction in 20 and 13 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 22:32, 5 h | ENDED. [Both pure beta cases and the application in 13 verified](../../swarm/X285/result.md). Astra 23,131,570 tokens. |
| X286 | the secondary equilibria in 20 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 22:34, 5 h | ENDED. Integration pending. [Both secondary proofs and 13 axiom checks passed, with X272 inputs](../../swarm/X286/result.md). Astra 29,892,019 tokens. [Accepted with X272](../../swarm/X272/REVIEW.md). |
| X287 | the positive grading and projection in 13 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-16 22:36, 5 h | ENDED. [Positive grading and embedding proved given the center](../../swarm/X287/result.md). Astra 31,859,478 tokens. |
| X288 | the zero-velocity angular axis in 20 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 23:00, 5 h | ENDED. [Both zero-velocity angular cases proved in one second-order comparison](../../swarm/X288/result.md). Astra 29,370,644 tokens. |
| X292 | the finite isotropic directions in 20 and 13 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-16 23:25, 5 h | ENDED. Integration pending. [Both finite isotropic exclusions and the rigidity test accepted](../../swarm/X292/REVIEW.md). Astra 50,417,616 tokens. Referee 2,386,055 tokens. |
| X290 | ordinary units of curvature in 25 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 23:28, 5 h | ENDED. Integration pending. [Both unit tests in 25 proved for arbitrary ramification](../../swarm/X290/result.md). Astra 51,809,827 tokens. |
| X291 | ordinary poles of curvature in 25 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-16 23:30, 5 h | PAUSED. 173 min left. [Balanced row computation](../../swarm/X291/memory.md) in 33423701. Preserve result_5.md. |
| X289 | ordinary zeros of curvature in 25 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-17 04:14, 5 h | ENDED. Integration pending. [Both ordinary zero tests in 25 and all three root axiom checks passed](../../swarm/X289/result.md). Astra 77,936,758 tokens. |
| X295 | the moving conic with small p in 13 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-17 04:21, 5 h | ENDED. Integration pending. [Moving conic with small p proved in 13, four axiom tests passed](../../swarm/X295/result.md). Astra 20,470,057 tokens. |
| X293 | large tilt in 20 and 13 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-17 04:51, 5 h | ENDED. Integration pending. [Both conditional large tilt proofs accepted with five inputs](../../swarm/X293/REVIEW.md). Astra 55,292,025 tokens. Referee 3,485,869 tokens. |
| X294 | the fixed vertical direction in 20 and 13 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-17 04:53, 5 h | ENDED. Integration pending. [Both fixed vertical exclusions checked given the common X292 rigidity test](../../swarm/X294/result.md). Astra 21,858,054 tokens. |
| X304 | the two large tilt charts in 13 and 20 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-17 05:53, 5 h | ENDED. Integration pending. [Both charts for 13 and 20 proved and all five axiom checks passed](../../swarm/X304/result.md). Astra 46,522,281 tokens. [Accepted with X305 and X306](../../swarm/X305/REVIEW.md). |
| X305 | the formal series classification for the large tilt charts in 13 and 20 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-17 06:02, 5 h | ENDED. Integration pending. [Origin classification and all four inputs from X304–X306 accepted](../../swarm/X305/REVIEW.md). Astra 24,182,799 tokens. Referee 5,138,256 tokens. |
| X306 | the second large tilt equilibrium in 13 and 20 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-17 06:25, 5 h | ENDED. Integration pending. [Endpoint classification proved for both signs and exceptional profiles, including the constant arc](../../swarm/X306/result.md). Astra 13,200,930 tokens. [Accepted with X304 and X305](../../swarm/X305/REVIEW.md). |
| X296 | the quadratic example for 25, 28 and 29 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-17 06:33, 5 h | ENDED. Integration pending. [Witnesses 25, 28(b) and 29 verified by a single direct recurrence](../../swarm/X296/result.md). Astra 19,005,743 tokens. |
| X298 | the definite physical example for 30 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-17 06:35, 5 h | ENDED. Integration pending. [Witness 30 proved for both orientations and all constant pressures](../../swarm/X298/result.md). Astra 11,238,195 tokens. |
| X299 | the particular and cubic examples for 20 and 26 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-17 06:52, 5 h | PAUSED. 278 min left. [Both witnesses conditional on six rows](../../swarm/X299/result.md). After timeout, 33436240 checks both on the new imports. Preserve result_1.md. |
| X300 | the half-speed example for 21 and 22 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-17 06:55, 5 h | ENDED. Integration pending. [22 and 21(a) accepted including the contraction argument](../../swarm/X300/REVIEW.md). Astra 22,082,060 tokens. Referee 1,439,674 tokens. |
| X302 | the quadratic turning example for 24 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-17 07:05, 5 h | ENDED. Integration pending. [Witness 24 proved by specializing the three P4 jets, with nine axiom checks](../../swarm/X302/result.md). Astra 6,878,027 tokens. |
| X303 | the independent exponential example for 27 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-17 07:15, 5 h | ENDED. Integration pending. [Second example of 27 proved including both transcendence assertions](../../swarm/X303/result.md). Astra 4,694,819 tokens. |
| X301 | the constant transverse component example for 21 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-17 07:17, 5 h | ENDED. Integration pending. [Witness 21 proved with both examples using the verified contraction lemma](../../swarm/X301/result.md). Astra 16,380,761 tokens. |
| X297 | the two linear examples for 27 and 28 | worktree, Astra xhigh, 4-5, 5 GB | 2026-12-17 07:25, 5 h | ENDED. Integration pending. [Both witnesses 27 and 28 proved, eleven axiom checks passed](../../swarm/X297/result.md). Astra 8,730,282 tokens. |
| X307 | the exceptional directions in 13 and 20 | worktree, Astra xhigh, 0-1, 5 GB | 2026-12-17 08:33, 5 h | ENDED. Integration pending. [All four exceptional directions excluded and both large tilt applications proved, 19 axiom checks passed](../../swarm/X307/result.md). Astra 4,961,210 tokens. |
| X308 | memory assessment of the pole and quartic checks for 21 and 23 | worktree, Astra xhigh, 8-9, 5 GB | 2026-12-17 09:28, 5 h | PAUSED. 294 min left. [Balanced determinant check](../../swarm/X308/result.md) in 33424971. Schedule the two quartic checks sequentially. Preserve result_1.md. |
| X309 | reducing the memory of the isotropic check in 13 and 20 | worktree, Astra xhigh, 6-7, 5 GB | 2026-12-17 09:31, 5 h | ENDED. Integration pending. [Same isotropic test proved in 38 s, seven checks passed including a separate application for 20](../../swarm/X309/result.md). Astra 10,422,426 tokens. [Method accepted by X271’s referee](../../swarm/X271/REVIEW.md). |
