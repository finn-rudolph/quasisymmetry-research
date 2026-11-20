Last updated 2026-11-20 17:03 by the orchestrator (Claude Opus 5.5)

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
| `swarm/sw facts render --index` | what is proved, claimed and open: generated from the knowledge graph `knowledge/graph/` (one file per fact; `README.md` there); `--topic <tag>`, `show <id>` for detail (from 20 Nov; replaces `rounds/<round>/STATUS.md`, which is now only a snapshot generated at a round's close) | everyone |
| `rounds/<round>/IDEAS.md` | the round's ideas (none lost: each tested, set aside or carried over) and the ledger of unexplained regularities (from R9) | orchestrator, the user, lanes |
| `rounds/<round>/RESULTS.md` | consolidated, refereed statement of what is known at the round's end (from R8; review in `RESULTS_REVIEW.md`) | everyone |
| `rounds/<round>/LANES.md` | the round's plan and lanes | everyone |
| `rounds/<round>/BULLETIN.md` | the round's bulletin (via `swarm/sw`) | lanes, orchestrator |
| `rounds/<round>/JOBS.md` | cluster requests and jobs of the round | lanes, orchestrator |
| `knowledge/INDEX.md` | the knowledge base (from 20 Nov): one line per lesson with its scope, tool pitfalls in full; topic files `mathematics.md`, `methods.md`, `process.md`; `attempts.md` (what was tried per open statement); `archive.md`; `review_log.md` | everyone (index; the rest on demand) |
| `IDEAS.md` | parked ideas for later rounds (not tasks until the user picks them up) | orchestrator, the user |
| `swarm/ORCH/WORKING_MEM.md` | orchestrator's working state: running jobs, pending tasks | orchestrator |
| `pyproject.toml`, `uv.lock` | the project's Python dependencies, pinned (`uv sync` builds `.venv`) | orchestrator |

## Directories

- `swarm/<ID>/`: one directory per lane, for good (C*, P*: round 1; L*: round 2; M*, X*: rounds 3-9; X* are Codex
  lanes). Each has `MISSION.md` (brief), `NOTES.md` (memory), `result.md` (final), from round 8 `PRIOR_ART.md` and
  `REVIEW.md`; cluster requests in `cluster/README.md`. `swarm/sw` is the lanes' tool (sync, post, read, commit, run,
  ask, jobs, status).
- `swarm/ORCH/`: orchestrator files. `cluster/` (job drivers), `watch_cluster_local.sh` (watcher), `cluster_out.py`
  (drafts JOBS.md OUT rows, copies stripped logs; tests `test_cluster_out.py`), `codex_lane.sh` (Codex lane launcher);
  archives: `referee_round2.md`, `referee_round3.md` (referee reports of rounds 2-7, one section per lane, cluster
  addenda), `vacuum_U_background.md`, `guide_factcheck.md`.
- `rounds/template/`: templates for a new round's `IDEAS.md`, `JOBS.md`, `BULLETIN.md` (`rules/ORCH.md`, "A round's life"). `rounds/R10/IDEAS.md`: a note for a later
  round (explanation lanes); round 10 is not open.
- `rounds/R8/`: round 8 (18-20 Nov, closed): `LANES.md`, `STATUS.md`, `BULLETIN.md`, `JOBS.md`, the refereed record
  `RESULTS.md` (+ `RESULTS_REVIEW.md`), `cluster_out/` (cluster logs cited as evidence), `panel/` (a dossier and three models' answers).
- `rounds/R1-R7/`: archive of rounds 1-7 (`HISTORY.md` = roster and round sections of the old `swarm/README.md`;
  `BULLETIN.md`; `JOBS.md` = cluster log of rounds 3-7).
- `reports/`: `guide.tex` (the user's long human-readable account and introduction; updated only when the user asks),
  `quasisymmetry.tex`, `quasisymmetric_search.tex` (reports of rounds 1-3, archives).
- `refs/`: the papers (LaTeX sources); pointers in `PROBLEM_STATEMENT.md`.
- `knowledge/`: the knowledge base (20 Nov; replaces `KNOWLEDGE.md`, now a pointer): `INDEX.md` (always read), topic
  files `mathematics.md`, `methods.md`, `process.md`, `attempts.md` (ledger of attempts per open statement), `archive.md`,
  `review_log.md` (one table per knowledge review).
- `qslib/`: the shared library (small, essential, tested; built by M39): `README.md` (policy, usage, msolve format
  pitfalls), `msolve.py`, `exact.py`, `acceptance.py`, `cluster/gen_solve.sh`, `engines/`, `tests/`. `src/` (rounds 1-2)
  was removed on 18 Nov; git keeps it.
