Last updated 2026-11-24 11:03 by the orchestrator (Claude Opus 5.5)

# Rules for every agent (lanes, referees, checkers, orchestrator)

Role-specific rules: `rules/LANE.md`, `rules/REFEREE.md`, `rules/ORCH.md`, `rules/CLUSTER.md`. File map: `INDEX.md`.

## General principles

Our workflow consists of a central orchestrator and subagents run by the orchestrator. The orchestrator
is in contact with the user. Every agent does a small, scoped task, which it should typically 
adhere to. However, all agents and the orchestrator should have the big goals of the project in mind and 
make sure their actions are directed towards achieving them. This involves placing their own work in a 
broader context within the project, noticing when their tools are applicable elsewhere, and critically 
questioning established rules and processes. No rule is carved in stone - it can be changed with the 
orchestrator's approval (+ user's approval for big / critical changes). If you have an idea for a problem
you were not told to solve, say it anyway.

Act locally, but think globally.

## Files

- Every maintained file starts with the line `Last updated <YYYY-MM-DD HH:MM> by <agent>` (workstation time; take it
  from `date`, as every time you write into a file, NOTES entries and table rows included; never from memory). Update
  the line whenever you change the file. Exceptions: bulletins and job logs (every line carries its own time); fact
  files in `knowledge/graph/` (the `updated` field of their front matter).
- Each fact lives in one place. When you move text, delete it where it was; refer to it by file and section.
- Exactly one round is active; its name is in `rounds/CURRENT` (e.g. `R8`). Its directory holds `LANES.md` (the lanes
  of the round), `IDEAS.md` (ideas and unexplained regularities), `BULLETIN.md` and `JOBS.md` (cluster requests and
  jobs). Older rounds are archives.
