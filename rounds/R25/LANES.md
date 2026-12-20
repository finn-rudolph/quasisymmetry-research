Last updated 2026-12-19 09:46 by the orchestrator (swarm/ORCH/open_round.sh)

# Round 25: lanes

Last merge commit: `e5ac75e758397e31688307ea60056a9fea059914` (2026-12-19 09:42, "[ORCH] Merge the verified X261 join at 621db2e").

Status: opened 19 Dec 09:46 after round 24's close and the [completed pressure verification](../pressure-verification/LANES.md). Agreed with the user: [simplify the proof and formalization of the pressure theorem + formalize the extension of X186](aim.md).

## Open items carried over

- Cluster cleanup of the builds made redundant by the verified audit 33707756 ([working memory](../../swarm/ORCH/WORKING_MEM.md)).
- R24's analytic-field proposals below are outside this round's aim; keep them for a later round.

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, each removed when launched or dropped; kept clean
(`rules/ORCH.md`, A lane's life). Source in brackets.

### Proposals for this round's aim

- **New proofs of the costliest parts.** Independent Fable lanes, one per expensive branch the cost map names
  (ORCH and the user, 19 Dec).
- **Proof of `QS.Rigidity`.** Once its statement is frozen and the new structure is clear (ORCH and the user, 19 Dec).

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

### Smooth follow-up to X186

- **Start rotation from one isodynamic torus.** Check [the referee’s argument](../../swarm/X186/review/one_leaf.md) for an infinitely flat isodynamic torus of revolution in a QS collar. At finite transverse order it is open whether one such torus suffices. No such input is needed in a filling.

## Lanes

Next free IDs: M303 (Claude), X318 (Codex). Being briefed: M302 (closed-form smooth non-axisymmetric field QS on a shell, Fable xhigh, 12-13), M299 (rigid-ellipse stratum of P4, M277 review step 2, Fable xhigh, 4-5), M300 (periodic vacuum orbits by shooting in M126's chart, M277 review step 3, Fable xhigh, 14-15), M301 (selected tori in d26e56f8, M275 review step 2, Opus xhigh, 0-1). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| X312 | mathematical cost map of the pressure proof: case distinctions and calculations against principles, definitions and objects ([brief](../../swarm/X312/BRIEF.md)) | repository, Astra persistent, 8-11, 2 GB, cluster | 2026-12-19 11:02, 5 h | ENDED. [Map](../../swarm/X312/math_cost_map.md) and [result](../../swarm/X312/result.md); Astra [review](../../swarm/X312/REVIEW.md) ACCEPTED for the brief, new claims ACCEPTED with scope corrections, no graph retraction. Usage 146,408,941 tokens; referee 14,031,730. |
| M273 | cost map of the pressure proof: time, memory and conceptual weight per companion and calculation family ([brief](../../swarm/M273/BRIEF.md)) | repository, Opus xhigh, 0-3, 2 GB, cluster | 2026-12-19 09:56, 4 h | ENDED 12-20 03:45: measured cost map (kernel 62 %, typeclass inference 25 %; 13 is elaboration of generated terms); recommends dropping M273/giants. Two sessions, 57 min, 41.05 USD. [Referee](../../swarm/M273/REVIEW.md): accepted in outline as a guide to priorities; 9,483,328 tokens. |
| M274 | statement of `QS.Rigidity`, the X186 extension beside `QS.PressureRigidity` ([brief](../../swarm/M274/BRIEF.md)) | worktree, Fable 5.2 xhigh, 4-7, 3 GB | 2026-12-19 09:48, 4 h | ENDED. `QS.Rigidity`, its witness and definitions frozen with the user's go (19 Dec) and merged at `3e39862`; careful Astra [review](../../swarm/M274/REVIEW.md) FAITHFUL; local register, hash and forbidden-construct check passed (139 frozen); no cluster check needed (only new files). Proof open. Usage: 25.25 USD (resumed turn) + later turns; referee 3,401,994 tokens. |
| M275 | new objects or definitions from which the rigidity of quasisymmetric fillings follows geometrically, tested against the known results ([brief](../../swarm/M275/BRIEF.md)) | independent, Fable 5.2 xhigh, 4-7, 3 GB | 2026-12-19 15:08, 5 h | ENDED. [Result](../../swarm/M275/lane/result.md) collected; Astra [review](../../swarm/M275/REVIEW.md): ACCEPTED as structural results and negative tests, no proof of conclusions 1-2; its main message (every symmetry of the triple is Euclidean) rejected as stated; fact 71397e8e marked disputed (missing pairing guard). Usage 83.88 USD; referee 11,521,125 tokens. |
| X313 | the definite branch from 19 to 30 with level six used only on the conics that survive P5: route, coverage, pricing ([brief](../../swarm/X313/BRIEF.md)) | repository, Astra xhigh, 8-11, 2 GB, cluster | 2026-12-20 03:47, 5 h | ENDED 04:19 after 31 min: P5 first, then three local tests; no uncovered case of 29; 101 modules of 23 and 25 would leave the closure; 18,633,806 tokens. [Referee](../../swarm/X313/REVIEW.md): ACCEPTED for the mathematics of the local route; Lean changes accepted in outline; 9,765,319 tokens. |
| M276 | on a definite closed-line plateau, exclude the first and second transported pairs by a new argument, without 24–28 ([brief](../../swarm/M276/BRIEF.md)) | repository, Fable 5.2 xhigh, 12-15, 2 GB, cluster | 2026-12-20 03:52, 4 h | ENDED 06:33: neither pair proved; a scoped negative (identities tried, with controls), exact row facts, the null conic, circle waves without second-order lift (an obstruction to the wave, not the pair). 161 min, 56.27 USD. [Referee](../../swarm/M276/REVIEW.md) (Astra): keep both early exclusions; useful partial results; 11,221,395 tokens. |
| X314 | outside the aim (the user): in a real-analytic filling, do two QS tori of one helicity force a rotation commuting with B, or is there an example ([brief](../../swarm/X314/BRIEF.md)) | repository, Astra persistent, 4-7, 2 GB, cluster | 2026-12-20 04:23, 6 h | REVIEWING: ended 10:21 (358 min, 83,490,441 tokens); the unrestricted pair stays open, with restrictions (Q, H/P, N, moving fold) for review; Opus referee (cores 4-5). |
| X315 | build speed: where 13's typeclass time sits (`RawTangent`), then the definition/proof split so 20 stops waiting on 13's chain ([brief](../../swarm/X315/BRIEF.md)) | worktree, Astra xhigh, 0-3, 3 GB | 2026-12-20 04:31, 5 h | PAUSED 10:03 for X315/weights (SUB 33833117). Earlier: resumed 09:45 after bench, build and families (RawTangent 5,088 s to 114 s). |
| X316 | the bridge statements from the frozen companions to `QS.Rigidity` (careful; Opus careful reviewer) ([brief](../../swarm/X316/BRIEF.md)) | worktree, Astra xhigh, 12-15, 4 GB | 2026-12-20 06:53, 4 h | ENDED 07:10 (17 min, 13,289,435 tokens) with B1 FillingBand, B2 InnerVariation, B3 InnerFilling, B4 IsodynamicContinuation, B5 QuasisymmetricMarking and their witnesses proved, at ef144ed; Opus careful review 07:11–07:45 (9.69 USD): all ten FAITHFUL; frozen and merged at c6102f5. |
| M277 | classify all third-order (P4) quasisymmetric solutions with a closed axis: families, dimensions, closed members ([brief](../../swarm/M277/BRIEF.md)) | repository, Fable 5.2 xhigh, 8-9, 2 GB, cluster | 2026-12-20 06:57, 4 h | ENDED. [Review](../../swarm/M277/REVIEW.md) (Opus): complete classification not reached, one gap (*) (periodic P4 particular solutions with moving curvature are conics); vacuum conic exists and does not close (ACCEPTED, checked in M126's chart); Theorem F families ACCEPTED, completeness in outline; 22 closed conic members ACCEPTED incl. embedding and 5 unknots; Theorem D ACCEPTED; 85a384b9 (R4^hel) answered negatively; entries 7a-7c outside b29712d1's P4. |
| M279 | prototype of X313's shorter definite ending: the evaluator and the regular L test in Lean, measured against 23 and 25 ([brief](../../swarm/M279/BRIEF.md)) | worktree, Opus xhigh, 0-1, 3 GB | 2026-12-20 06:59, 4 h | PAUSED 08:45 (105 min, 31.68 USD): result final; cluster benches submitted 09:58 (33831723 bench, 33831724 bench-e; the user's go). |
| M280 | split the bridge B4 (continuation across surfaces of constant strength, `cb833b77`) into companions with Lean-ready proofs ([brief](../../swarm/M280/BRIEF.md)) | repository, Fable 5.2 xhigh, 2-3, 3 GB, cluster | 2026-12-20 07:21, 4 h | ENDED 08:29 (68 min, 32.36 USD). Opus referee 09:42–10:10 ([REVIEW](../../swarm/M280/REVIEW.md)): split, B4.1a–d, B4.2, B4.3, B4.4a, J1, **J2 (new shear route, no Cauchy–Kovalevskaya)**, C, E1b (given R), S.1–S.6, O.1, O.3, O.4, E2b §§2–5 ACCEPTED; B4.4b–c, G, E1a, E1c, S.7, E2a, Σ in outline; sizes CLAIM (29–52k lines). |
| M282 | proof of 45 `QS.Rigidity` (assembly, B6, union) and of B5 `QS.QuasisymmetricMarking` ([brief](../../swarm/M282/BRIEF.md)) | worktree, Opus xhigh, 12-13, 4 GB | 2026-12-20 07:49, 4 h | PAUSED 09:10 (79 min, 6.89 USD) for the cluster build M282/build (its REQ row is on branch M282). |
| M283 | proof of B1 `QS.FillingBand` ([brief](../../swarm/M283/BRIEF.md)) | worktree, Opus xhigh, 12-13, 4 GB | 2026-12-20 07:49, 4 h | ENDED 08:10 (18 min, 5.96 USD): B1 `QS.FillingBand` proved, standard axioms, no GAP; checked (cached build, axioms) and merged at aedcaee. |
| M284 | proof of B2 `QS.InnerVariation` ([brief](../../swarm/M284/BRIEF.md)) | worktree, Opus xhigh, 0-1, 4 GB | 2026-12-20 07:49, 4 h | ENDED 08:02 (10 min, 2.76 USD): B2 `QS.InnerVariation` proved, no GAP; checked (cached build, axioms) and merged at 4476d03. |
| M285 | proof of B3 `QS.InnerFilling` ([brief](../../swarm/M285/BRIEF.md)) | worktree, Opus xhigh, 0-1, 4 GB | 2026-12-20 09:40, 4 h | ENDED 10:02 (21 min, 6.39 USD): B3 `QS.InnerFilling` proved, including the new solid-torus argument, no GAP; checked (cached build with merged B1, standard axioms) and merged. |
| M281 | smooth equilibria QS on a shell that are practically useful (U1 one helicity on every torus, U2 no symmetry on any open part, U3 dp ≠ 0; the user's reading 07:58) ([brief](../../swarm/M281/BRIEF.md)) | repository, Opus xhigh, 14-15, 3 GB, cluster | 2026-12-20 09:38, 4 h | RUNNING. |
| X317 | Lean statements for the companions B4.1a–d, B4.2–B4.5 of the bridge B4 (careful; Opus careful reviewer) ([brief](../../swarm/X317/BRIEF.md)) | worktree, Astra xhigh, 2-3, 4 GB | 2026-12-20 09:54, 4 h | REVIEWING: ended 10:21 (25 min, 17,616,403 tokens) with 12 drafts (B4.1a–d, B4.2 assembly, B4.3, B4.4, B4.5, B4.4a, J1, J2, C), 12 witnesses; Opus careful review started 10:24 (cores 2-3). |
| M288 | the rows R.1–R.6 of B4.5 as Lean-ready identities with step lists, checked by a program ([brief](../../swarm/M288/BRIEF.md)) | repository, Fable 5.2 xhigh, 8-9, 3 GB, cluster | 2026-12-20 09:56, 4 h | RUNNING. |
| M286 | independent check of M280's shortcut for the shear input J2 of B4.5 (Lemma T, D4, Steps A–C, C′), and that B4 needs no Cauchy–Kovalevskaya ([brief](../../swarm/M286/BRIEF.md)) | repository, Opus xhigh, 4-5, 3 GB, cluster | 2026-12-20 09:57, 4 h | REVIEWING: ended 10:39 (2 sessions, 19.4 USD). J2 proof by M280 sound, no mathematical gap; Lean-ready version J2_leanready.md. Check run by the orchestrator: run 1 rc 3 (script bugs), run 2 rc 0, 82 OK ([j2_check_2.txt](../../swarm/M286/j2_check_2.txt)). Opus referee (cores 4-5). |
| M289 | the user's question: which magnetic shear ι′ is possible at a single exactly QS flux surface, analytic vs smooth (strict and one-sided) ([brief](../../swarm/M289/BRIEF.md)) | repository, Fable 5.2 xhigh, 10-11, 3 GB, cluster | 2026-12-20 10:01, 4 h | RUNNING. |
| M287 | M181's Proposition A at nonzero pairing as Lean-ready step lists against 34's route (the four tests of `Uniform.tests`) for the finite-order join B4.4 ([brief](../../swarm/M287/BRIEF.md)) | repository, Fable 5.2 xhigh, 6-7, 3 GB, cluster | 2026-12-20 10:03, 4 h | RUNNING. |
| M290 | OPEN_QUESTIONS Question 4 narrowed to sums: shared symmetry field (Killing lemma and classification), different symmetry fields in vacuum and linear Beltrami, a checked map of working operations ([brief](../../swarm/M290/BRIEF.md)) | repository, Opus max, 6-7, 3 GB, cluster | 2026-12-20 10:11, 4 h | RUNNING. |
| M291 | explicit constant in X166's fourth-order vacuum barrier E ≥ C₁a⁴ (cb049dac) and what it implies for stellarator design ([brief](../../swarm/M291/BRIEF.md)) | repository, Opus max, 12-13, 3 GB, cluster | 2026-12-20 10:36, 4 h | RUNNING. |
| M292 | structural lane: ideas and definitions that decide closure at the meeting points of Γ₀, Γ₁, Γ₃ (strict fourth-order jets), not by computation (the user) ([brief](../../swarm/M292/BRIEF.md)) | repository, Fable 5.2 xhigh, 10-11, 3 GB, cluster | 2026-12-20 10:41, 4 h | RUNNING. |
| M293 | hypothesis (K) of M278's Theorem 1 with shear (or its closed-axis form), or where it fails ([brief](../../swarm/M293/BRIEF.md)) | repository, Fable 5.2 xhigh, 12-13, 3 GB, cluster | 2026-12-20 10:33, 4 h | RUNNING. |
| M294 | jet version of "w₀ = 0 forces a circle" for strict fourth-order QS jets, and a second-engine check of M278's w₀ = 0 circle ([brief](../../swarm/M294/BRIEF.md)) | repository, Opus xhigh, 14-15, 3 GB, cluster | 2026-12-20 10:30, 4 h | RUNNING. |
| M295 | closed-form real-analytic field, exactly QS on a single torus, not symmetric ([brief](../../swarm/M295/BRIEF.md)) | repository, Fable 5.2 xhigh, 0-1, 3 GB, cluster | 2026-12-20 10:39, 4 h | RUNNING. |
| M296 | X312's priority 2: force the first-disk-metric invariants F, G constant on a period by a transport, sign or monotonicity identity, V first (13), then the definite case (20–22, 27) ([brief](../../swarm/M296/BRIEF.md)) | repository, Fable 5.2 xhigh, 8-9, 3 GB, cluster | 2026-12-20 10:51, 4 h | RUNNING. |
| M297 | X312's priority 4: one comparison for divergent spin in 21, 25 (X313's P5 version) and 28 ([brief](../../swarm/M297/BRIEF.md)) | repository, Opus xhigh, 2-3, 3 GB, cluster | 2026-12-20 10:52, 4 h | RUNNING. |
| M298 | X312's priority 5, retargeted: regular continuation at zero pairing in one-sided form (34 as 41 consumes it), for B4.4b and possibly B4.4c without Proposition A ([brief](../../swarm/M298/BRIEF.md)) | repository, Opus xhigh, 6-7, 3 GB, cluster | 2026-12-20 10:54, 4 h | RUNNING. |
| M278 | classify all fourth-order quasisymmetric jets with a closed axis: the strata no fact covers, then the whole classification as one theorem ([brief](../../swarm/M278/BRIEF.md)) | repository, Fable 5.2 xhigh, 10-11, 2 GB, cluster | 2026-12-20 06:56, 4 h | ENDED 08:38 (102 min, 29.20 USD). Opus referee 09:42–10:16 ([REVIEW](../../swarm/M278/REVIEW.md)): literal fourth-order jets are NOT rigid on closed axes (surface Σ with closed embedded non-circular members; exact, two engines; closure numerical to 1e-30); with the strict definition (R4, ACCEPTED: degree-4 radial equation solvable iff j₂V = 0) rigidity returns conditional on (K); Γ₃ ACCEPTED; circle w₀≠0 ACCEPTED. The user chooses the definition. |
