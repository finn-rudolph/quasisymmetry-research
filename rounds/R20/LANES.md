Last updated 2026-12-09 21:17 by the orchestrator (swarm/ORCH/open_round.sh)

# Round 20: lanes

Last merge commit: `ccdc9cb382ffcb5f6274b44b1b9a21e1437881c3` (2026-12-09 21:17, "[ORCH] round 19 closed: graph merge (M163 Theorems B, G and (T^0); (T*_4) by composition; M166's local criterion; M176's...").

Status: opened 9 Dec 21:17 after round 19's close. Agreed with the user: the aim in `aim.md` (the user, 9 Dec: "Prove QS.N in Lean"), `Bridge` included (the user, 9 Dec,
option (a) of `rounds/R19/RESULTS.md` §2). The proof lanes: `proof_plan.md` (draft; wave 1 waits for the user's go).

## Open items carried over

- From R18: mark in M158's table the t = 0 closings that use H40 (M160 REVIEW); `swarm/M164/G_proof.md` l. 3-5 still
  says "not yet refereed".
- `statements/N_proof_nodes.md`: l. 184 ("At h_F = 0, (T*) is open") stale since R17; (F1)(b), (F2) "real-analytic",
  (P2) via the prime tree, N = 0 not stated (S5).
- Evidence cited but untracked: `swarm/M163/lane/rows/`, `source_rows/` (X97 REVIEW; no graph fact cites them), and
  the rows of M146, M148, M149, M150 (`git status`).
- For K4's proof work and track C4 (X99 REVIEW, scope): the kind-10 checkers do not cover series with coefficients in
  a residue field of transcendence degree 1, nor M152's clause G; if the surface certificates need them, C4 needs a
  mixed mode.
- Before [fa81b4a3] or other users of form 8a: the tie check (M177 REVIEW, ambiguity 1); in `proof_plan.md` as D1.
- `swarm/M153/scoping.tex` l. 642-644 outdated on native_decide; two test files `ClusterCheck*.lean` in the cluster's
  base Lean project.

Tooling backlog, no lane (from the orchestrator's working memory, 9 Dec):

- `lean/check.sh` checks files on disk: a referee of a running lane needs a clean export; a `--commit <sha>` option.
- `lean/check.py`'s status table calls `QS.X.proof` proved when it is free of `sorry`, without checking that its type
  is `QS.X` (universe levels included); all 132 are today (10 Dec), and P1's compositions pin the types on `QS.N`'s
  tree. A few lines in `AXIOMS_LEAN` and a planted case in `check_tests/`.
- `swarm/sw`: `sw run` fails in a lane worktree without the `.venv` link (link `~/Code/mhd/.venv` into the worktree); SW_MEM_GB takes whole
  numbers only; `sw changed <ID>` refuses without BRIEF.md; `sw run` runs only Python. `swarm/.gitignore`:
  `*/scratch/` misses deeper scratch directories.
- X81's `diagonal_exact.py` broken at HEAD (by fdfe005; the graph cites a5303ca). `swarm/X79/scratch/
  shear_universal_q.in` untracked although cited. M139's `run_checks.sh` skips checks silently without
  `angleD_sym_2.pkl`. X80's `.sing` scripts lack `quit;`.
- Fork B's pressure facts lack `depends_on` 5b666e97; the P2 mode at k^2 = 1 may be pinned to the wrong X17 seed
  (906451f7 instead of 05e4f39e): for a referee.
- qslib: a "finishing modulo p" helper; a shared exact printer with a float guard; `qslib.singular.run`'s
  `max_rss_gb` only polls (only `sw run`'s SW_MEM_GB is hard). M166 referee's tangent-cone certificate
  (`swarm/M166/review/sing_local.py`) could go into qslib.
- census_merge.py: assert one twist flag for all slices; census.sh: log the jets pickle's sha256.

Rule suggestions for the user (only the user edits `rules/`):

- INDEPENDENT_LANE.md: save cited outputs as `.txt` (`.gitignore` ignores `*.out`, `*.log`, `*.pkl`; lanes write
  evidence logs as `.log`).
- BRIEF_INDEPENDENT.md: allow an "origin" section in a statement when the problem asks for natural terms.
- REFEREE.md: number every verdict; for conceptual or independent lanes, assess how the results can make (N)'s
  proof simpler and more conceptual, with concrete proposals (the user on M163's referee).
- CLUSTER.md: the scratch file-count limit. RECORD.md: the grade source for paused lanes and late cluster results.

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, each removed when launched or dropped; kept clean
(`rules/ORCH.md`, A lane's life). Source in brackets.

- M176-a. **Cell (ii) of the curve classification for germs** (M176 REVIEW, next step 3): write the germ setting of
  M137's family B (uniformizer, Frenet section, scaling, the dictionary to R_0..R_3), or a short face proof when x_0
  is transcendental; makes Theorem B_N (b400eeac in place form) ACCEPTED. Opus, 1-2 h, under 1 GB. [`swarm/M176/REVIEW.md`]
- M151-a (parked, the user 7 Dec: useful for exposition later). **Level 4 against the literature:** repeat M151's Results A/B at level 4: is level 4 the same as QS through
  r³ in some flux label? About an hour. [`swarm/M151/REVIEW.md`, Next steps]
- S4-1. **Blueprint of (N)** (S4 FU1): one LaTeX text of the minimal route with dependencies (leanblueprint style), the
  "ends" story as introduction; the user and the orchestrator (8 Dec): start as statements and dependencies, proof texts
  per node when it is formalized. [`rounds/R19/strategy/strategy.tex` Sec. 5]
- M167-c. **The row layer as chunked theorems**, built in one go (after M167-a). [`swarm/M167/REVIEW.md`]
- S4-4. **The trust base in four rows** (S4 FU4): which rows each certificate of the minimal route uses; re-close
  those using H13, H22, H31, H40 with R_0..R_3, DR_1, DR_2; the hierarchy around (DI). Opus, 3 h. [S4 Sec. 5]
- S4-5. **(T*_3)** [bb93df15] (S4 FU5): the curve leaves with rows 0-8 (alt. 3's first exponent, alt1_R1 over Q,
  E-form certificates); surface reruns in a second engine. Opus, 4 h. [S4 Sec. 5; M160 REVIEW]
- S4-6. **Level-5 first-power filter** (S4 FU6, low priority): certify M149's level-5 helices with M163's Krawczyk
  code, M161's harmonic-0 bracket vector; M163 REVIEW next step 4. Opus, 2 h. [S4 Sec. 5]
- M166-a (parked, the user 8 Dec 14:03: no larger rerun of M166/w2; formalize the existing proof of (T)). **(T0) by a uniform
  argument:** prove E_0 empty for all kappa (then (T) follows from M163's Theorems A and B, and the threefold and surface
  nodes need no formalization). Random-point checks cannot give this; revive only with an idea for a uniform argument (S4:
  a grading with positive weights at every end of the fibres) or a proof of emptiness of M166's jet strata. Untested:
  off-theta q = 0 (w2 hit 60 GB), Sigma_4^theta, the ends. [`swarm/M166/result.md` Sec. 7; `rounds/R19/strategy/strategy.tex` Sec. 1.3]
- T-a. **Fail-closed Singular runner for independent lanes** (tooling; the user, 7 Dec; not for the R18 strategy agent): a minimal runner in the
  independent-lane package that stops on Singular's `?` error lines, like `qslib.singular.run`. [`swarm/M149/REVIEW.md`]

## Lanes

Next free IDs: M178 (Claude), X118 (Codex). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| X101 | Lean proof lane P1 (wave 1, the user's go 10 Dec): the compositions on `QS.N`'s tree (`N`, `NOfInputs`, `NOfInputsOfTopInputs`, `TStar4`, `TCurve`, `TConstCurv`, `Level2`, `Bridge`, `QZero`) from their frozen parts; brief `swarm/X101/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X101` (branch X101), Codex gpt-6.2-astra xhigh, cores 0-3, cap 2 GB (Lean included) | 2026-12-10 14:01, 1 h | ENDED 14:11 (10 min, one turn; 3.0M input tokens, 2.9M cached, 8.5k output): the nine compositions proved; `QS.N.proof` rests on 18 named inputs (`swarm/X101/result.md`); no sorry lemma, no GAP, so no referee; merged 6d50461, check PASS on swarm |
| X102 | Lean proof lane H1 (wave 1, the user's go 10 Dec): `ProfileRelation`, `LevelTwo`, `Level2OfLevels`; `Multipoles`, `QuadrupoleIsC2` dropped (off `QS.N`'s tree, the user); brief `swarm/X102/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X102` (branch X102), Codex gpt-6.2-astra xhigh, cores 4-7, cap 2 GB (Lean included) | 2026-12-10 14:01, 4 h | ENDED 14:19 (18 min, one turn; 10.3M input tokens, 10.1M cached, 31k output): `ProfileRelation`, `LevelTwo`, `Level2OfLevels` PROVED, no sorry lemma, no GAP, so no referee (`swarm/X102/result.md`); with X101's composition `QS.Level2` is proved; merged 3db7289, check PASS on swarm |
| X103 | Lean proof lane H2 (wave 1, the user's go 10 Dec): `ChartIdentities`, `BridgeOfHierarchy`, then `Hierarchy` (order: the user); brief `swarm/X103/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X103` (branch X103), Codex gpt-6.2-astra xhigh, cores 8-11, cap 2 GB (Lean included) | 2026-12-10 14:01, 4 h | ENDED 17:00 (3 h, one turn; 93.0M input tokens, 92.3M cached, 292k output): `ChartIdentities` and `BridgeOfHierarchy` PROVED; `Hierarchy` (so `Bridge`) proved except two named sorry lemmas `QS.Hierarchy.ResidualSeries.cubic_rows`, `quartic_rows` (levels 4, 5); adds generated chart certificate data (`QS/Data/Chart*`, draft rows) and `QS/Defs/JetExpressions`; full check PASS on the cluster at d563e3d (job 32558584; ChartRowH04Division needs 10.4 GB alone); Opus proof referee running; merge after it |
| X104 | Lean proof lane C78 (wave 1, the user's go 10 Dec): soundness of the checkers for kinds 7 and 8 (`CertResultantSound`, `CertCoprimeSound`, `CertMinorSound`, `CertDetSound`), X94 the model; brief `swarm/X104/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X104` (branch X104), Codex gpt-6.2-astra xhigh, cores 12-15, cap 2 GB (Lean included) | 2026-12-10 14:01, 2 h | ENDED 14:34 (33 min, one turn; 24.6M input tokens, 24.3M cached, 72k output): the four soundness statements of kinds 7, 8 PROVED (about 2400 lines, `QS/Lib/CertElim*`, `CertMinor*`, `CertDet*`), no sorry lemma, no GAP, so no referee (`swarm/X104/result.md`); merged 7cbcd01, check PASS on swarm |
| X105 | Lean statement lane S1 (proof_plan, the user's standing go 10 Dec): `TCore` as a composition of `ThreefoldDimension`, `ThreefoldDominance`, `NineRowsGenericFibre`, `NoSurface`; light; brief `swarm/X105/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X105` (branch X105), Codex gpt-6.2-astra xhigh, cores 0-3, cap 2 GB (Lean included) | 2026-12-10 14:45, 2 h | ENDED 14:50 (5 min, one turn; 2.6M input tokens, 2.5M cached, 8k output): `QS.TCoreOfParts` stated with a fifth hypothesis, `TConstCurv` ((P5) for constant t; both threefold parts assume t moving), `swarm/X105/result.md`; light referee (Opus, 71k tokens, 23 tools, 2.3 min) FAITHFUL, no edits, `swarm/X105/REVIEW.md`; merged 4044b75, check PASS; freeze waits for the user's go |
| X106 | Lean data lane D1 (proof_plan, the user's standing go 10 Dec): the stored certificates (M152, M155, M160/M165, M164) in the frozen formats as `QS/Data/`, acceptance theorems, form 8a's tie check; light; brief `swarm/X106/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X106` (branch X106), Codex gpt-6.2-astra xhigh, cores 12-15, cap 4 GB (Lean included) | 2026-12-10 14:45, 4 h | ENDED 16:17 at its context limit (92 min, one turn; 49.9M input tokens, 49.3M cached, 155k output): 245 acceptance statements, 410 data modules (84 MB, each file under 2 MB), 3 definitions modules, generators `lean/gen/stored_*.py`; 38 acceptances kernel-checked (34 locally, 4 on the cluster), 3 at time limits, 204 not yet built (`swarm/X106/kernel_status.txt`); full check on the cluster, job 32556186 at 6f6098a; Opus light referee (`swarm/X106/REVIEW.md`, 18fd25c on branch X106): 14 generators, most families FAITHFUL (C3 tied to the Macaulay rows, settling M177 ambiguity 1 with (a)); NOT FAITHFUL as written: C1 rows 0, 3, 6 (encoder self-check, not tied to X91's seeds; E1 tested), the two M165 vertex statements (7 of 20 identities vacuous), parts of M164 steps 1 and 4 (E3-E5); four ambiguities for the user; no certificate false, nothing for the graph; merge waits for the user's decisions, an edit pass and the cluster check |
| X107 | Lean proof lane M1 (proof_plan, the user's standing go 10 Dec): `TopInputs` (field step, flow box, arclength, frame on ℝ); brief `swarm/X107/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X107` (branch X107), Codex gpt-6.2-astra xhigh, cores 4-7, cap 3 GB (Lean included) | 2026-12-10 14:45, 4 h | ENDED 15:03 (18 min, one turn; 13.9M input tokens, 13.7M cached, 40k output): `QS.TopInputs` PROVED (normalization, global field line, Bishop frame on ℝ, flow boxes, sign of h_F; about 1300 lines), so `QS.NOfInputs` is proved; no sorry lemma, no GAP, so no referee (`swarm/X107/result.md`); merged 63e74e1, check PASS on swarm |
| X108 | Lean proof lane C1011 (proof_plan, standing go): soundness of the checkers for kinds 10 and 11 (`CertCurveCoeffSound`, `CertRegularCoeffSound`, `CertTwistClearSound`, `CertWeightedSound`, `CertWeightedBlocksSound`); brief `swarm/X108/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X108` (branch X108), Codex gpt-6.2-astra xhigh, cores 0-3, cap 3 GB (Lean included) | 2026-12-10 15:09, 3 h | ENDED 15:51 (42 min, one turn; 20.0M input tokens, 19.8M cached, 65k output): all five PROVED (about 2500 lines): `CertCurveCoeffSound`, `CertRegularCoeffSound`, `CertWeightedSound`, `CertWeightedBlocksSound` on the three standard axioms; `CertTwistClearSound` rests only on the frozen `PlaceTwisted.proof` (X109's, as the brief allowed); no sorry lemma, no GAP, so no referee (`swarm/X108/result.md`); merged fd4a2b2, check PASS on swarm |
| X109 | Lean proof lane K2a (proof_plan, standing go): the place lemma (`PlaceGraded` ... `PlaceTwisted`, careful) and its four witnesses; brief `swarm/X109/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X109` (branch X109), Codex gpt-6.2-astra xhigh, cores 4-7, cap 3 GB (Lean included) | 2026-12-10 15:09, 4 h | ENDED 16:16 (67 min, one turn; 37.8M input tokens, 37.4M cached, 112k output): all fourteen PROVED, no sorry (the ten `Place*` clauses and four witnesses; about 2750 lines, general lemmas in `QS/Lib/`); clause E's gap in M152 §1 closed in Lean by a residue-extension argument (`swarm/X109/result.md`); check PASS in its worktree; Opus proof referee (the user's request, `swarm/X109/REVIEW.md`): the clause-E gap is real (a missing step, not a false statement) and the kernel-checked `PlaceRamified` closes it, result.md's argument accepted as a replacement for M152 §1; the Lean is b3997828 up to the register's listed differences (harmless), but clause P has no Lean form (its users `CurveNoPoleI`, `CurveNoPoleIII` must supply it, M174) and C's recursion and T (ii), (iii) are the checker-soundness statements; merged ac3c848, check PASS on swarm (with X108's `CertTwistClearSound` now fully proved) |
| X110 | Lean proof lane K5 (proof_plan, standing go): `TCoreOfParts.proof` (X105's six-step sketch), then `TCore.proof` from the five parts; brief `swarm/X110/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X110` (branch X110), Codex gpt-6.2-astra xhigh, cores 0-3, cap 3 GB (Lean included) | 2026-12-10 15:57, 2 h | ENDED 16:02 (5 min, one turn; 2.3M input tokens, 2.3M cached, 6k output): `QS.TCoreOfParts` PROVED (three standard axioms; X105's sketch, step 6 shortened by Mathlib's `Cardinal.lt_natCast_add_one_iff`); `QS.TCore.proof` = `TCoreOfParts.proof` applied to the five parts, so `TCore` now rests on `ThreefoldDimension`, `ThreefoldDominance`, `NineRowsGenericFibre`, `NoSurface` and `TConstCurv`'s leaves; no sorry lemma, no GAP, so no referee (`swarm/X110/result.md`); merged 37164cf, check PASS on swarm |
| X111 | Lean proof lane K4a (proof_plan, standing go): the surface leaves `PlaceShiftTX`, `PlaceLeaf`, `NoTransversalTX`, `NoLogPoleTX`, `OneSlopeSurface`, `NoSurfaceAlgCentre`, `GermTypeIIFirst`, the case split `NoSurfaceOfLeaves`, then `NoSurface`; brief `swarm/X111/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X111` (branch X111), Codex gpt-6.2-astra xhigh, cores 0-3, cap 3 GB (Lean included) | 2026-12-10 16:08, 4 h | ENDED 17:01 at its context limit (53 min, one turn; 36.5M input tokens, 36.2M cached, 115k output): `PlaceLeaf` PROVED; `PlaceShiftTX`, `NoTransversalTX`, `NoSurfaceOfLeaves`, `NoSurface` proved relative to frozen inputs; `OneSlopeSurface`, `NoSurfaceAlgCentre`, `NoLogPoleTX`, `GermTypeIIFirst` rest on five named sorry lemmas (`stationarySlope_chart_rows`, `algebraicCentre_positionPole`, `scaledLogPole_rows`, `typeII_canonical_chart`, `typeII_canonical_row_coefficients`); no GAP; Opus proof referee (`swarm/X111/REVIEW.md`): all five lemmas exact, plausibly true and smaller (cheapest first: stationary slope, row coefficients, canonical chart, log pole, algebraic centre; the last should be split and also needs `EightRowsAreFour`), both departures sound; merged d98b6c4, check PASS on swarm (`PlaceShiftTX`, `NoSurfaceOfLeaves` now proved) |
| X112 | Lean proof lane K3 (proof_plan, standing go): `ThreefoldDimension`, `ThreefoldDominance` first (on `TCore`'s path), then `VelocityBoundary`, `RadialDepths`, `CollisionFirstLayer`, `CollisionBoundaryOrders`; certificate steps as named sorry lemmas until D1 merges; brief `swarm/X112/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X112` (branch X112), Codex gpt-6.2-astra xhigh, cores 12-15, cap 3 GB (Lean included) | 2026-12-10 16:21, 4 h | RUNNING |
| X113 | Lean proof lane K4b (proof_plan, standing go): the regular leaves `RegularSlope`, `RegularBoundedCentre`, `RegularSubwall`, `RegularWallMoving` (inputs of `NoSurfaceOfLeaves`); brief `swarm/X113/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X113` (branch X113), Codex gpt-6.2-astra xhigh, cores 4-7, cap 3 GB (Lean included) | 2026-12-10 16:30, 3 h | ENDED 17:07 at its context limit (37 min, one turn; 21.1M input tokens, 20.9M cached, 81k output): all four leaves derived conditionally on 18 named sorry lemmas, mostly row calculations (3 `RegularSlope`, 6 `RegularBoundedCentre`, 3 `RegularSubwall`, 6 `RegularWallMoving`); two of `RegularSlope`'s three conclusions proved outright; `RegularSubwall`, `RegularWallMoving` also use `EightRowsAreFour` (CA), which puts CA on `QS.N`'s tree; `RegularBoundedCentre`'s lemmas need kind 10 over residue fields of transcendence degree one (asked of X114); no GAP; check PASS in its worktree; Opus proof referee (`swarm/X113/REVIEW.md`): all 18 lemmas exact, plausibly true and smaller (five recomputed); most are identities or kind 7a/10 certificates in existing formats, `bounded_leading_profile` needs X75's "S varies" argument, the polar face transfers need new data (two small quantities); correction: `RegularBoundedCentre`'s lemmas need new certificates in the existing format, not a new format; `RegularSubwall` need not use `EightRowsAreFour`; merged 950060a, check PASS on swarm |
| X114 | Lean statement lane S2 (proof_plan, standing go): formats for certificate kinds 9, 13, 15, 16 where a consumer still needs one (checkers, soundness statements, witnesses), a design note for kind 12; light; brief `swarm/X114/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X114` (branch X114), Codex gpt-6.2-astra xhigh, cores 8-11, cap 3 GB (Lean included) | 2026-12-10 17:06, 3 h | ENDED 17:25 (19 min, one turn; 10.6M input tokens, 10.4M cached, 40k output): kind 9 (`CertBranchRankSound`, branch four-jet rank over the parameter function field; witness on both charts, kernel-checked) and kind 13 (`CertLowDegreeIrredSound`, irreducibility over ℚ; both C4 polynomials and three controls, kernel-checked) as draft statements; designs for a kind-10 mixed finite-precision mode (X113's six lemmas, clause G) and kind 12 (first exponents, the fan); kinds 15, 16 judged not needed (X103's arrays and M169's sum checker; X112's direct route); check PASS in its worktree; Opus light referee running |
| X115 | Lean proof lane CA (proof_plan, standing go; on `QS.N`'s tree through `RegularSubwall`, `RegularWallMoving`): Theorem A, `CertA2`, `CertA3`, `CertA4`, `EightRowsAreFour`; pilot first (time one DR₁ block); brief `swarm/X115/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X115` (branch X115), Codex gpt-6.2-astra xhigh, cores 0-3, cap 4 GB (Lean included) | 2026-12-10 17:24, 3 h | RUNNING |
| X117 | Lean proof lane K4b continued (proof_plan's K4b, standing go): the 18 named lemmas X113 left under `RegularSlope`, `RegularBoundedCentre`, `RegularSubwall`, `RegularWallMoving`, cheapest first (X113 REVIEW's grouping); brief `swarm/X117/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X117` (branch X117), Codex gpt-6.2-astra xhigh, cores 8-11, cap 3 GB (Lean included) | 2026-12-10 START, 4 h | RUNNING |
