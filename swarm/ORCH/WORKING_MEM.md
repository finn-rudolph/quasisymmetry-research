Last updated 2026-11-20 20:51 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`, `rules/COMMON.md`. Files: `INDEX.md`. Current round: `rounds/CURRENT` (R9).
Lanes and the open items of round 8: `rounds/R9/LANES.md`. Results: the knowledge graph (`swarm/sw facts render
--index`, full `render`; files `knowledge/graph/`); round 8's refereed record:
`rounds/R8/RESULTS.md` (round 8 closed 20 Nov 09:20; its files are frozen).

## Fresh session: first steps

1. `git log --oneline -20`; read this file, `rounds/R9/LANES.md`, `swarm/sw facts render` (full), the tail of
   `rounds/R9/JOBS.md`.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` (if denied: ask the user for `! ssh engaging true`);
   sweep with `sacct -S 2026-11-20T08:00 -X -n -o JobID,JobName%42,State,Elapsed,End`; log outcomes in R9's JOBS.md.
3. Start the watcher: `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| M47-G4pts| M49-OCERT| M31-LDvD| M55-|
   M47-G4solve| M37-' bash swarm/ORCH/watch_cluster_local.sh` (background; restart after every notification and after
   a round change; it also fires when the last job leaves the queue).

## State (20 Nov 14:18)

- Round 9 opened 20 Nov 09:20 at the user's request; no lane running. Next: plan round 9 with the user from the open
  items in `rounds/R9/LANES.md` (A: finishing round 8's work; B: candidate lanes; C: housekeeping). New lanes only by
  the user's choice (brief, prior-art check, launch). Next free IDs M61, X38.
- Carried over: M52, stopped, waiting for IIA10 chart AN (R9 LANES item A1).
- Governance (the user, 20 Nov), all in the rules (`IDEAS.md` Sec. 2, "Decisions"): no hard size limits; cleanup
  cycles at each round's close; `knowledge/` (bb26c1a); the knowledge graph replaces STATUS.md (119 facts, `swarm/sw
  facts`; only the orchestrator edits it, from referees' and cluster-result checks' graph changes; `check` before
  every commit); `swarm/ORCH/cluster_out.py` drafts OUT rows (21 offline tests). When the cluster login is back:
  first live run read-only on 29682733 (M52/IIA10, `-o M52/IIA10_65519_B --dest <scratch>`) and compare with its R8
  row. M52's referee decides the lesson held back in `knowledge/review_log.md`.
- Models: Fable usage limit until 22 Nov 04:00 (America/New_York). Fable and Astra only for structural, explanatory
  and formulation lanes (R9 LANES B1; `rounds/R10/IDEAS.md`); Opus max for the rest; referees and checks Opus xhigh.
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go.

## Cluster jobs (rows in `rounds/R9/JOBS.md`)

None running. M48/C10SYM chart AN and M52/IIA10 plane chart AN: no answer at the cap; M52's 65519 run cancelled
(the user). M48's cluster-result check done and applied (d9f78fc). M52 finished (d559c77); running: the joint referee
of M52 + M41 CEN3 + AXP2b (R9 LANES A1), writing `swarm/M52/REVIEW.md` with graph changes, knowledge changes (incl.
the held-back M52 lesson), ideas (M52's N1, N2, O1-O3). Then: apply them, copy ideas into `rounds/R9/IDEAS.md`.
OUT rows: `swarm/ORCH/cluster_out.py` (live-tested 20 Nov).
- Strip cluster paths and user names from copied logs with
  `sed -E 's#/home/[^ ]*#~#g; s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g'`.
- Large outputs over 2 MB (M31, M37 runs; certificates in `swarm/M5x/work/`; M55's link-1 certificates on the cluster
  in `~/orcd/scratch/orch/out/M55/L1CERT`) stay out of git on purpose.