- Lanes live in `swarm/<ID>/` for good, whatever round they belong to.
- Read before you start: `PROBLEM_STATEMENT.md`, the output of `swarm/sw facts render --index` (what is proved,
  claimed and open, one line per fact of the knowledge graph `knowledge/graph/`; `swarm/sw facts render --topic <tag>`
  and `swarm/sw facts show <id>` for the full entries), `knowledge/INDEX.md` (the knowledge
  base's index; open the topic files, `attempts.md` and the entries your brief lists as required reading on demand).

## Git

- Lanes never run git themselves; `swarm/sw` commits for them. Referees and checkers do not commit; the orchestrator
  does.
- Never commit cluster user names, cluster home paths or e-mail addresses (strip them from logs first).
- Commit trailer: `Co-Authored-By: <model> <noreply@anthropic.com>` (Codex lanes: `Co-Authored-By: Codex
  <noreply@openai.com>`; `swarm/sw` adds it).
- Nothing larger than 2 MB in git (`swarm/sw` refuses it); `*.log` and `*.out` are ignored (except under
  `rounds/*/cluster_out/`). A file cited as evidence in `result.md`, `theorem.md`, `REVIEW.md`, a fact file or `JOBS.md`
  must be in git: write such output to `.txt` (or `git add -f` it), and check with `git ls-files` before citing it.

## Evidence levels (use these words)

- **proved**: a complete written proof (or an exact certificate checked by a program) that a referee has read.
  Referee grades: ACCEPTED, accepted in outline (argument right, details unchecked), CLAIM, rejected.
- **exact**: a computation over Q or in exact arithmetic (certificate, rational identity, interval arithmetic).
- **CLAIM**: anything not yet independently checked; in particular a unit ideal (`[1]`) modulo primes (two primes
  is the minimum; one prime is weaker), a result on parameter slices, or a numerical result.
- **numerical (to 1e-N)**: floating point; say the precision. Float64 cannot tell an exact zero from 1e-12.
- **heuristic**: plausibility, counting, analogy.
A statement on slices or sample points is never a statement for all parameters: isolated exceptional parameter values
are invisible to random slices (knowledge K20).

## Bulletin

`rounds/<current>/BULLETIN.md`, one line per post, written only through `swarm/sw` (lanes) or by the orchestrator:
`MM-DD HH:MM | ID | TAG | text`, text at most 300 characters, self-contained (statement, evidence level, file).
Details belong in files, not in the bulletin; a line that is cut loses its tail.
Tags:
- `FOUND`: a candidate that passes every acceptance test of `PROBLEM_STATEMENT.md`;
- `CLAIM`: a result not yet checked independently;
- `LEMMA`: a proved statement others can use, hypotheses included;
- `DEAD`: an approach that failed, with the reason and its scope (a candidate entry for the knowledge base, `knowledge/`);
- `ASK`: a request (to the orchestrator: cluster jobs, see `rules/LANE.md`);
- `INFO`: plan, pivot, literature; `TOOL`: a script others can reuse.

## Standards

- A `FOUND` needs all four conditions of `PROBLEM_STATEMENT.md` and a script that reproduces the check: residuals at
  round-off on several surfaces, plus a symbolic identity or an `mpmath` check at 40 digits.
- A `LEMMA` needs a complete written proof in the lane's directory.
- A decisive claim (one that would change a fact of the knowledge graph: a `[1]` that settles part of a finite statement, an
  exact certificate, a `FOUND`, a numerical "no solution" used as evidence) is cross-checked before the status changes:
  by a second, independently written engine (at least on one slice or sample) or by the referee's re-derivation. A bug
  in one engine must not decide a statement alone.
- Checks a lane runs on its own work, by itself or by sub-agents it starts, are internal: call them "internally
  checked", never "independent". A lane auditing itself does not replace the referee's check.
- Report failures as plainly as successes. If a construction meets the letter of the conditions but is degenerate,
  say which condition is strained.

## Setup (workstation)

- 20 cores, about 15 GB RAM in total, of which about 7 GB are free for lanes. Lanes get core blocks (written by the
  orchestrator into `swarm/.state/<ID>.cores`) and 2-3 GB each; the orchestrator's own runs use `taskset -c 16-19`.
- Processes: every agent (lane, referee, checker) kills only its own processes, by PID; never `pkill -f` or a pattern
  kill (it matches other agents' commands).
- Python: `.venv`, built by `uv sync` from `pyproject.toml` and `uv.lock` (pinned: numpy, scipy, sympy, mpmath,
  python-flint, jax, matplotlib; pytest for tests). The same pins hold on the cluster. Lanes cannot install packages;
  a new dependency is a change to `pyproject.toml` by the orchestrator (`uv lock`, `uv sync`), so ask for it.
  Singular and msolve are system tools. Run scripts from the repository root (it is on `PYTHONPATH` in
  `swarm/sw run`).
- Shared code: `qslib/` (small, essential, tested; `qslib/README.md`): msolve input/output, exact helpers, the
  acceptance tests, a generic cluster driver, reference jet engines. Tests: `MALLOC_ARENA_MAX=2 swarm/sw run <ID> -m
  pytest -q qslib/tests` (about 4 min on two cores).
- Models: Fable (Claude) and Astra (Codex lanes, `gpt-6-astra`, `swarm/ORCH/codex_lane.sh`) for structural,
  explanatory and formulation lanes; libraries, measurements, replays and pipeline lanes on Opus (also the fallback
  when Fable is out). Referees, checkers and assessors: Opus, fresh context. Effort xhigh for every agent by default
  (the user, 24 Nov: max and ultra cost too much; `rules/ORCH.md`, standing rules).
- Cluster (MIT Engaging): free; only the orchestrator uses it; lanes request jobs freely and pause for the answers
  instead of fitting computations into the workstation (`rules/LANE.md`, Cluster requests). Details:
  `rules/CLUSTER.md`.
- Wait loops ("until <log shows a result>; do sleep; done"): give every loop a timeout (`timeout 3600 bash -c '...'`)
  and also stop when the job's process has ended or the log is gone; never `pgrep -f` a string that occurs in the
  loop's own command line (it matches itself). Kill your own loops before you hand back.
- Claude agents (lanes, referees, checkers): wait for a run inside your turn, in the foreground, as before: run it
  with a long Bash `timeout` (up to 600000), or wait in a foreground wait loop as above (a bare leading `sleep N` is
  blocked by the harness). Never end your turn while your runs are going: a reply without a tool call ends it, and
  the harness then makes you hand back what you have (M79's referee, 11-23).
