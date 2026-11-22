Last updated 2026-11-22 14:16 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`, `rules/COMMON.md`, `rules/REFEREE.md`. Files: `INDEX.md`. Current round:
`rounds/CURRENT` (R10). Lanes and open items: `rounds/R10/LANES.md`; ideas and the ledger of unexplained regularities:
`rounds/R10/IDEAS.md`; results: the knowledge graph (`swarm/sw facts render --index`, full `render`); lessons:
`knowledge/INDEX.md`; round 9's record: `rounds/R9/RESULTS.md`.

## Fresh session: first steps

1. `git log --oneline -20`; read this file, `rounds/R10/LANES.md`, `rounds/R10/IDEAS.md`, `swarm/sw facts render`
   (full), the tail of `rounds/R10/JOBS.md`, `IDEAS.md` Sec. 2 "Decisions" (the process as decided with the user).
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. The login drops often; if denied, ask the user
   for `! ssh engaging true`. Outcomes of finished jobs: `swarm/ORCH/cluster_out.py <lane>/<request> <ids> -o <dir>`
   (drafts the OUT row; then `--meaning "..." --append`).
3. The watcher: restart it after every notification (if jobs run): `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_|
   M41-cen3| M41-CEN3| M47-G4pts| M49-OCERT| M31-LDvD| M55-| M47-G4solve| M37-' bash swarm/ORCH/watch_cluster_local.sh`
   (background; restart after every notification).

## State (11-22 09:50 EST)

- Round 9 closed (the user, 22 Nov); round 10 opened with no lane chosen (`rounds/R10/LANES.md`: A finishing M61, B
  the IDEAS review's shortlist of five exploration lanes, C housekeeping). Record `rounds/R9/RESULTS.md` refereed.
- Paused: M61 until M61/IIA10W answers (29972585 at 65521, latest about 14:00 EST 22 Nov; 29972586 at 65519, latest
  about 01:00 EST 23 Nov); then resume M61 (SendMessage or a fresh lane from `swarm/M61/NOTES.md`; its logs now go to
  `rounds/R10/cluster_out/M61_IIA10W/`, not R9's), then its referee (it also enters M61's new ideas in R10 from I34).
- Cluster: M67/CENQ (quadruple census at 15 primes, 30083360-30083376; the user's go 13:40), M70's seven jobs
  (30083787-30083793; ET_LINES, ET_PLANES, ET_H0) and M61/IIA10W 65519 run. M61/IIA10W 65521: plane chart AN UNIT
  (13:42; OUT row): the (ii-a) first target mod 65521 on the whole plane (CLAIM). Running: the prior-art check of
  M72 ((ii-a) first target over Q by K67; cores 12-15; the user's go 14:08).
  Watcher: `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]'` (the prep job and the
  sentinel M67-cenqdone are watched); restart it after every notification. When CENQ is done: OUT rows via
  cluster_out.py, then a cluster-result check (Opus xhigh) before anything changes the graph or IDEAS U5/I24.
- Round 10 (understanding first, aimed at (i) on Z): prior-art checks M68, M69, X41 done, none launched (M68: monodromy
  S_536, Z's container is pi(E_T); M69: conic an artefact; X41: local only, re-aimed brief kept). M70 ended (E_T;
  result.md); its referee runs (cores 4-7); its cluster outcomes go through a cluster-result check. Cluster requests as it needs them
  (the cluster is free, only the user's fair share shrinks: `rules/CLUSTER.md`, the user, 22 Nov). M71 ended 14:15, its
  referee runs (cores 8-11) (trust base: M25 read where Theorem 1 uses it; narrower scope plus Fact E in full (M35 not in
  scope); its referee splits 7a77245e into the part Theorem 1 uses and the rest (the user, 22 Nov). After M61/IIA10W answers: propose the
  (ii-a) first target over Q (K67 lift of chart L = 0, and chart AN if M61 gives [1]) to the user (agreed to decide
  then). X41's re-aimed brief kept, not launched. M69's
  attempts line and K64's mechanism go to the next referee or the close.
- Waiting for the user: the process check and the close's open questions (reported 22 Nov):
  six small rule proposals of the graph cleanup (kill-by-PID to COMMON; ORCH close order draft -> cleanups -> record
  referee; "superseded" in the cleanup table; prior-art check without a lane; model policy stated once; review_log row
  in ORCH "Lessons"); Q2 (8fed9423) restated to Theorem 1's scope?; Theorem G under Prop. Z and G* odd weight as
  implication facts?; graph README sentence for "in outline" footing; 11bdaf28's exporter link (minutes, M62's
  `harm_gen.py`); untracked large M31 json files (git-ignore?).
- Next free IDs: M73, X42 (`swarm/ORCH/codex_lane.sh` accepts X1..X50).
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go. `mit_normal` showed week-long
  start estimates on 20 Nov; `mit_preemptable` starts fast but restarts long jobs from scratch.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
