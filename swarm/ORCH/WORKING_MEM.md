# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R13 (`rounds/R13/LANES.md`), opened 28 Nov 21:02, the first
round of the new process; its aim is agreed with the user after M119. R12 was not closed: R13's close merges
everything since commit 7f3423a (named at the top of R13's `LANES.md`). Lessons go to `rounds/R13/LESSONS.md`.

## Now (28 Nov 21:18)

- Running: M119's referee (Opus xhigh, Agent tool, background, cores 0-7; agent ID in `swarm/.state/M119.agent`):
  soundness and novelty of the user's astra-ultra-AX experiment (`swarm/M119/BRIEF.md`; copy in `swarm/M119/lane/`).
  Writes `swarm/M119/REVIEW.md`; does not commit.
- Done: M112/AXREPRO check (29caeb2): verdicts 4-7 ACCEPTED, relative to the experiment's single exporter (addendum
  in `swarm/M112/REVIEW.md`). M112 enters R13's graph merge.
- Cluster checkout cleaned 28 Nov (R13 `JOBS.md` NOTE row): 82 data files of M48, X34, X36, X41 rewritten by their
  jobs, no code; saved and stashed. `HOWTO.md` now checks it is clean before every submission. After M119: append a
  line to R13 `LESSONS.md` on the cause (jobs writing into tracked files).
- Next free IDs: M120, X59, S2.
- Cluster: nothing queued or running (28 Nov 22:48); reachable again.
- Watcher: stopped since 28 Nov (reaped when memory ran low); restart only when the user says so. Its patterns:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig'`.

## Waiting for the user

1. After M119: the round's aim, and the candidate lane (R13 `LANES.md`, Next lanes): make M112's exceptional set
   explicit, then settle h0 = 0. My proposal was M120, Fable xhigh, in the repository, cores 0-7, about 6 GB, 10 h
   (or Astra as X59).
2. Later: X58's four proposed lanes (`swarm/X58/strategy.md`); the user said wait. Exact Q-models as tool facts.

## For R13's close

- The graph merge reads every review changed since 7f3423a. The batched short referee of 27 Nov (31c0dfc: M93,
  M107, M108, X43's check, M109) worked under the old rules and already made its graph changes: tell the merge not
  to repeat them. M112 and M115 changed nothing; their `REVIEW.md` only propose graph changes (old format). The
  change to `swarm/X47/REVIEW.md` in 50c48bc is wording only. On top, by the user's decision: M115's three optional
  side facts, M117's list (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`), M112 (after the AXREPRO check), M119's review.

## Outside the repository

- The experiments of 27-28 Nov: `~/Code/astra-AX`, `astra-AX0` (copied into `swarm/M112/astra/`,
  `swarm/M115/astra/`), `astra-ultra-AX` (copied into `swarm/M119/lane/`).
