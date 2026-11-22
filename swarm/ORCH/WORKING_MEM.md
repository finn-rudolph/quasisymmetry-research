Last updated 2026-11-22 00:47 by the orchestrator (Claude Opus 5.5)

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
- X38 refereed and committed (1ace8ba); its reduce logs copied into the record.
- X39 and M64 refereed and committed (0c4cf23). M61/IIA10W running (65519: 4 h 47 at 18:03, 36.9 GB; 65521 restarted
  14:40; caps about 12:40 and 14:00 on 22 Nov); watcher running (`WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3|
  M41-CEN3| X38-'`).
- X40 refereed and committed: Theorem 1 accepts (AX) at any finite stage and its analytic version (c288533e
  supersedes 80cae07b; 71997388, f785685f; X38's stage-11 plane counts). Restriction to elliptic crossings waits for
  M65's referee.
- M66 (I16: the non-symmetric obstruction; Fable max, cores 8-11) launched 00:46 (the user's go 00:24).
- The user (00:47, going to sleep): the orchestrator decides lane 1 itself (after M65's referee), without waiting for
  confirmation. Lane 3 waits for M61's answer and the user; lane 2 held.
- Lanes 1-3 proposed to the user 00:35 (four functionals I24/U12; the fifth functional I26/U11; singular fibres at s0 = 0
  I27): the user asked to decide with the running results: lane 1 after M65's referee (only the quadruple of the
  four constant-coefficient functionals is open: M65 certified real TRIPLE zeros), lane 3 after M61's 65521 answer
  (at the latest about 14:00 EST), lane 2 held.
- M65 ((AX)(i) over R: elliptic scope g(g - 4h + 4s) > 0 to verify first; Fable max, cores 12-15) and X40 (obstruction
  off the crossing, Fuchsian degeneration in a0; the analytic version (AX)(i)^an; Astra ultra, cores 4-7) launched
  20:12 on the user's go. Next free IDs: M67, X41 (codex_lane.sh accepts X1..X40: extend its list before X41). Still
  offered: the non-symmetric sector (I16), (ii-a) over Q after M61, closing round 9; M64's referee suggests I22, I24.
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go. `mit_normal` showed week-long
  start estimates on 20 Nov; `mit_preemptable` starts fast but restarts long jobs from scratch.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
