# Index

Research project: an exact quasisymmetric MHD equilibrium, or a proof that none exists. Worked on by AI agents
("lanes") coordinated by an orchestrator; branch `swarm`.

## Start here

| File | What | Who reads it |
|---|---|---|
| `PROBLEM_STATEMENT.md` | goal, equations, acceptance tests for a candidate, references in `refs/` | everyone |
| `rules/COMMON.md` | rules for every agent in the repository: where things are, git, evidence levels, pitfalls that silently falsify results, standards, lessons, running code | everyone in the repository |
| `rules/LANE.md` | lanes in the repository: status line, inbox, time limit, cluster requests, `result.md` | lanes |
| `rules/INDEPENDENT_LANE.md` | rules of an independent lane, copied into its directory as `RULES.md` | independent lanes |
| `rules/BRIEF_INDEPENDENT.md`, `rules/BRIEF_REPO.md` | brief writers for independent lanes and for lanes in the repository | brief writers |
| `rules/REFEREE.md` | referee after a lane (soundness and scope; then premise, implications, tools), cluster-result check | referees |
| `rules/ORCH.md` | orchestrator: fresh session, hard limits, a lane's life, a round's life | orchestrator |
| `rules/CLUSTER.md` | MIT Engaging: safety, access, partitions, submitting, msolve settings, after a job, watcher | orchestrator |
| `rules/close/` | prompts for a round's close: `GRAPH_MERGE.md`, `RECORD.md`, `RECORD_REFEREE.md` | closing agents |
| `rules/templates/REVIEW_LANE.md` | brief template for a review lane | orchestrator |
| `swarm/ORCH/HOWTO.md` | the orchestrator's commands (launching, watching, resuming, cluster, rounds) | orchestrator |
| `rounds/CURRENT` | current round, or the last closed round between rounds | everyone |
| [lean-pressure/](lean-pressure/README.md) | the Lean proof of `QS.Rigidity`: an equilibrium that is quasisymmetric on every flux surface of a filling is axisymmetric; [mathematical statement](lean-pressure/statements/Rigidity.md); public copy: finn-rudolph/quasisymmetry-lean | everyone |
| [lean/](lean/README.md) | the Lean proof of the vacuum theorem (N), and the Lean conventions of both packages | Lean lanes |
| [Pressure verification](rounds/pressure-verification/LANES.md) | the Lean work between R24 and R25 (finished) and its [cluster checks](rounds/pressure-verification/JOBS.md) | archive |
| `swarm/sw facts render --index` | what is proved, claimed and open: generated from the knowledge graph `knowledge/graph/` (one file per fact; `README.md` there); `--topic <tag>`, `show <id>` for detail; a snapshot `rounds/R<n>/STATUS.md` is generated at a round's close | everyone |
| `statements/` | clean, self-contained statements of open questions, each with a dictionary to the graph (`README.md`) | brief writers, referees |
| `rounds/<round>/LANES.md` | the round's lanes and next lanes; the last merge commit at the top (from R13) | everyone |
| `rounds/<round>/JOBS.md` | cluster requests and jobs of the round; stripped logs cited as evidence in `rounds/<round>/cluster_out/<lane>_<request>/` | lanes, orchestrator |
| `rounds/<round>/RESULTS.md` | the round's refereed record, "what we understand now" (from R8; review in `RESULTS_REVIEW.md`) | everyone |
| `swarm/ORCH/WORKING_MEM.md` | the orchestrator's current state | orchestrator |
| `IDEAS.md` | parked long-range ideas (archive) | the user |
| `pyproject.toml`, `uv.lock` | the project's Python dependencies, pinned (`uv sync` builds `.venv`) | orchestrator |

## Directories

