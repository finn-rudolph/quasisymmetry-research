Last updated 2026-12-12 20:54 by the orchestrator

# Round 22: lanes

Last merge commit: `8e95003173e555ac499205dc2ec18cb3103c8931` (2026-12-12 20:27, "[ORCH] Close R21 with exact one-surface QS examples, vacuum shell rigidity and the shear results").

Opened 12 Dec 2026 at 20:42 after round 21's close. The user's [aim](aim.md) is to
"Answer Question 1 from OPEN_QUESTIONS.md in the case with pressure".

## Agents that are not lanes

**[S6](strategy/PROMPT.md) is running.** The user requested an independent assessment of the pressure
case and a ranked list of proposed research lanes. S6 started on 12 Dec at 20:52:38 EST on Astra
(`gpt-6.3-astra`, max effort) with web search, cores 0–3 and 4 GB. The four-hour budget runs to
13 Dec at 00:52:38 EST, with a further 15 minutes to finish. See `strategy/notes.md` for progress.
The report will be in `strategy/strategy.tex` with a local PDF. Lane selection awaits the user.

## Open items carried over

- [Job 32790516](JOBS.md) is running the separate paranoid comparator check of QS.N. If it succeeds,
  record the result at the close in the round record and the note on [a221f893].

## Next lanes

The proposals below come from previous rounds. Keep each source until its proposal is launched or
dropped. See `rules/ORCH.md`, A lane's life.

### Proposals from lanes and referees

- X140-b. Test the order-three periodic waveform for accumulation at a flat axis. Retain the cubic
  density coefficient in the transport equations [`swarm/X140/result.md` §§5–6, `swarm/X140/REVIEW.md`].
- X140-c. Test common roots of (91) at different arclengths on a hyperbolic axis, without the
  strict-extremum hypothesis [`swarm/X140/REVIEW.md` question 4 and next steps].
- X140-d. Find the Neumann constraints on the first time-dependent coefficient in (71)–(72) for
  a resonant torus, comparing X141 [`swarm/X140/REVIEW.md` next steps, `swarm/X141/REVIEW.md`].
- X141-a. Check the referee's Question 3.a extension on families of large rank through one equilibrium
  [`swarm/X141/review/parameters.md`, CLAIM].
- X142-a. Can the forced second harmonic satisfy both traces? Include exceptional mixed frequencies
  [`swarm/X142/REVIEW.md` steps 1 and 3, `swarm/X141/REVIEW.md` step 2].
- X142-b. Can a circular outer section have an arbitrary interior zero loop? Analyze continuation with both
  variables unbounded or logarithmic singularities [`swarm/X142/result.md`, `swarm/X142/REVIEW.md` step 2].
- X142-c. Check the referee's multiple-turn interpolation for moving traces
  [`swarm/X142/review/details.md` §1, CLAIM].
- X143-a. Check the band-five extension and the next cancellation in sector −6 [`swarm/X143/REVIEW.md`].
- X143-b. Control growing sector number or reach a regular radius outside the small tube
  [`swarm/X143/REVIEW.md` step 3].
- X144-c. At fixed negative shear parameter, can corrections flat on the torus enforce the coupled equations
  at every nearby resonance? Compare X150 before pursuing [`swarm/X144/REVIEW.md` step 2].
- X144-d. Check isolation in both transverse QH families even with other foliations
  [`swarm/X144/review/isolation.md` §1, CLAIM].
- X144-e. Check finite-dimensional families of arbitrary rank for transverse Question 3.a
  [`swarm/X144/review/isolation.md` §2, CLAIM].
- X145-a. Check the rational normal-map extension [`swarm/X145/review/rational.md`, CLAIM]. Then test the
  broader holomorphic case [`swarm/X145/result.md`, `swarm/X145/REVIEW.md` steps 1–2].
- X146-a. Test separation and poles for the Gardner deformations of the Jacobi profiles
  [`swarm/X146/result.md`, `swarm/X146/REVIEW.md` step 2].
- X146-b. Check the local weak symmetry exclusion and the individual ellipsoidal return test
  [`swarm/X146/review/weak.md`, `swarm/X146/REVIEW.md` line 110, CLAIM].
- X147-a. Check continuation of the ellipsoidal field across coordinate cuts and the stronger surface rank
  obstruction [`swarm/X147/review/sheets.md`, `swarm/X147/REVIEW.md` steps 1–2, CLAIM].
- X147-b. Test whether flux spacing on a closed-line interval can yield two angular QS leaves
  [`swarm/X147/REVIEW.md` step 3].
- X148-a. Compare the forced crossing conditions in the strong-pressure cylinder with the free waveforms.
  Check X150 first [`swarm/X148/result.md`, `swarm/X148/REVIEW.md` step 1].
- X148-b. Bound the exceptional spectrum for a one-sheet pressure trace at frequency 2, including the
  angular tail [`swarm/X148/result.md`, `swarm/X148/REVIEW.md` step 3].
- X148-c. Test two radii in an active-pressure family with a higher radial mode. Check both the Robin
  conditions and the two bending integrals [`swarm/X148/REVIEW.md` step 2].
- X149-a. Test whether angular modes can resonate in the periodic equation for an unbounded Fourier
  spectrum [`swarm/X149/result.md` and `swarm/X149/REVIEW.md` step 2].
- X149-b. Seek a nonradial periodic QP tube with a free analytic boundary via the Neumann problem.
  Check bending if successful [`swarm/X149/result.md` step 3, `swarm/X149/REVIEW.md` step 1].
- X149-c. Test algebraic fields without a loop component, starting with polygonal circuits
  [`swarm/X149/REVIEW.md` step 3].
- X149-d. Check whether the finite-modulation exclusion survives without the strict extremum
  or nonzero coefficient assumptions [`swarm/X149/review/monotone.md`, CLAIM].
- X150-a. At fixed shear, test the first additional rational slope in the coupled equations. Keep the
  lower nonlinear harmonics, axis matching and separate QS trace [`swarm/X150/result.md`,
  `swarm/X150/local.md`, `swarm/X150/REVIEW.md` step 1].
- X150-c. Check the three referee extensions and separate a certified matching root from the low
  mode exceptions to pitch locking [`swarm/X150/REVIEW.md` step 2, CLAIM].
- X150-d. Bound the size of the coupled profile corrections as rational slopes accumulate on both
  sides at fixed shear, or prove smoothness precludes such bounds [`swarm/X150/REVIEW.md` step 3].

### Earlier rounds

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

Next free ID: X151 (Astra). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
