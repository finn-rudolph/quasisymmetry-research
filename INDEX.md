Last updated 2026-11-24 16:57 by the graph and process-files cleanup agent of round 10's close (Claude Opus 5.5)

# Index

Research project: an exact quasisymmetric MHD equilibrium, or a proof that none exists. Worked on by AI agents
("lanes") coordinated by an orchestrator; branch `swarm`.

## Start here

| File | What | Who reads it |
|---|---|---|
| `PROBLEM_STATEMENT.md` | goal, equations, acceptance tests for a candidate, references in `refs/` | everyone |
| `rules/COMMON.md` | rules for every agent: general principles, files, git, evidence levels, bulletin tags, standards, msolve, setup and running code | everyone |
| `rules/LANE.md` | lane protocol, cluster requests and pauses | lanes |
| `rules/REFEREE.md` | referee after a lane, cluster-result check, prior-art check before a lane | referees, checkers |
| `rules/ORCH.md` | orchestrator: role, the user's standing rules, life of a lane and of a round, keeping the files clean | orchestrator |
| `rules/CLUSTER.md` | MIT Engaging: access, partitions, drivers, job log, watcher | orchestrator |
| `rounds/CURRENT` | name of the active round (one at a time) | everyone |
| `swarm/sw facts render --index` | what is proved, claimed and open: generated from the knowledge graph `knowledge/graph/` (one file per fact; `README.md` there); `--topic <tag>`, `show <id>` for detail; a snapshot `rounds/R<n>/STATUS.md` is generated at a round's close | everyone |
| `rounds/<round>/IDEAS.md` | the round's ideas (none lost: each tried, set aside or carried over) and the ledger of unexplained regularities (from R9) | orchestrator, the user, lanes |
| `rounds/<round>/RESULTS.md` | the round's refereed record, "what we understand now": mechanisms, surprises, pointers to facts (from R8; review in `RESULTS_REVIEW.md`) | everyone |
| `rounds/<round>/LANES.md` | the round's plan and lanes | everyone |
| `rounds/<round>/BULLETIN.md` | the round's bulletin (via `swarm/sw`) | lanes, orchestrator |
| `rounds/<round>/JOBS.md` | cluster requests and jobs of the round; stripped logs cited as evidence in `rounds/<round>/cluster_out/<lane>_<request>/` | lanes, orchestrator |
| `knowledge/INDEX.md` | the knowledge base: one line per lesson with its scope, tool pitfalls in full; topic files `mathematics.md`, `methods.md`, `process.md`; `attempts.md` (what was tried per open statement); `review_log.md` | everyone (index; the rest on demand) |
| `IDEAS.md` | parked ideas for later rounds (not tasks until the user picks them up) | orchestrator, the user |
| `swarm/ORCH/WORKING_MEM.md` | orchestrator's working state: running jobs, pending tasks | orchestrator |
| `pyproject.toml`, `uv.lock` | the project's Python dependencies, pinned (`uv sync` builds `.venv`) | orchestrator |

## Directories

- `swarm/<ID>/`: one directory per lane, for good (C*, P*: round 1; L*: round 2; M*, X*: rounds 3-10; X* are Codex
  lanes; S*: lanes under special rules set by the user, from round 10). Each has `MISSION.md` (brief), `NOTES.md`
  (memory), `result.md` (final; `result_<n>.md` or `result_cp1.md` for an earlier stop of a resumed lane),
  `theorem.md` where it writes proofs, from round 8 `PRIOR_ART.md` and `REVIEW.md` (the referee's scripts and logs in
  `review/`; a checkpoint review `CHECKPOINT_1.md`, M83); cluster requests in `cluster/README.md` (a lane that submits
  its own jobs logs them in `cluster/JOBS.md`: S1, M84). A prior-art check that launched no lane leaves `PRIOR_ART.md`
  and `prior/`, sometimes its brief `MISSION.md`, and once refereed `REVIEW.md` and `review/` (M67-M69, M73; M74, M77,
  M78 refereed together in `rounds/R10/CHECKS_REVIEW.md`; M72, M82 not refereed). `swarm/sw` is the lanes' tool (sync,
  post, read, commit, run, ask, jobs, status, changed; `facts` for the fact graph).
- `swarm/ORCH/`: orchestrator files. `cluster/` (job drivers, `rules/CLUSTER.md`; `index_wave.sh` runs several
  indices in one array task; `submit_<lane>.sh`: the orchestrator's submissions of a lane's requests, M70, M75, M77,
  X41; `m83_recon_more.sh`: M83's Lemma G' reconstruction with more primes), `watch_cluster_local.sh` (watcher), `cancel.sh` (cancels, requeues or deprioritises cluster jobs; logs to `.state/cancel.log`),
  `cluster_out.py` (drafts JOBS.md OUT rows, copies stripped logs; tests `test_cluster_out.py`, fixtures
  `test_data/`), `codex_lane.sh` (Codex lane launcher), `rules_cleanup_2026-11-24.md` (the rules cleanup of 24 Nov:
  proposals, the user's decisions, where removed text lives); archives: `referee_round2.md`, `referee_round3.md`
  (referee reports of rounds 2-7, one section per lane, cluster addenda), `referee_checks/` (scripts of those
  referees), `vacuum_U_background.md`, `guide_factcheck.md`. The checkpointing msolve driver and the msolve-master
  wrapper are M84's: `swarm/M84/cluster/msolve_ckpt.sbatch`, `with_master.sh` (`rules/CLUSTER.md`, Submitting).
- `rounds/template/`: templates for a new round's `LANES.md`, `IDEAS.md`, `JOBS.md`, `BULLETIN.md` (`rules/ORCH.md`,
  "A round's life").
- `rounds/R11/`: round 11 (in preparation while round 10 closes): `LANES.md` (planned lanes).
- `rounds/R10/`: round 10 (closing): `LANES.md`, `IDEAS.md` (with the entries carried over from round 9),
  `BULLETIN.md`, `JOBS.md`, `cluster_out/` (cluster logs cited as evidence); at the close the refereed record
  `RESULTS.md` (+ `RESULTS_REVIEW.md`) and `STATUS.md` (snapshot). Also: `panel/` (the round's panel on (AX)(i): a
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
- `knowledge/`: the knowledge base: `INDEX.md` (always read), topic files `mathematics.md`, `methods.md`,
  `process.md`, `attempts.md` (ledger of attempts per open statement), `review_log.md` (one table per knowledge
  review); `graph/`: the fact graph (one file per fact, `layout.toml`, schema in `README.md`).
- `qslib/`: the shared library (small, essential, tested; built by M39): `README.md` (policy, usage, msolve format
  pitfalls), `msolve.py`, `exact.py`, `acceptance.py`, `cluster/gen_solve.sh`, `engines/`, `tests/`.
