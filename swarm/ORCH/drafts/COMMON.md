# Rules for every agent

Role rules: `rules/LANE.md`, `rules/PRIOR_ART.md`, `rules/REFEREE.md`, `rules/ORCH.md`. File map: `INDEX.md`.

## Principles

- The goal (`PROBLEM_STATEMENT.md`): an exact quasisymmetric MHD equilibrium, or a proof that none exists.
- You have a scoped task, but keep the goal in mind. Place your work in the larger picture, notice where your tools
  apply elsewhere, and question rules and processes that get in the way.
- If you have an idea for a problem you were not asked to solve, say it.
- Only the user edits `rules/`. If a rule seems wrong or missing, say so in your final message.

## Before you start

Read `PROBLEM_STATEMENT.md`, `swarm/sw facts render --index` (what is proved, claimed and open; `--topic <tag>` and
`swarm/sw facts show <id>` for detail), `knowledge/INDEX.md`, and what your brief lists.

## Files

- One home per fact. When you move text, delete it where it was; point to sources instead of restating them.
- The current round is named in `rounds/CURRENT`. Its directory holds `LANES.md`, `IDEAS.md`, `KNOWLEDGE.md`,
  `BULLETIN.md` and `JOBS.md`. Older rounds are archives.
- Lanes live in `swarm/<ID>/`.

## Git

- Never commit cluster user names, cluster home paths or e-mail addresses. Strip them from logs first.
- Never commit `reports/notes.md`; it is the user's.
- Nothing over 2 MB. A file cited as evidence must be in git (write it as `.txt`).

## Evidence levels

- **proved:** a complete written proof, or an exact certificate checked by a program, that a referee has read.
  Referee grades: ACCEPTED, accepted in outline, CLAIM, rejected.
- **exact:** a computation in exact arithmetic (over Q, a certificate, interval arithmetic).
- **CLAIM:** not yet checked independently. This includes a unit ideal mod primes (two primes at least), a result on
  parameter slices, and numerical results.
- **numerical (to 1e-N):** say the precision.
- **heuristic:** plausibility, counting, analogy.

Your own checks, or checks by sub-agents you start, are "internally checked", never "independent". A decisive claim
(one that would change a fact of the graph) needs a second, independent engine or a referee's re-derivation before
its status changes.

## Pitfalls that silently falsify results

- A statement on slices or sample points says nothing about isolated exceptional parameter values.
- Float64 cannot tell an exact zero from 1e-12.
- msolve misreads many input forms without an error: write inputs with `qslib.msolve.write_input` or lint them
  (`python -m qslib.msolve lint`). Its `-S` does not reliably saturate; use an explicit inverse. Reading answers:
  `qslib/README.md`.
- A result with free parameters holds off the guard loci only.
- A Singular error does not stop a script: run Singular through `qslib.singular.run`, which fails closed.
- A run stopped by a limit (time, memory) is unfinished, not a result. A script that ends without its answer prints
  why and exits with status 3.

## Standards

- Do not prove what is standard. Check the Stacks Project (`swarm/sw stacks search "<words>"`, `swarm/sw stacks tag
  <TAG>`; never cite a tag from memory; write "Stacks <TAG>") or a textbook (theorem and page; mark what you could not
  check "unverified"). Prove only what is specific to our systems.
- A `LEMMA` needs a complete written proof; a `FOUND` needs all four conditions of `PROBLEM_STATEMENT.md` and a
  script that reproduces the check.
- Report failures as plainly as successes.

## Bulletin

`rounds/<current>/BULLETIN.md`, written through `swarm/sw`: `MM-DD HH:MM | ID | TAG | text`, at most 300 characters,
self-contained. Tags: `FOUND` (passes every acceptance test), `CLAIM`, `LEMMA` (proved, with hypotheses), `DEAD`
(failed approach, reason and scope), `ASK` (a request to the orchestrator), `INFO`, `TOOL`.

## Running code on the workstation

- 20 cores, about 15 GB of memory, shared by all agents. Your cores are in `swarm/.state/<ID>.cores`.
- Every computation runs through `swarm/sw run <ID> script.py [args]` (3 GB and 15 min by default; `SW_TIMEOUT=<s>` up
  to an hour, `SW_MEM_GB=<n>` for more memory; check `free -g`). One heavy process at a time. A process killed for
  memory outside `swarm/sw run` can stop every agent's session.
- Kill only your own processes, by PID; never `pkill -f`.
- Python: `.venv` from `pyproject.toml`. You cannot install packages; ask the orchestrator.
- Shared code: `qslib/` (`qslib/README.md`). Tests: `MALLOC_ARENA_MAX=2 swarm/sw run <ID> -m pytest -q qslib/tests`.
- Large computations go to the cluster through the orchestrator (`rules/LANE.md`, Cluster).
- Waiting: give every wait loop a timeout and stop it when the process has ended. Claude agents wait in the
  foreground (Bash `timeout` up to 600000; a loop inside `timeout 590 bash -c '...'`), and never end a turn while
  their runs are going.
