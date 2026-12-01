# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R13 (`rounds/R13/LANES.md`), opened 28 Nov 21:02; aim:
(AX)(ii-a) at every real (h0, g0), then (i) by the same method (`rounds/R13/STRATEGY.md`). R13's close merges
everything since 7f3423a (named at the top of R13's `LANES.md`).

## Now (30 Nov 19:45)

- **No lane running.** Lanes start only with the user; referees always start at once, without asking (the user,
  30 Nov 09:4x). Never without the user: closing the round, graph changes, rules.
- Side question for the user (not a lane; Opus xhigh, 359k tokens, 23 min): the role of force balance and examples
  without it, answered in `rounds/R13/FORCE_BALANCE.md` (+ `force_balance_checks.py`), not refereed; reported 19:3x.
- **Scratch quota incident (30 Nov 10:49-19:40):** a 727 GB core dump of FAMILIES chart_h1_p65519's crashed msolve
  filled the 1 TB scratch quota; every job writing there failed from about 11:26 (JOBS.md NOTE 19:40). Cores deleted,
  `shell_job.sbatch` sets `ulimit -c 0` (fa40bf6). ssh was down 10:20-19:30 (the user renewed it).
- Lane time limit: at most 5 h (the user, 30 Nov). Workstation memory: one 9 GB cap for all agents' runs.
- Watcher: started 09:2x by this session (background Bash; restart after every exit):
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`.
  The ssh ControlMaster was renewed 30 Nov 08:2x (24 h); after a drop the watcher stays alive but silent.
- Next free IDs: M125, X59, S2.

## M123 ((i) at stage 10 by family certificates): ENDED 08:55, refereed 10:17

- `swarm/M123/REVIEW.md` (8161507): eight rays, four lines ((3,6,s), (3,-12,s), (3,-7,s), (1,-2,s)), two points and
  the grading ACCEPTED (exact, relative to M119's presentation; REFCHK 31074269 passed); plane runs CLAIM. Its
  proposed graph changes go to R13's close. Referee ID in `swarm/.state/M123.referee`: resume it with SendMessage for
  addenda.
- Each later M123 result: OUT row, then a referee addendum; each new line certificate (CERTIFICATE OK) first gets the
  REFCHK driver on the cluster (`swarm/M123/cluster/README.md` REFCHK, last paragraph; 64 GB and 6 h for M60gen and
  lineA), submitted by me from a pinned worktree.
- Its cluster jobs (result.md §8), after the quota incident:
  - FAILED, no answer: FAMILIES chart_h1 at both primes (65519 SIGSEGV at 744 GB of 760G, F4 degree 19; 65521 on the
    quota); the five LINES 1g1, 3g2, hm72, M60gen, lineA (quota; the pinned code cannot resume); PLANE2 (quota, at
    start). **None resubmitted: the user decides** (patchwork: only chart_h1 bears on every h0 != 0; it needs a bigger
    node, up to about 1.5 TB).
  - CONES 65519 (31055222) ended: 9 of 10 planes UNIT, cone_M60 out of memory (398 GB). CONES 65521 (31055221) still
    running (v0 UNIT 17:06). When it ends: OUT row, then one referee addendum for both CONES jobs.
  - The local checkpoint `swarm/M123/scratch/lane/cert/1m2s_D46.cert.work/` (1.4 GB) is superseded; deleting it
    was refused by the permission check: the user decides.

## M120 ((ii-a) at finite stages): refereed; cluster jobs still out

- Review `swarm/M120/REVIEW.md` (c8d6c99 and the addendum 898582c): E1-E8 ACCEPTED, ILINE7 and MODELCERT ACCEPTED
  after REFCHK1; P1-P5 CLAIM. Every later CERTIFICATE OK of M120's jobs needs the same two-checker run (README
  REFCHK1, `review/refcheck.py`) and a referee. Follow-up lanes proposed to the user (29 Nov 22:00), not agreed.
- **CERT21D**: the exact certificate for LUPROBE21B's mod-p result (kappa^2 g^17 r2 in the universal stage-17 ideal
  at degree 21: part (b) at every (h0, g0) with g0 != 0, CLAIM). The first run (31040320) did LU (`abcd.out.lu`,
  209 GB) and 1000 lifting steps (about 26 s each), then died on the full quota at 11:49; checkpoint at 500 steps.
  **Resubmitted 19:41 as 31130767** (same command and worktree; continues from step 500; a preemption restarts it
  the same way). On CERTIFICATE OK: **tell the user first**; then the two-checker run (refcheck.py needs about
  3 x the certificate's size in memory), a referee, and PROOF_B.md (M120's conditional write-up) to be completed.
  M123's referee suggests comparing M120's weights with M123's grading: a lower degree for this problem may exist.
- UNIVPURE7 (30972319, Singular, running since 29 Nov 13:45): second engine for degree 19; its ranks must match
  LUCERT18/19. A referee addendum is due for ILINE6 (REFCHK2 passed 02:41): batch both with CERT21D.
- The Singular route (UNIVPURE7B, UNIVCERT7B) duplicates the LUCERT jobs: cancel only if it blocks more urgent jobs
  (the user, 29 Nov).
- Tools: M122's resumable probe and LU file, with M124's fixes (`swarm/M122/REVIEW.md`, `swarm/M124/REVIEW.md`):
  for long jobs at risk of preemption, not a default (the user). M124's small open fixes (old logs under
  --reuse-probe: compare the whole header incl. --newvars, require a header, hash the commit record) are due before
  --reuse-probe is used on M120/M122 logs.

## Waiting for the user

1. Follow-up lanes proposed to the user (30 Nov 09:4x, revised 10:2x with M123's referee: A all directions, B the
   grading at every stage, C (ii-a) after CERT21D), not agreed. Cancel lineA (patchwork, 256 GB)? The user's draft
   `rounds/R13/MATH_LANE_I_BRIEF.md` (untracked, theirs). Rule wording against patchwork proposed (09:5x). Rule
   problem to tell the user: REFEREE.md "Do not commit" vs `sw ask`, which commits the lane directory. Next lanes
   in R13's `LANES.md`: theory of the cokernel at infinity (assessment D5, `rounds/R13/astra_ultra_assessment.md`),
   held.
2. Parked: X58's four lanes (STRATEGY.md: none serves (i) or (ii-a) directly); exact Q-models as tool facts.

## For R13's close

- The graph merge reads every review changed since 7f3423a. The batched short referee of 27 Nov (31c0dfc: M93,
  M107, M108, X43's check, M109) worked under the old rules and already made its graph changes: tell the merge not
  to repeat them. M112 and M115 changed nothing; their `REVIEW.md` only propose graph changes (old format). The
  change to `swarm/X47/REVIEW.md` in 50c48bc is wording only. On top, by the user's decision: M115's three optional
  side facts, M117's list (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`), M112 (AXREPRO checked), M119's review. Also M120's
  review with its proposed fact texts, M122's and M124's reviews, M123's review (with its proposed changes to
  [7773d0ac], [0ffe66e9], [1de2d8ff], [73f54d5f] and two new facts).

## Outside the repository

- The experiments of 27-28 Nov: `~/Code/astra-AX`, `astra-AX0` (copied into `swarm/M112/astra/`,
  `swarm/M115/astra/`), `astra-ultra-AX` (copied into `swarm/M119/lane/`).
