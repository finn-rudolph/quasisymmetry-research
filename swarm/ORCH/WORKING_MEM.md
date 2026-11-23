Last updated 2026-11-22 23:03 by the orchestrator (Claude Opus 5.5), at the hand-over to a fresh orchestrator

# Orchestrator working memory

Rules: `rules/ORCH.md`, `rules/CLUSTER.md`, `rules/COMMON.md`, `rules/REFEREE.md`. Files: `INDEX.md`. Current round:
`rounds/CURRENT` (R10). Lanes and open items: `rounds/R10/LANES.md`; ideas and the ledger of unexplained regularities:
`rounds/R10/IDEAS.md`; results: the knowledge graph (`swarm/sw facts render --index`, full `render`); lessons:
`knowledge/INDEX.md`; round 9's record: `rounds/R9/RESULTS.md`.

## Fresh session: first steps

1. `git log --oneline -30`; read this file, `rounds/R10/LANES.md`, `rounds/R10/IDEAS.md`, `swarm/sw facts render`
   (full), the tail of `rounds/R10/JOBS.md` and `rounds/R10/BULLETIN.md` (X41's ASK lines), `IDEAS.md` Sec. 2.
2. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. The login drops often (then: ask the user for
   `! ssh engaging true`). Before every submission: `git push`, then on the cluster `cd ~/orcd/scratch/orch/mhd &&
   git pull -q --ff-only origin swarm`. Outcomes: `swarm/ORCH/cluster_out.py <lane>/<request> <ids> [-o <dir under
   ~/orcd/scratch/orch/out/>]` drafts the OUT row; then `--meaning "..." --append`. Answer files that a lane needs:
   scp them into `rounds/R10/cluster_out/<lane>_<request>/` and post an ORCH INFO line (`swarm/sw post ORCH INFO ...`).
   ssh commands that take long: give them `timeout 200` and wait; never start a second copy of a submission.
3. Watching: background bash watchers die (exit 144) since 22 Nov 11:30. Use the Monitor tool (at most 30 min, re-arm
   on expiry): cluster `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]' bash
   swarm/ORCH/watch_cluster_local.sh` (fires on a job leaving the queue or a new ASK line); a detached lane by
   `while kill -0 <PID>; do sleep 60; done` (never `pgrep -f`: it matches the monitor's own command line).
4. Codex lanes are launched detached (`setsid nohup ... & disown`), because the harness kills long background tasks.

## State at the hand-over (11-22 23:03 EST)

- Round 10 runs (opened 22 Nov). Theorem 1 is ACCEPTED as an implication (M71). Open for it: (AX)(i) on Z inside
  D_ell (container E_T: dd5bb762; E_T components of degree >= 126 mod p: 29d8475f), the (ii-a) first target (CLAIM mod
  65521 on the whole plane; 65519 running), everything over Q. The user's aim: understanding first, aimed at (i).
- **Running lane X41** (Astra, cores 12-15): resumed 16:21 with `swarm/.state/X41.resume_msg1.txt` (aim: Gamma11 over
  all (h0, g0); never stop at local limits; cluster requests allowed), via `swarm/.state/X41.resume.sh` (wrapper PID
  545915: one custom turn, then `codex_lane.sh` continue loop up to 30 turns while `swarm/X41/result.md` is absent;
  turn 1's record is `result_turn1.md`). Productive: CLAIMs "conditional Gamma11 finite", four guard ratios empty, S9
  monodromy. It files many cluster requests; the cluster is free (the user's rule): submit each, with a SUB row.
  - **Pending X41 asks (21:28-21:31, not yet handled):** (a) return the latest completed RUR checkpoints (k512/k1024,
    manifests and parts) and the log of job 30126901 (cluster checkout `swarm/X41/runs/`, out/X41/X41-rurnewton.txt);
    (b) job 30126901 may fail at k1024 on Python's 4300-digit limit: check its log; if it failed, submit the recovery
    wrapper `bash swarm/X41/cluster/run_rur_lift_safe.sh` (same resources: 1 core, 16G, 12 h); (c) new request
    `X41/sigma11_module_Q` (1 core, 16G, 48 h; commands in `swarm/X41/cluster/README.md`)): submit; (d) `X41/sigma11_norm9_exact`
    (ASK after the hand-over note; its README section): submit.
  - X41's jobs (SUB rows in `rounds/R10/JOBS.md`): 30118761-30118777 (16 jobs; candidate and regular plane mod p
    answered 20:04, OUT rows; the rest run), 30124347-8 (affine modular), 30126901 (RUR Newton), 30128791 (T-branch).
    Their outputs sit in the cluster checkout's `swarm/X41/runs/` and `swarm/X41/cluster/out/`.
  - When X41 ends: its referee (Opus xhigh), which also checks its cluster outcomes.
- **Idea panel on (i)** (`rounds/R10/panel/`): dossier (64f252e); answers of Astra (073a490: certified real atlas of
  E_T with obstruction zeros; elliptic Positivstellensatz) and Opus (9a8dc75: one plane section of E_T, lifted along h
  by Newton, decides every plane mod p; certified real arcs of E_T; (R) one stage up as an identity). **Fable**: answer PARTIAL,
  committed (`answer_fable.md`, marked so; routes: exactness by reduction mod p (integrality lemma); an explicit curve
  containing Z (pair locus, irreducibility of {F1 = 0} by cycle types; first test unfinished); Galois orbits of one
  triple-zero scheme; its Sec. 7 lists what it still meant to do). Its agent (id a860496daba31eadc) can be resumed by
  SendMessage to finish; otherwise go on: filter the three answers against `knowledge/attempts.md` and the dossier's
  Sec. 4 and bring the user a shortlist of exploration lanes. Note: Opus's and Astra's first routes overlap (E_T's real arcs); Opus route 1
  needs M70/ET_PLANES P31's E_T points.
- **Cluster, M70** (lane ended and refereed): ET_LINES L43, L31; ET_PLANES P31; ET_H0 65521, 65519, control run.
  P43 OUT OF MEMORY at 398 GB (21:05, OUT row). Outcomes need a cluster-result check (Opus xhigh) before the graph
  changes; ET_H0 `[1]` would give (AX)(i) on h0 = 0 via M40 Thm 2. When ET_PLANES P31 answers: launch the short lane
  from `swarm/M73/MISSION.md` (the user's go: stage-10 test at P31's E_T points; update the brief's inputs first).
- **Cluster, M61**: IIA10W 65519 (29972586, latest about 01:00 EST 23 Nov). When it answers: OUT row, then resume M61
  (fresh lane from `swarm/M61/NOTES.md` RESUME HERE; logs go to `rounds/R10/cluster_out/M61_IIA10W/`), then its referee.
- Round 10 decisions so far (the user): M68, M69, M72, M73 not launched (their checks answered or walled the
  questions; batch referee of M68, M69, M73 committed 7ea68cb); X41 launched and resumed; M70, M71 run and refereed;
  no second-plane campaign; I25(c) closed; I41 dropped; rule edits (26fa508); the patience rule for lanes (5523f11;
  K74); Q2 kept as stated.
- Housekeeping noted: `rounds/R10/IDEAS.md` I3 says "being tried by X41"; K67 could name X38's h-degree wall (optional).
- Next free IDs: M74, X42 (`swarm/ORCH/codex_lane.sh` accepts X1..X50).
- Cancelling or otherwise destroying cluster jobs: only on the user's explicit go.

## Large files outside git

About 9.7 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Git-ignored by explicit paths (`.gitignore`): M31's exports
`runs/i3_L10.json` (sha256 d098f96d...), `runs/iia_L10.json` (589e1d85...; both regenerated by qexp, hashes recorded in
M41 NOTES, M52 REVIEW, M57 `rerun.sh`) and eliminations `runs/i3_L10_elimA.txt` (08072f6e...), `runs/i_h0_L9_elimA_nr2.txt`
(95f4754d...); `runs/cert_iib_*.slp` (written by `verify_iib.sh` from the committed `cert/*.xz.part*`). Strip cluster paths and user names from copied logs
(`rules/CLUSTER.md`).
