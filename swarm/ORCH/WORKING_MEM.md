# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R13 (`rounds/R13/LANES.md`), opened 28 Nov 21:02, the first
round of the new process; its aim is agreed with the user after M119. R12 was not closed: R13's close merges
everything since commit 7f3423a (named at the top of R13's `LANES.md`).

## Now (29 Nov 19:40)

- Running: M120 (Fable xhigh, Agent tool, background, cores 0-7, 6 GB; started 29 Nov 07:20; limit 23:30 (extended by
  the user: 21:00 for the 4 h suspend from 15:10, then 23:30); continued by fresh agents from 10:10 (accidental stop) and from 19:40 (the
  session ended; the workstation rebooted ~19:22); agent ID in `swarm/.state/M120.agent`): (ii-a) at every real
  (h0, g0), including its part (c), the second exporter (no X59: the user, 29 Nov). After its report (19:50, top of
  `swarm/M120/NOTES.md`) the user extended the limit to 23:30 and allowed work on (i) in M120 (19:47). When the user says
  their usage is at 90% (or at 23:30): send M120 "wrap up": final `result.md`, sync, the lane ENDS (no resume; the
  user, 29 Nov). Then the referee (`rules/REFEREE.md`) in a later session; the pending jobs' results go to a referee too.
- M120's cluster jobs: `rounds/R13/JOBS.md`. The Singular route (UNIVPURE7B, UNIVCERT7B, UNIVCERT7) duplicates the
  LUCERT jobs: cancel them only if they block more urgent jobs (the user, 29 Nov 21:1x), e.g. LUPROBE21 (1.3 TB,
  after MODELA) or LUCERT20B waiting for memory (4 TB per user). Keep UNIVPURE7 (second engine for degree 19).
- Done 28 Nov: M112/AXREPRO check (29caeb2, ACCEPTED, relative to one exporter); M119 (ad36c71,
  the user's ultra experiment: sound; (i) at stage 10 known; modestly new: exact points, explicit surface containing
  Z, planes, J_8 nonempty); `rounds/R13/STRATEGY.md` (8646af4); M120's brief (`swarm/M120/BRIEF.md`, `BRIEF_NOTES.md`).
- Strategy in short: (ii-a) first, then (i), by recording the pivots of the elimination over Z[params] (low degree,
  so explicit curve lists), never minors; drop one-prime and modular-lift routes; park X58's lanes.
- Memory: one 9 GB cap for all agents' runs on the workstation (`HOWTO.md`, Agents).
- Cluster checkout cleaned 28 Nov (R13 `JOBS.md` NOTE row); `HOWTO.md` checks it before every submission.
- Next free IDs: M121, X59, S2.
- Watcher: restarted 29 Nov 19:4x (background Bash task of this session; restart after every exit). Its patterns:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig'`.

## Waiting for the user

0. Lessons dropped (29 Nov); the user's rule edits remove them (uncommitted at 15:0x). Leftovers flagged to the user:
   COMMON "Where things are" (two lines), `rules/close/RECORD_REFEREE.md` line 4, K numbers in `rules/CLUSTER.md`.
1. No separate (i) lane until M120 has its curve list (STRATEGY.md), unless the user wants two proof lanes; M120
   itself may work on (i) (the user, 29 Nov 19:47).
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