- `swarm/<ID>/`: one directory per lane, for good (C*, P*: round 1; L*: round 2; M*, X*: from round 3; X* are Codex
  lanes; S*: lanes under special rules set by the user). From round 12: `BRIEF.md` (the brief), `BRIEF_NOTES.md` (the
  brief writer's notes), `NOTES.md` (memory; first line: the status line), `INBOX.md`, `result.md`, `REVIEW.md`
  (the referee's scripts in `review/`), cluster requests in `cluster/README.md`. An independent lane runs in
  `~/Code/lanes/<ID>/`; its collected copy is `lane/` (with `SHA256SUMS.txt`). Until round 12: `MISSION.md` (brief),
  `PRIOR_ART.md` (prior-art check), `QUESTION.md` (a Codex check's question), `theorem.md`. `swarm/sw` is the lanes'
  tool (sync, commit, run, ask, jobs, status, changed; `facts` for the fact graph).
- `swarm/ORCH/`: orchestrator files. `cluster/` (job drivers, `rules/CLUSTER.md`; `index_wave.sh` runs several indices
  in one array task; `submit_<lane>.sh`: the orchestrator's submissions of a lane's requests, M70, M75, M77, X41;
  `m83_recon_more.sh`: M83's Lemma G' reconstruction with more primes), `watch_cluster_local.sh` (watcher: jobs,
  requests, launchers, stale or URGENT status lines), `open_round.sh` (opens the next round; tests of both:
  `test_watch_open_round.sh`),
  `cancel.sh` (cancels, requeues or deprioritises cluster jobs), `cluster_rm.sh` (deletions on the cluster with
  safeguards; both log to `swarm/.state/`), `cluster_out.py` (drafts JOBS.md OUT rows, copies stripped logs; tests
  `test_cluster_out.py`, fixtures `test_data/`), `codex_lane.sh` (Codex launcher of a lane),
  `independent_lane.sh` (launcher of independent lanes outside the repository), `HOWTO.md` (the orchestrator's
  commands); archives: `referee_round2.md`, `referee_round3.md` (referee reports of rounds 2-7, one section
  per lane, cluster addenda), `referee_checks/` (scripts of those referees), `vacuum_U_background.md`,
  `guide_factcheck.md`. The checkpointing msolve driver is M84's: `swarm/M84/cluster/msolve_ckpt.sbatch`
  (`rules/CLUSTER.md`, Submitting).
- `rounds/template/`: templates for a new round's `LANES.md` and `JOBS.md` (`swarm/ORCH/open_round.sh`).
- `rounds/R13/`: round 13 (current): `LANES.md`, `JOBS.md`, `STRATEGY.md` (with its tests in `strategy/`),
  `LESSONS.md` (the round's lessons until 29 Nov, when the user dropped lessons), `cluster_out/`.
- `rounds/R12/`: round 12 (not closed; the last round with `IDEAS.md` and `BULLETIN.md`): `LANES.md`, `IDEAS.md`,
  `BULLETIN.md`, `JOBS.md`.
- `rounds/R11/`: round 11 (closed): `LANES.md`, `IDEAS.md` (with the entries carried over from round 10),
  `BULLETIN.md`, `JOBS.md`, `cluster_out/` (cluster logs cited as evidence); at the close the refereed record
  `RESULTS.md` (+ `RESULTS_REVIEW.md`) and `STATUS.md` (snapshot). Also: `STRATEGY.md` (X44's strategy assessment
  after the two-prime crossing results; its scripts in `strategy/`), `qslib_check/` (the qslib assessment of 24 Nov:
  `INVENTORY.md`, `PROPOSALS.md`).
- `rounds/R10/`: round 10 (closed): `LANES.md`, `IDEAS.md` (with the entries carried over from round 9),
  `BULLETIN.md`, `JOBS.md`, `cluster_out/` (cluster logs cited as evidence), the refereed record `RESULTS.md`
  (+ `RESULTS_REVIEW.md`), `STATUS.md` (snapshot). Also: `panel/` (the round's panel on (AX)(i): a
  dossier, three models' answers with their work directories, the filter's `SHORTLIST.md`), `CHECKS_REVIEW.md` (the
  referee of the checks M74, M77, M78 and the panel filter's checks), `STRATEGY_i.md` (assessment: what it takes to
  settle (AX)(i) and the (ii-a) first target; its test scripts in `strategy/`), `container_theorem.md` (Theorem 1's
  container form, stated and refereed), `algorithms/` (assessment of solver algorithms, `README.md`, and M84's
  `INFRA.md` on msolve master, checkpoints and traces; benchmarks).
- `rounds/R9/`: round 9 (closed): `LANES.md`, `IDEAS.md`, `BULLETIN.md`, `JOBS.md`, the refereed record `RESULTS.md`
  (+ `RESULTS_REVIEW.md`), `STATUS.md` (snapshot), `cluster_out/` (cluster logs cited as evidence).
- `rounds/R8/`: round 8 (closed): `LANES.md`, `STATUS.md`, `BULLETIN.md`, `JOBS.md`, the refereed record
  `RESULTS.md` (+ `RESULTS_REVIEW.md`), `cluster_out/` (cluster logs cited as evidence), `panel/` (a dossier and three
  models' answers).
- `rounds/R1-R7/`: archive of rounds 1-7 (`HISTORY.md` = roster and round sections of the old `swarm/README.md`;
  `BULLETIN.md`; `JOBS.md` = cluster log of rounds 3-7).
- `reports/`: `guide.tex` (the user's long human-readable account and introduction, compiled `guide.pdf`; updated only
  when the user asks), `quasisymmetry.tex`, `quasisymmetric_search.tex` (reports of rounds 1-3, archives).
- `refs/`: the papers (LaTeX sources); pointers in `PROBLEM_STATEMENT.md`.
- `knowledge/`: `graph/`, the fact graph (one file per fact, `layout.toml`, schema in `README.md`). Lessons were
  dropped on 29 Nov (the user); "K<n>" in older texts is a lesson of the old knowledge base, commit 1c3e235
  (`git show 1c3e235:knowledge/INDEX.md`).
- `qslib/`: the shared library (small, essential, tested; built by M39): `README.md` (policy, modules, usage, msolve
  format pitfalls), `msolve.py` (with `msolve_suite.py` and `msolve_passes.jsonl`: the master suite and the admitted
  builds), `weights.py` and `calibrate.py` (guard weights, the line check), `singular.py`, `exact.py`,
  `acceptance.py`, `lanes.py`, `cluster/gen_solve.sh`, `engines/`, `data/`, `tests/`.

## Large files outside git

About 21 GB, each the only copy, all regenerable from git and checkable against recorded hashes, so no backup:
M123's exact certificates for (i) at stage 10: four lines on the cluster (`~/orcd/scratch/orch/out/M123/LINES/<TAG>/`,
7.6 GB; about 3 h of cluster job each) and eight rays on the workstation (`swarm/M123/scratch/lane/cert/`, 3.9 GB;
20-60 min each), hashes in `swarm/M123/result.md` Sec. 1 and `REVIEW.md`; M55's link-1 certificates on the cluster (`~/orcd/scratch/orch/out/M55/L1CERT`, 7.5 GB; about 2 h of cluster jobs;
hashes in `swarm/M55/theorem.md`); M59 1.7 GB, M57 0.3 GB (`rerun.sh` of each runs from a clean checkout, 5-7 h and
about 2 h; manifests in `runs/`); M54, M43, M44 0.2 GB (minutes). Git-ignored by explicit paths (`.gitignore`): M31's exports
`runs/i3_L10.json` (sha256 d098f96d...), `runs/iia_L10.json` (589e1d85...; both regenerated by qexp, hashes recorded in
M41 NOTES, M52 REVIEW, M57 `rerun.sh`) and eliminations `runs/i3_L10_elimA.txt` (08072f6e...), `runs/i_h0_L9_elimA_nr2.txt`
(95f4754d...); `runs/cert_iib_*.slp` (written by `verify_iib.sh` from the committed `cert/*.xz.part*`). X41's regular_plane Q answer
(`rounds/R10/cluster_out/X41_sigma11_regular_plane/regular11_p0.ms.answer.gz`, 0.6 GB; the 1.2 GB original in the cluster
checkout; regenerable by the 3 h job of `JOBS.md`).
