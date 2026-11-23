Last updated 2026-11-22 19:58 by the orchestrator (Claude Opus 5.5)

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

## State (11-22 15:11 EST)

- One orchestrator only: this session again (the user, 22 Nov 15:10); the parallel session (mhd-f1) has ended. Its
  referees of M70 and M71 finished and are committed (8423c7e); its M72 prior-art check left PRIOR_ART.md only
  (recommendation: do not launch as posed; chart B liftable, ~1e2 core-h, does not change Theorem 1's status; a
  MISSION.md for the reduced lane needs a fresh agent if the user wants it).
- Theorem 1 (vacuum, stellarator-symmetric, elliptic axis) is now ACCEPTED as an implication (M71); what it still
  needs: (AX) on its scope: (i) on Z inside D_ell (container: E_T, dd5bb762; E_T components of degree >= 126 mod p),
  (ii-a) first target (mod 65521 on the whole plane, CLAIM; 65519 running), everything over Q.
- Cluster: M70's seven jobs (30083787-30083793: ET_LINES, ET_PLANES, ET_H0; outcomes need a cluster-result check
  before the graph changes; ET_H0 [1] would give (AX)(i) on h0 = 0) and M61/IIA10W 65519 (29972586, latest about 01:00
  EST 23 Nov). Watcher: Monitor (30 min, re-arm), `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-|
  M67-cenq-[0-9]'`; background bash watchers die with exit 144 since 22 Nov 11:30.
- X41 resumed 16:21 (the user): custom message `swarm/.state/X41.resume_msg1.txt` (aim: Gamma11 over all (h0, g0); no
  stopping at local limits; cluster requests allowed), via `swarm/.state/X41.resume.sh` (detached; then the launcher's
  continue loop up to 30 turns while result.md is absent; turn 1's file is `result_turn1.md`). Monitor by PID (kill -0),
  never by pgrep -f (it matches the monitor's own command). Rule added (the user): runs stopped by local limits are not
  results (`rules/LANE.md` 4, the Codex launcher's messages; K74).
- Session restarted about 18:00 (usage limit): the Fable and Opus panelists could not be resumed (no transcripts)
  and were relaunched; Astra's answer committed (073a490). X41 is productive (wrapper PID 545915) and filed five
  cluster requests, then two more (seven in all): all submitted 19:58 (16 jobs, 30118761-30118777; SUB rows; their
  outputs are in the cluster checkout's swarm/X41/runs/ and cluster/out/: copy back with cluster_out.py when done).
- M61: resume after 65519 answers (or now on the 65521 answer, if the user prefers), then its referee.
- Round 10 so far: M68, M69, X41 prior-art only (X41's re-aimed brief kept); M70, M71 refereed; M67/CENQ checked
  (`swarm/M67/REVIEW.md`). M69's attempts line and K64's mechanism go to the next referee or the close.
- Idea panel on (i) (the user, 22 Nov 15:46): a dossier writer (Opus xhigh) writes `rounds/R10/panel/DOSSIER.md`;
  then three panelists independently: Fable (Agent, model fable), Opus (Agent), Astra (`codex exec`, gpt-6-astra ultra,
  detached, `-o rounds/R10/panel/answer_astra.md`); answers `rounds/R10/panel/answer_<model>.md`; then filter against
  the attempts ledger and bring the user a shortlist. Dossier committed (64f252e); panelists running since 16:04:
  Fable (cores 0-3), Opus max (cores 4-7), Astra (cores 16-19, detached; `swarm/.state/panel_astra.*`). Note: round 8's Fable panel answer already had S_536 (M68 repeated
  it).
- The close's open questions decided (the user, about 15:30): rule edits done (26fa508); Q2 kept; the batch referee
  of M68, M69, M73 + the Theorem G implication facts + 11bdaf28's exporter link committed (7ea68cb).
- Next free IDs: M74, X42 (`swarm/ORCH/codex_lane.sh` accepts X1..X50).
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go. `mit_normal` showed week-long
  start estimates on 20 Nov; `mit_preemptable` starts fast but restarts long jobs from scratch.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Git-ignored by explicit paths (`.gitignore`): M31's exports
`runs/i3_L10.json` (sha256 d098f96d...), `runs/iia_L10.json` (589e1d85...; both regenerated by qexp, hashes recorded in
M41 NOTES, M52 REVIEW, M57 `rerun.sh`) and eliminations `runs/i3_L10_elimA.txt` (08072f6e...), `runs/i_h0_L9_elimA_nr2.txt`
(95f4754d...); `runs/cert_iib_*.slp` (written by `verify_iib.sh` from the committed `cert/*.xz.part*`). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
