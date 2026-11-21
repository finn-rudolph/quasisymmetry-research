Last updated 2026-11-21 18:03 by the orchestrator (Claude Opus 5.5)

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`, `rules/COMMON.md`, `rules/REFEREE.md`. Files: `INDEX.md`. Current round:
`rounds/CURRENT` (R9). Lanes and open items: `rounds/R9/LANES.md`; ideas and the ledger of unexplained regularities:
`rounds/R9/IDEAS.md` (later: `rounds/R10/IDEAS.md`); results: the knowledge graph (`swarm/sw facts render --index`,
full `render`); lessons: `knowledge/INDEX.md`; round 8's record: `rounds/R8/RESULTS.md`.

## Fresh session: first steps

1. `git log --oneline -20`; read this file, `rounds/R9/LANES.md`, `rounds/R9/IDEAS.md`, `swarm/sw facts render`
   (full), the tail of `rounds/R9/JOBS.md`, `IDEAS.md` Sec. 2 "Decisions" (the process as decided with the user).
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. The login drops often; if denied, ask the user
   for `! ssh engaging true`. Outcomes of finished jobs: `swarm/ORCH/cluster_out.py <lane>/<request> <ids> -o <dir>`
   (drafts the OUT row; then `--meaning "..." --append`).
3. The watcher: restart it after every notification (if jobs run): `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_|
   M41-cen3| M41-CEN3| M47-G4pts| M49-OCERT| M31-LDvD| M55-| M47-G4solve| M37-' bash swarm/ORCH/watch_cluster_local.sh`
   (background; restart after every notification).

## State (21 Nov 11:04)

- Lanes (`rounds/R9/LANES.md`): M61 ((ii-a) chart AN by weighted F4; Opus max, cores 0-3) paused 14:55 until
  M61/IIA10W answers: then resume it by SendMessage (its agent) or as a fresh Claude lane from `swarm/M61/NOTES.md`. M62 and M63
  ended and refereed (committed). X38 ((AX)(i), plane h0 = 3 by stage-11 certificates; Astra ultra, cores 8-11) idle
  since 10:16, waiting for its cluster campaign; to resume it use `codex exec resume <thread>` with a custom message
  (as at 09:46, `swarm/.state/X38.resume_msg.txt`; the launcher exits when result.md exists). Then referee X38.
- Two lane slots free. Candidates told to the user (21 Nov), not yet chosen: (ii-a) first target from the five
  constant functionals (I17); the obstruction count at non-symmetric axis jets (I16; (AXG_10), Theorem G); I14 (exact
  identity for the (AX0) pipelines, Opus, short). The user asked whether the X38 plane decides (i): no (one plane,
  stage 11, mod p; no route to all parameters); recommended letting the running steps finish, no all-parameter
  campaign on this route.
- X38: the closure residual (degree 2318) is 2317 genuine common points of the three certificates, all on the conic
  48 g s = (g - 24)(g + 42) of h = 3 (i.e. 16 h g s = (g - 8h)(g + 14h)); the plane is OPEN until (i) holds on the
  conic. The user (18:00, "resume") : X38 resumed 18:03 (`swarm/.state/X38.resume_msg3.txt`) for a local weighted run
  on the conic at the certificate primes; then referee X38.
- Session restart at about 16:00 (orchestrator process ended): M64's referee was stopped mid-review and resumed by
  SendMessage 18:02; X39's referee finished (uncommitted, shared files): commit both reviews together after M64's.
  The cluster login dropped: asked the user for `! ssh engaging true`. M61/IIA10W (29972585/6) state unknown since
  15:27; watcher not running: restart with `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-'`.
- The user (13:35): exploring the ideas of `IDEAS.md` is worth more than further mod-p / plane computations (they do
  not settle a statement in full strength); let the running jobs finish, start no new campaigns of that kind. Two
  exploration lanes agreed: X39 (I1 + I15: is the obstruction a derivative of lower-stage conditions along the axis /
  symmetry line; do the essential conditions close as a finite ODE system? Astra ultra, cores 4-7) and M64 (U3 / I9 /
  I19 monomial pivots -> a grading removing a parameter; then U2 / I8 why stage 10 decides; Fable max, cores 12-15).
  Both launched 14:08. X39 ended 15:10, M64 ended 15:35; their referees (Opus xhigh, cores 4-7 and 12-15) run in
  parallel and edit shared files (graph, knowledge, IDEAS): review both diffs together. Next free IDs: M65, X40.
  message `swarm/.state/X39.resume_msg.txt`; the launcher exits when result.md exists). Next free IDs: M65, X40.
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go. `mit_normal` showed week-long
  start estimates on 20 Nov; `mit_preemptable` starts fast but restarts long jobs from scratch.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
