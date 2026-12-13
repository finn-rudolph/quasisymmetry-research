Last updated 2026-12-12 20:25 by the orchestrator

# Round 21: lanes

Last merge commit: `df06e0583ddec566db74ef17547ad2ff489b308c` (2026-12-11 23:03, "[ORCH] round 20 closed: QS.N proved in Lean (X138 merge 17e5eca); graph merge (X116 cell (ii) and B_N ACCEPTED; X128 ger...").

**Closed 12 Dec 2026.** Opened 12 Dec at 11:44 after round 20. The user's [aim](aim.md) was to
"Find examples for section 2 in OPEN_QUESTIONS.md or evidence that none exist."
X140–X150 finished with independent Astra xhigh reviews. Fresh Astra xhigh agents handled the graph,
[record](RESULTS.md) and [closing review](RESULTS_REVIEW.md). See the [graph snapshot](STATUS.md).

Agents that are not lanes: **S5** (the user, 12 Dec): strategy agent for R21's aim (what the project's results imply
for Section 2, the literature, ideas, concrete next steps and lanes; it replaces the orchestrator's draft plan).
Astra (gpt-6.3-astra) max, web search, cores 0-3, 4 GB, 4 h from 12:04 (stop 16:19); prompt and output
`rounds/R21/strategy/` (`PROMPT.md`, `strategy.tex`, `notes.md`). ENDED 13:25 by itself (81 min): `strategy.tex`
(37 pages, unrefereed): a proposed force-free example whose field stays axisymmetric (only the chosen foliation is
not), a proposed vacuum-shell obstruction, ten ordered lanes (Sec. "Recommended lanes"). Usage: 39.1M tokens.

The user authorized all viable [S5 proposals](strategy/strategy.tex#L855) on 12 Dec with at most four lanes
in parallel. S5-1 was dropped because the field stays axisymmetric. X140–X143 cover S5-2 through S5-5,
and X145–X149 cover S5-6 through S5-10. X144 is the user's separate request for a transverse QH example.
X150 is the user's follow-up requiring nonzero magnetic shear on that same torus.

X143 first-test referee (Astra xhigh, cores 12-15, 12 Dec 15:08–15:12, 1,856,224 tokens) reproduced all ten
outputs. The odd-sector test leaves the requested even modes open. The user asked the same referee to write the
revised brief (686,563 additional tokens). See `swarm/X143/BRIEF_REVIEW.md` and `swarm/X143/BRIEF_NOTES.md`.

## Open items carried over

- The [QS.N comparator](JOBS.md), job 32790516, was still running at the close. Carry it to the next
  round. If it succeeds, record the outcome in the next record and in the note on [a221f893].

## Next lanes

Remove a candidate when launched or dropped. Keep its source until then (`rules/ORCH.md`, A lane's life).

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

Next free ID: X151. One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| X140 | Vacuum QS shells and accumulation (2.a) | repository, Astra persistent, 0-3, 3 GB, cluster | 2026-12-12 15:09, 4 h | ENDED 19:08, 63,265,884 tokens. ACCEPTED vacuum Q1 and 2.a, regular accumulation, axis accumulation with nonflat label. Astra xhigh referee 10,607,064 tokens. See `swarm/X140/REVIEW.md` corrections. |
| X141 | One resonant vacuum QA torus (2) | repository, Astra xhigh, 4-7, 3 GB, cluster | 2026-12-12 15:09, 4 h | ENDED 15:32, 6,092,530 tokens. ACCEPTED resonant angular Question 2 and thin isolation, finite C fails. Astra xhigh referee 4,279,898 tokens. See `swarm/X141/REVIEW.md`. |
| X142 | Two QS tori near the toroidal field (2.b) | repository, Astra xhigh, 8-11, 3 GB, cluster | 2026-12-12 15:09, 4 h | ENDED 16:00, 17,660,363 tokens. ACCEPTED circular rigidity, linear kernels for each n≥2, nonlinear obstruction on a subfamily. Astra xhigh referee 4,573,213 tokens. See `swarm/X142/REVIEW.md`, including corrections to second.md. |
| X143 | One transverse QS pressure torus (2) | repository, Astra xhigh, 12-15, 3 GB, cluster | 2026-12-12 15:19, 4 h | ENDED 15:45, 7,817,875 tokens. ACCEPTED small-radius rigidity in the stated analytic bands and fixed-field accumulation. Astra xhigh referee 4,591,694 tokens. See `swarm/X143/REVIEW.md`. |
| X144 | Non-resonant quasi-helical QS torus (2) | repository, Astra xhigh, 4-7, 3 GB, cluster | 2026-12-12 16:37, 4 h | ENDED 17:49, 32,890,650 tokens. ACCEPTED transverse QH (1,2m) and (4,5m), fully nested, zero shear. Astra xhigh referee 6,277,522 tokens. See `swarm/X144/REVIEW.md`. |
| X145 | S5-6 Explicit pressure and López families | repository, Astra xhigh, 8-11, 2 GB, cluster | 2026-12-12 16:44:59, 4 h | ENDED 16:55, 2,992,963 tokens. ACCEPTED single-leaf pressure and annular López exclusions. Astra xhigh referee 4,417,466 tokens. See `swarm/X145/REVIEW.md`. |
| X146 | S5-7 Jacobi vacuum webs | repository, Astra xhigh, 12-15, 1 GB, cluster | 2026-12-12 16:45:02, 4 h | ENDED 17:16, 13,020,002 tokens. ACCEPTED exclusion for every smooth filling within either undeformed chart. Astra xhigh referee 3,788,351 tokens. See `swarm/X146/REVIEW.md`. |
| X147 | S5-8 Ellipsoidal force-free family | repository, Astra xhigh, 8-11, 2 GB, cluster | 2026-12-12 17:09, 4 h | ENDED 17:25, 3,378,715 tokens. ACCEPTED real-chart exclusion including q=1, with sign corrections. Astra xhigh referee 4,085,123 tokens. See `swarm/X147/REVIEW.md`. |
| X148 | S5-9 Pressure perturbations in volume coordinates | repository, Astra xhigh, 12-15, 2 GB, cluster | 2026-12-12 17:29, 4 h | ENDED 18:07, 17,314,818 tokens. ACCEPTED active-pressure QH and QA, isolation, arbitrary finite rank, zero shear. Astra xhigh referee 6,876,251 tokens. See `swarm/X148/REVIEW.md`. |
| X149 | S5-10 Transverse vacuum QP | repository, Astra xhigh, 8-11, 2 GB, cluster | 2026-12-12 17:38, 4 h | ENDED 18:28, 23,590,836 tokens. ACCEPTED vacuum QP exclusions including single harmonic and finite circular loops. Astra xhigh referee 6,346,942 tokens. See `swarm/X149/REVIEW.md`, correction (R). |
| X150 | Transverse QH with nonzero magnetic shear (2) | repository, Astra xhigh, 4-7, 3 GB, cluster | 2026-12-12 18:05, 4 h | ENDED 19:30, 30,598,892 tokens. ACCEPTED finite-order matches and conditional exclusions. Exact shear open. Astra xhigh referee 8,985,706 tokens. See `swarm/X150/REVIEW.md` corrections. |
