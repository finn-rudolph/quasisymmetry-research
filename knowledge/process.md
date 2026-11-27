Last updated 2026-11-27 16:40 by the knowledge cleanup agent of round 11's close (Claude Opus 5.5): K76 rewritten; K57 source

# Knowledge base: process (briefs, referees, evidence, git)

Full entries; the one-line index is `knowledge/INDEX.md`. Format and rules: `INDEX.md` header. The rules themselves
are in `rules/`; an entry here is the evidence behind a rule or a lesson no rule states.

## Briefs

### K34. A target lane needs a named deliverable and its allowed hypotheses
- Lesson: Lanes briefed to decide a global nonlinear question by search ("zero, positive minimum or degeneration")
  ended undecided (M15, M16, X3, X5, X11-X13); lanes with a named target (a lemma, a refutation, stated gaps)
  delivered. The decisive steps used global hypotheses that germs lack (compact regular flux surfaces,
  single-valuedness around the axis, closed u-orbits). A target lane needs a concrete deliverable, a stop criterion
  and the list of global hypotheses it may use.
- Scope: target lanes. Since 20 Nov (the user, `rules/ORCH.md`) a lane may also be an exploration lane with no
  required result; this lesson does not ask for a deliverable there, only that its brief says which hypotheses it may
  assume.
- Evidence: record. Source: `rounds/R1-R7/HISTORY.md`; X16, X19, X25, X26, M20 `result.md`;
  added 2026-11-18 (extraction from rounds 1-7)

