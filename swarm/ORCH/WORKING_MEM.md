Last updated 2026-11-20 12:42 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`, `rules/COMMON.md`. Files: `INDEX.md`. Current round: `rounds/CURRENT` (R9).
Lanes and the open items of round 8: `rounds/R9/LANES.md`. Results: `rounds/R9/STATUS.md`; round 8's refereed record:
`rounds/R8/RESULTS.md` (round 8 closed 20 Nov 09:20; its files are frozen).

## Fresh session: first steps

1. `git log --oneline -20`; read this file, `rounds/R9/LANES.md`, `rounds/R9/STATUS.md`, the tail of
   `rounds/R9/JOBS.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` (if denied: ask the user for `! ssh engaging true`);
   sweep with `sacct -S 2026-11-20T08:00 -X -n -o JobID,JobName%42,State,Elapsed,End`; log outcomes in R9's JOBS.md.
3. Start the watcher: `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| M47-G4pts| M49-OCERT| M31-LDvD| M55-|
   M47-G4solve| M37-' bash swarm/ORCH/watch_cluster_local.sh` (background; restart after every notification and after
   a round change; it also fires when the last job leaves the queue).

## State (20 Nov 12:42)

- Round 9 opened 20 Nov 09:20 at the user's request; no lane running. Next: plan round 9 with the user from the open
  items in `rounds/R9/LANES.md` (A: finishing round 8's work; B: candidate lanes; C: housekeeping). New lanes only by
  the user's choice (brief, prior-art check, launch). Next free IDs M61, X38.
- Carried over: M52, stopped, waiting for IIA10 chart AN (R9 LANES item A1).
- Governance (the user, 20 Nov): decisions in the rules (`IDEAS.md` Sec. 2, "Decisions"); no hard size limits;
  cleanup cycles at each round's close. Done: R9 STATUS restructured (4f51d93); `knowledge/` migration (bb26c1a).
  Running: the STATUS -> knowledge-graph migration (Opus max, started 12:41): `knowledge/graph/*.md` (TOML front
  matter), `swarm/facts.py` + `swarm/test_facts.py`, `swarm/sw facts`, map and render in the scratchpad. Then a
  fresh Opus xhigh check (rendered overview = STATUS.md; checks work, incl. a test revocation); then switch the rules
  (STATUS generated; per-round copies end; template; COMMON "Last updated" exception for fact files) and commit.
  Open after that: the OUT-row script (decision g). M52's referee decides the lesson held back in
  `knowledge/review_log.md`.
- Models: Fable usage limit until 22 Nov 04:00 (America/New_York). Fable and Astra only for structural, explanatory
  and formulation lanes (R9 LANES B1; `rounds/R10/IDEAS.md`); Opus max for the rest; referees and checks Opus xhigh.
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go.

## Cluster jobs running and what to do when they answer (rows in `rounds/R9/JOBS.md`)

All on mit_preemptable (a preemption restarts from scratch). msolve's log stays empty while it runs (buffered).
- M52 IIA10 plane chart AN: 65521 (29648037, msolve cap about 19:00 on 20 Nov) and 65519 (29771257, started 08:31).
  Both `[1]`: copy the logs to `rounds/R9/cluster_out/M52_IIA10/` (R8 is frozen; earlier logs in R8's), a fresh
  Opus max agent finishes M52 per its `NOTES.md`, then the joint referee of R9 LANES item A1 (it also serves as the
  cluster-result check), then STATUS (AX)(ii-a). If 65521 gives no answer: tell the user (the 65519 job is then likely wasted; cancelling needs the
  user's go).
- M48 C10SYM chart AN 29629338 ((AX0)(i), 65521; msolve cap about 13:30 on 20 Nov). If `[1]`: submit AN at 65519
  (`gen10.sh 65519`, target C10_65519_AN.ms); after both primes, a cluster-result check writes the addendum to
  `swarm/M48/REVIEW.md`, then the conditional STATUS text there.
- Strip cluster paths and user names from copied logs with
  `sed -E 's#/home/[^ ]*#~#g; s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g'`.
- Large outputs over 2 MB (M31, M37 runs; certificates in `swarm/M5x/work/`; M55's link-1 certificates on the cluster
  in `~/orcd/scratch/orch/out/M55/L1CERT`) stay out of git on purpose.
