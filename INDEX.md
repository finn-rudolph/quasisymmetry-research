Last updated 2026-11-22 09:23 by the graph and rules cleanup agent of round 9's close (Claude Opus 5.5)

# Index

Research project: an exact quasisymmetric MHD equilibrium, or a proof that none exists. Worked on by AI agents
("lanes") coordinated by an orchestrator; branch `swarm`.

## Start here

| File | What | Who reads it |
|---|---|---|
| `PROBLEM_STATEMENT.md` | goal, equations, acceptance tests for a candidate, references in `refs/` | everyone |
| `rules/COMMON.md` | rules for every agent: files, git, evidence levels, bulletin tags, standards, setup | everyone |
| `rules/LANE.md` | lane protocol, cluster requests, msolve pitfalls | lanes |
| `rules/REFEREE.md` | referee after a lane, prior-art check before a lane | referees, checkers |
| `rules/ORCH.md` | orchestrator: role, the user's standing rules, life of a lane and of a round | orchestrator |
| `rules/CLUSTER.md` | MIT Engaging: access, partitions, drivers, job log, watcher, when to spend more | orchestrator |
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

- `swarm/<ID>/`: one directory per lane, for good (C*, P*: round 1; L*: round 2; M*, X*: rounds 3-9; X* are Codex
  lanes). Each has `MISSION.md` (brief), `NOTES.md` (memory), `result.md` (final), from round 8 `PRIOR_ART.md` and
  `REVIEW.md` (the referee's scripts and logs in `review/`); cluster requests in `cluster/README.md`. A prior-art check
  that launched no lane leaves only `PRIOR_ART.md` and `prior/` (M67). `swarm/sw` is the lanes' tool (sync, post,
  read, commit, run, ask, jobs, status, changed; `facts` for the fact graph).
- `swarm/ORCH/`: orchestrator files. `cluster/` (job drivers, `rules/CLUSTER.md`; `index_wave.sh` runs several
  indices in one array task), `watch_cluster_local.sh` (watcher), `cluster_out.py` (drafts JOBS.md OUT rows, copies
  stripped logs; tests `test_cluster_out.py`), `codex_lane.sh` (Codex lane launcher);
  archives: `referee_round2.md`, `referee_round3.md` (referee reports of rounds 2-7, one section per lane, cluster
  addenda), `vacuum_U_background.md`, `guide_factcheck.md`.
- `rounds/template/`: templates for a new round's `IDEAS.md`, `JOBS.md`, `BULLETIN.md` (`rules/ORCH.md`, "A round's
  life").
- `rounds/R10/`: round 10 (current): `LANES.md`, `IDEAS.md` (with the entries carried over from round 9),
  `BULLETIN.md`, `JOBS.md`.
- `rounds/R9/`: round 9 (closed): `LANES.md`, `IDEAS.md`, `BULLETIN.md`, `JOBS.md`, the refereed record `RESULTS.md`
  (+ `RESULTS_REVIEW.md`), `STATUS.md` (snapshot), `cluster_out/` (cluster logs cited as evidence).
- `rounds/R8/`: round 8 (closed): `LANES.md`, `STATUS.md`, `BULLETIN.md`, `JOBS.md`, the refereed record
  `RESULTS.md` (+ `RESULTS_REVIEW.md`), `cluster_out/` (cluster logs cited as evidence), `panel/` (a dossier and three
  models' answers).
- `rounds/R1-R7/`: archive of rounds 1-7 (`HISTORY.md` = roster and round sections of the old `swarm/README.md`;
  `BULLETIN.md`; `JOBS.md` = cluster log of rounds 3-7).
- `reports/`: `guide.tex` (the user's long human-readable account and introduction; updated only when the user asks),
  `quasisymmetry.tex`, `quasisymmetric_search.tex` (reports of rounds 1-3, archives).
- `refs/`: the papers (LaTeX sources); pointers in `PROBLEM_STATEMENT.md`.
- `knowledge/`: the knowledge base: `INDEX.md` (always read), topic files `mathematics.md`, `methods.md`,
  `process.md`, `attempts.md` (ledger of attempts per open statement), `review_log.md` (one table per knowledge
  review); `graph/`: the fact graph (one file per fact, `layout.toml`, schema in `README.md`).
- `qslib/`: the shared library (small, essential, tested; built by M39): `README.md` (policy, usage, msolve format
  pitfalls), `msolve.py`, `exact.py`, `acceptance.py`, `cluster/gen_solve.sh`, `engines/`, `tests/`.