### K68. A prior-art check that measures re-scopes most briefs; a brief's premises need their source
- Lesson: In round 8 every one of the 18 prior-art checks asked for changes (M45, M53: "do not launch as written"),
  mostly because the checker measured sizes (support, degree, F4 wall, D) in under an hour: walled routes were
  dropped (M60: norms over the 536-cover, degree about 6000) and better leads found (M60: stage 11; M57: three
  certificates plus a closure lemma instead of the cluster). Five of the 18 briefs repeated earlier work (M44, M45,
  M53, M60, X37); what they repeated were earlier results and attempts, mostly not recorded as lessons, and every
  check caught it. In round 9 no brief repeated earlier work (0 of 9, with `attempts.md` read first), but 4 of 9
  carried a wrong premise that the lane or its referee had to correct: the check's own over-reading (X38: a Pade test
  comparing one projection with itself; X39: a weak-span count read as "six generators, formally integrable after
  stage 10"; X40: "Fuchsian division", "analytic suffices") or a drifted knowledge entry (M66: K5's (AXG_10) for
  (AXG'_10)). Treat a brief as a draft until its check has measured the first test; never skip the check for a new
  question; read the statement's section of `attempts.md` before drafting; give every premise the brief states as
  fact its source (a graph fact or a REVIEW verdict), and mark the check's own unrefereed readings as such.
- Scope: rounds 8 (M39-M60, X37) and 9 (M61-M66, X38-X40). In round 8 a fresh referee review that had just scoped a
  short follow-up served as its check (M49, M50, M54, M55); M56 (a 2 h probe) had none. Since 20 Nov a lane's brief
  and check are written together by one agent (`rules/ORCH.md`, "A lane's life" 2).
- Evidence: record. Source: `rounds/R8/LANES.md` (rows M39-M60), `swarm/M39-M60/PRIOR_ART.md`, `swarm/X37/PRIOR_ART.md`;
  counts checked by the independent assessment of 20 Nov (`IDEAS.md` Sec. 2); round 9: `swarm/X38/REVIEW.md` (Errors
  5), `swarm/X39/REVIEW.md` (verdict 4, Errors 1), `swarm/X40/REVIEW.md` (Errors), `swarm/M66/REVIEW.md` (Errors 9);
  added 2026-11-19 by the orchestrator; rewritten 2026-11-20 by the round-8 knowledge review, 2026-11-22 by the orchestrator
  (round-9 close)

### K36. Human-readable accounts: a fresh test reader per draft
- Lesson: For a text written for an outside reader, use a writer plus a test reader with only the target reader's
  background, a FRESH reader for each review, and a fact check against the referee reports; together they caught
  errors the writer and the first review missed.
- Evidence: one instance (M29, M30). Source: `swarm/ORCH/guide_factcheck.md`; M30 `review_2.md`;
  added 2026-11-18 (extraction from rounds 1-7)

## Reviews and evidence

### K32. Check scope and interpretation as hard as proofs
- Lesson: Two full second-referee audits (M17, X21) found no mathematical error in refereed proofs; the errors were
  overstated scope in summaries, briefs and slice reports, readings of computations ("these jets are class (b)",
  "never ends"), and solver-input defects. Spend review on hypotheses, scope sentences, the stratum a reading rests on,
  fixed or forced slice coordinates, and solver inputs; a second full audit of refereed proofs has low yield.
- Scope: rounds 1-7; round 8 repeated the pattern (the RESULTS review found 28 corrections and 4 grades in
  `rounds/R8/STATUS.md` drifted from their reviews, none a wrong theorem; `rounds/R8/RESULTS_REVIEW.md`).
- Evidence: audit record. Source: M17 `audit.md`; X21 `result.md`; X9 `corrections.md`; referee M2, M9, M15, X5, X29;
  added 2026-11-18 (extraction from rounds 1-7)

### K33. Reductions drop cases: case table and known real jets
- Lesson: Reductions replacing several finite statements by fewer ones repeatedly dropped a case or overstated an
  equivalence. With every reduction require (a) a table of all configurations and the statement covering each, (b) the
  direction of every implication between jet models and stages, (c) an evaluation of each new pointwise hypothesis on
  the known real jets before it is used (M32's invariant stage-9 jets, M36's certified jets, M18's stage-10 jets, X7's
  W = 0 family, helicoid fields).
- Scope: M26 (lost case "s = 0, g == 0" -> (S0)), M32 ("<=>" only "=>"), M37 (G* fails on M32's jets), M34 ((AX0) was
  stated at stage 9, where it is false; restated at stage 10 after M48 as [[67940337|(AX0)]]; M34's `theorem.md` not
  yet).
- Evidence: refereed corrections. Source: M26 `result.md` Sec. 3; referee_round3 M32, M34, M37; `swarm/M48/REVIEW.md`;
  added 2026-11-18 (extraction from rounds 1-7)

### K57. A rerun of the same code is not a second engine
- Lesson: a second engine for a one-engine hypothesis needs three things: an independently written exporter (K38
  Cartesian residuals, or another model with a written map); agreement with the first one; an independent elimination
  that checks the pivots. Brief for exactly that. Rerunning the same exporter and elimination (M49 for CORE10) guards
  only against a corrupted run. Other forms of the same pitfall:
  - a row check "rebuilt through the generator path" that calls the same build function checks the serialisation, not
    the construction (`verify2_sing.py --x37` and `prior/build_q.py` both call X37 `generate.build`);
  - two checkers that share the code producing the certified polynomials are one engine for that step (K23);
  - a Singular "control" run after the lane's own unit eliminations has left only non-zero constants decides
    nothing (X51's C1 slice: `reduce_ff` had already found the unit); give the second engine the system before the
    step that decides it, and check what it actually received.
  How to compare:
  - first harmonise the choices: give the second pipeline the first one's pivot rows (labels only, no polynomial) and
    its elimination order. Then independent exporters and eliminations agree polynomial by polynomial up to units, an
    exact identity checked file against file in seconds, with no Gröbner basis and no sampling (M62: CORE10 and 7 of
    qexp's exports). Different pivot rows give different but equivalent conditions (M50's own pivots: 9 of 55 rows and
    2 of 19 core polynomials proportional); with unit pivots the ideal does not depend on them
    ([[a4731932|Pivot independence of unit-pivot eliminations (M62)]]);
  - where the choices cannot be matched, compare at the ideal level at random points mod p (std of the stage-9 parts;
    at stage 10 the span of the stage-10 polynomials modulo the stage-9 ideal). Equal vdim is no test: a
    one-coefficient fault kept vdim 536;
  - an export comparison must cover every polynomial the statement uses (guards, targets) and every export it uses
    (fixed-parameter exports such as h = 0 included: exporters that strip different guard factors agree only off the
    guard loci, so run the special export directly), against the original script and the stored file; when a
    stage-(L-1) system stands in for stage L, check that its equations are a subset of the stage-L ones.
  Faults must change what is tested: +1 on a coefficient of a monomial that lies in the ideal is invisible (add a
  monomial outside it); in an SLP only steps on the claims' dependency path are tested (86 of 404 in M54's reduction);
  a matcher that compares polynomials as a set passes two polynomials swapped across stages (compare stage labels).
- Scope: done for CORE10 by M50 in about 1 h (a K38 exporter, its own c-jet elimination, then K58), sampled; made
  exact by M62 with harmonised labels (Part A in 3 min, the qexp exports behind the exact (ii-a), (ii-b) facts and
  M43 Prop. 1 in 4 min, two checkers); for (AX0_2) on one slice in 1 min (M35 adapted variables + Singular); M50's
  e50 is a 1-second second engine for a qexp export at a point mod p (`swarm/M54/engine2_slice.py`); M55's h = 0 export
  comparison took 1 min; M89's all-symbolic sympy engine for the 2-jet of u = N/W (19 unknowns and (h0, g0, s0)) runs
  in 0.4 s on sparse polynomial rings (`sympy.polys.rings`, products truncated by degree), while the same formulas as
  sympy expressions (`expand` of full products, then truncation) did not finish in 25 min. The (AX0) pipelines (M35
  against X29 + M34) are still compared only at samples.
- Evidence: process record (referee findings); exact identities (M62). Source: `swarm/M49/ccheck.py`, `core_line.py`,
  `REVIEW.md`; `swarm/M50/REVIEW.md`; `swarm/M53/REVIEW.md`; `swarm/M54/REVIEW.md`; `swarm/M55/REVIEW.md`;
  `swarm/M62/result.md`, `REVIEW.md`; `swarm/M89/review/referee_log.txt`; `swarm/X51/REVIEW.md`; added 2026-11-19
  by the referee of M49; rewritten 2026-11-27 by the referee of X51

## Running work

### K35. Restartable notes survive quota stops
- Lesson: Lanes stopped by usage limits finished after restarts from `NOTES.md` and committed files (X29, X30), and the
  restarts corrected earlier scope claims. Check quota before long lanes; re-check claims already copied elsewhere after
  a restart.
- Scope: rounds 1-7; in round 8 M55 was finished by a fresh agent from its `NOTES.md` after a cluster wait.
- Evidence: record. Source: `rounds/R1-R7/HISTORY.md` (X29, X30); referee X29, X30; `rounds/R8/LANES.md` (M55);
  added 2026-11-18 (extraction from rounds 1-7)

### K37. Keep lane-written job wrappers honest
- Lesson: Cluster jobs died on limits inside the lanes' own scripts (internal timeouts below the Slurm limit,
  `os.memfd_create` under the cluster's Python), and multi-target drivers carried on after an OOM, so "COMPLETED" jobs
  held empty answers. Run a wrapper once on a tiny input on the cluster, compare its internal limits with Slurm's, read
  every target's output, check the driver's target list against the statement, and record each generator's declared
  guards in the repository.
- Scope: rounds 1-7; in round 8 `shell_job.sbatch` swallowed the exit status (fixed 18 Nov), and a driver's internal
  timeout made AXm2h "COMPLETED", so Slurm cancelled its `afternotok` replacements (`rounds/R8/JOBS.md`).
- Evidence: job logs. Source: `rounds/R1-R7/JOBS.md` (X32, X34, X36, AXP2b, UP rows); M26 `result.md` A5;
  `rounds/R8/JOBS.md` (M39/gen_solve-test, M27/AXm2h rows); added 2026-11-18 (extraction from rounds 1-7)

### K74. Lane length: deep work runs long; the referee at the end, no time limits or checkpoints
- Lesson: Codex (Astra) lanes X38-X41 first ended their turns after 24-48 min with their main question open, and X41's
  first turn reported runs it had killed after 60-480 s as "no answer". Told then to push on and never stop, X41's
  resumed turn ran 7.5 h unbroken (about half of the user's weekly ChatGPT allowance): it answered its question after
  about 6.5 h and went on into counts and certificates, all unrefereed and resting on its own early reduction. Its
  progress was cumulative (a lane restarted every 40 min would have re-read and re-decided much), so depth pays.
  From 22 Nov a time budget per lane (about 150 min for Codex) ended at a checkpoint review; M83 ran under it (one
  checkpoint, then resumed). On 23 Nov the user dropped budgets and checkpoints: breakthroughs need long, deep
  thought; no lane had produced a wrong lemma; the referee at the end checks the work. The rules now: no time limit;
  a lane stops when its question is answered, every variant is dead or its context is used up, and does not move on
  to new questions (Next steps instead); a local-limit stop is reported as unfinished, not as a result; a lane that
  stopped unfinished is resumed or followed up on the referee's word; usage is recorded per lane (`rules/LANE.md`
  items 4, 7; `rules/ORCH.md`, "A lane's life"; the Codex launcher).
- Scope: Codex lanes on gpt-6-astra at effort ultra, rounds 9-10 (the cost falls on the user's ChatGPT plan); Claude
  lanes did not show the early stop.
- Evidence: record. Source: `rounds/R9/LANES.md` (X38-X40 rows), `swarm/X41/result_turn1.md` (timeouts table),
  `swarm/.state/codex_X4*.log`, `rounds/R10/BULLETIN.md` (X41's lines 11-22 16:21 to 11-23 01:07), the user's report of
  the cost; added 2026-11-22, rewritten 2026-11-23 twice by the orchestrator (the user's instructions)

### K76. A lane's artifacts, audits and cluster escalation (X41, M83)
- Lesson: X41 committed 615 MB in 3280 files (30% of the repository's tracked bytes; large outputs split into parts
  below 2 MB to pass the size check), labelled audits by its own sub-agents "independent" (none re-derived its
  reduction; the referee did), and wrote NOTES.md without spaces. X41 and M83 both spent hours fitting computations
  into self-imposed or workstation caps that then took seconds to minutes on the cluster: X41 escalated after light
  caps of 200 MB-1 GB (several requests finished in 5-26 s, one was then done locally in 75 s, while three
  point-location runs died at 64 GB); M83 tried Groebner families for hours in 4 GB with variable-order searches
  (20 s to 11 min each on the cluster). A computation a lane needs, once it has looked for structure, goes to the
  cluster at once, not into a local workaround; the cluster does not replace the search for structure, and its
  memory is shared (when to ask: `rules/LANE.md`, Cluster requests). Regenerable outputs go into the lane's
  git-ignored `scratch/`, with generator, command and sha256 committed (`rules/LANE.md` item 4); a lane's own checks
  are internal and never replace the referee's (`rules/COMMON.md`, Standards); NOTES.md is plain prose (item 2).
- Scope: Codex lanes (gpt-6-astra) in round 10, and M83 (Claude Fable); the size check counts files, not a lane's
  total.
- Evidence: record. Source: `swarm/X41/REVIEW.md` (Errors and overstatements, Knowledge changes), `rounds/R10/JOBS.md`
  (X41 and M83 rows), `git ls-files swarm/X41`; added 2026-11-23 by the orchestrator; rewritten 2026-11-27 by the
  round-11 close review

### K69. Evidence that git ignores is not in the record
- Lesson: `*.out` and `*.log` are git-ignored (a LaTeX rule; `swarm/` also ignores `*.pkl`), and `git add` of a
  directory skips them silently. In round 8, cited evidence existed only on the workstation: M55's Singular checks with
  fault controls (`runs/*.v2.out`), the L1CERT, OCERT and CORE10 cluster logs copied into `cluster_out/`, and M48/M50
  logs named in NOTES and result files (23 cited files in all, 7 of them over 2 MB). Rule since 19 Nov
  (`rules/COMMON.md`): cited evidence goes to `.txt` or is force-added; `cluster_out/` logs are tracked. Referees:
  check with `git ls-files` that cited files are in git. The same holds for what a cited run reads: a cluster helper
  that existed only on the cluster (M41's `u2g0.py`) left a second-engine check conditional until it was copied in; a
  git-ignored `.pkl` input makes a script reproducible only from the working tree (X40's `a_zero_reduction.py`). An
  input over 2 MB stays out of git only with its generator and sha256 recorded, so that a referee can regenerate it
  (`swarm/M31/runs/iia_L10.json`, behind the exact (ii-a) facts).
- Evidence: record (scan of ignored files named in tracked .md files, 19 Nov; round-9 referee findings). Source: M55
  finishing agent; ORCH commit d6de1c9; `swarm/M52/REVIEW.md` (Addendum 2026-11-21, A3, A7); `swarm/X40/REVIEW.md`
  (Errors 4); `swarm/M62/REVIEW.md` (Reruns); added 2026-11-19 by the orchestrator; rewritten 2026-11-22 by the
  round-9 knowledge review

### K87. A library lane works in its own git worktree
- Lesson: a lane that edits shared code (qslib, the cluster drivers) in the shared working tree changes what every
  other agent runs at once, before any review: uncommitted is not unpublished. M91's diff made msolve master the
  default for every `run_msolve()` call from about 08:35 on 25 Nov and refused it (BuildError) until its suite pass
  at 09:13, while M86 and M88 were running. Launch such a lane with its own worktree (Agent tool `isolation:
  "worktree"`, or `git worktree add` for a Codex lane); its referee reviews the branch; the orchestrator merges.
  Cluster runs before the review go from a pinned worktree of that branch (M91's SUITE: branch m91-suite).
- Scope: lanes that change code other agents import or run (qslib, `swarm/ORCH/cluster/`, `swarm/sw`). A lane's
  own `swarm/<ID>/` needs no worktree.
- Evidence: record. Source: `swarm/M91/NOTES.md`, its report of 25 Nov; `rounds/R11/JOBS.md` (M91/SUITE); added
  2026-11-25 by the orchestrator
