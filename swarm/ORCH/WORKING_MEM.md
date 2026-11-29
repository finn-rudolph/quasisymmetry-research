# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R13 (`rounds/R13/LANES.md`), opened 28 Nov 21:02, the first
round of the new process; aim to be agreed with the user. R12 was not closed: R13's close merges everything since
commit 7f3423a (named at the top of R13's `LANES.md`). Lessons go to `rounds/R13/LESSONS.md`.

## Now

- Lanes: none running. Next free IDs: M119, X59, S2.
- Cluster: nothing queued or running (28 Nov 21:02).
- Watcher: stopped since 28 Nov (reaped when memory ran low); restart only when the user says so. Its patterns:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig'`.

## Waiting for the user

1. The astra-AX result (M112, `swarm/M112/REVIEW.md`; its rerun M112/AXREPRO passed): new, exact (ii-a) first target
   at L = 15 off an implicit exceptional set. Into the graph at R13's close?
2. Candidate lane: make the exceptional set explicit, then settle h0 = 0 (closes the (ii-a) first target at finite
   stages; Theorem 1's container form unconditional).
3. The (AX_p) experiment (`~/Code/astra-AXp/PROOF.md`, unchecked): a short check, or resume its thread on (i), (ii-a)?
4. For the graph merge: M115's three optional side facts; M117's 45 results not yet in the graph
   (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`).
5. Later: X58's four proposed lanes (`swarm/X58/strategy.md`); exact Q-models as tool facts; the unused Stacks mirror
   in `external/` (59 MB) can be deleted.

## For R13's close

- The graph merge reads every review changed since 7f3423a. The batched short referee of 27 Nov (31c0dfc: M93,
  M107, M108, X43's check, M109) worked under the old rules and already made its graph changes: tell the merge not
  to repeat them. M112 and M115 changed nothing; their `REVIEW.md` only propose graph changes (old format). The
  change to `swarm/X47/REVIEW.md` in 50c48bc is wording only. M117's list comes on top.

## Outside the repository

- The user's own experiment: `~/Code/astra-ultra-AX` (Astra at ultra effort; the user said it reached (AX)(i)
  generically at stage 10 in 40 min). The user will report back; nothing to do until then.
- The three experiments of 27-28 Nov: `~/Code/astra-AX`, `astra-AX0`, `astra-AXp` (logs next to them). The first two
  are copied into `swarm/M112/astra/` and `swarm/M115/astra/`; astra-AXp's `PROOF.md` exists only in its directory.
