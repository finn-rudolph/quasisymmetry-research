# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R13 (`rounds/R13/LANES.md`), opened 28 Nov 21:02, the first
round of the new process; its aim is agreed with the user after M119. R12 was not closed: R13's close merges
everything since commit 7f3423a (named at the top of R13's `LANES.md`). Lessons go to `rounds/R13/LESSONS.md`.

## Now (29 Nov 07:20)

- Running: M120 (Fable xhigh, Agent tool, background, cores 0-7, 6 GB; 29 Nov 07:20 to 17:20; continued by a fresh agent from
  10:10 after an accidental stop; agent ID in `swarm/.state/M120.agent`): (ii-a) at every real (h0, g0), including its part (c), the second exporter (no X59: the user, 29 Nov).
- Running: the lessons-homes agent (Opus xhigh, background, read-only; agent ID in `swarm/.state/LESSONS-homes.agent`):
  proposes where each lesson of `knowledge/LESSONS.md` and R13 `LESSONS.md` should live (tool docs, the graph fact
  of its open question, rules or HOWTO, or nowhere). The user doubts that `knowledge/LESSONS.md` is read at decision
  time; no K numbers any more; the rewrite agent was stopped before it changed anything. Show the user the proposal.
- Done 28 Nov: M112/AXREPRO check (29caeb2, ACCEPTED, relative to one exporter); M119 (ad36c71,
  the user's ultra experiment: sound; (i) at stage 10 known; modestly new: exact points, explicit surface containing
  Z, planes, J_8 nonempty); `rounds/R13/STRATEGY.md` (8646af4); M120's brief (`swarm/M120/BRIEF.md`, `BRIEF_NOTES.md`).
- Strategy in short: (ii-a) first, then (i), by recording the pivots of the elimination over Z[params] (low degree,
  so explicit curve lists), never minors; drop one-prime and modular-lift routes; park X58's lanes.
- Memory: one 9 GB cap for all agents' runs (`swarm.slice`, the RAM less 6 GB; lesson in R13 `LESSONS.md`). Give
  concurrent agents shares that sum to at most 9 GB.
- Cluster checkout cleaned 28 Nov (R13 `JOBS.md` NOTE row); `HOWTO.md` checks it before every submission.
- Next free IDs: M121, X59, S2.
- Cluster: nothing queued or running (28 Nov 22:48).
- Watcher: running since 29 Nov 07:3x (background Bash task of this session; restart after every exit). Its patterns:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig'`.

## Waiting for the user

1. No (i) lane until M120 has its curve list (STRATEGY.md), unless the user wants two proof lanes.
2. Later: X58's four lanes (parked; STRATEGY.md says none serves (i) or (ii-a) directly); exact Q-models as tool facts.

## For R13's close

- The graph merge reads every review changed since 7f3423a. The batched short referee of 27 Nov (31c0dfc: M93,
  M107, M108, X43's check, M109) worked under the old rules and already made its graph changes: tell the merge not
  to repeat them. M112 and M115 changed nothing; their `REVIEW.md` only propose graph changes (old format). The
  change to `swarm/X47/REVIEW.md` in 50c48bc is wording only. On top, by the user's decision: M115's three optional
  side facts, M117's list (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`), M112 (AXREPRO checked), M119's review.

## Outside the repository

- The experiments of 27-28 Nov: `~/Code/astra-AX`, `astra-AX0` (copied into `swarm/M112/astra/`,
  `swarm/M115/astra/`), `astra-ultra-AX` (copied into `swarm/M119/lane/`).
