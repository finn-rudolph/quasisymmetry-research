# Rules for every agent in the repository

For lanes, brief writers, referees, the round's close and the orchestrator. Independent lanes run outside the
repository and get only `rules/INDEPENDENT_LANE.md`. Role rules: `rules/LANE.md`, `rules/BRIEF_WRITER.md`,
`rules/REFEREE.md`, `rules/ORCH.md`. File map: `INDEX.md`.

## Principles

- The goal (`PROBLEM_STATEMENT.md`): an exact quasisymmetric MHD equilibrium, or a proof that none exists.
- You have a focused task, but keep the goal in mind. Notice where your work and tools matter elsewhere, and
  question rules and processes that get in the way.
- If you find something really important outside your task, say so in your final message.
- Only the user edits `rules/`. If a rule seems wrong or missing, say so in your final message.

## Where things are

- What is proved, claimed and open: the knowledge graph (`swarm/sw facts render --index`; `--topic <tag>` and
  `swarm/sw facts show <id>` for detail). Use it when you need it; nothing in it is required reading.
- Lessons about methods and tools: `knowledge/INDEX.md` and the round's `KNOWLEDGE.md`.
- Clean, self-contained statements of open questions: `statements/`.
- The current round is named in `rounds/CURRENT`; its directory holds `LANES.md`, `KNOWLEDGE.md` and `JOBS.md`.
- Lanes live in `swarm/<ID>/`.
- One home per fact: point to sources instead of restating them.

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
needs a second, independent engine or a referee's re-derivation before it changes the graph.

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
- Never report a computation's result before the computation has finished.

## Standards

- Do not prove what is standard. Check the Stacks Project (`swarm/sw stacks search "<words>"`, `swarm/sw stacks tag
  <TAG>`; never cite a tag from memory; write "Stacks <TAG>") or a textbook (theorem and page; mark what you could not
  check "unverified"). Prove only what is specific to our systems.
- A proof is complete and written down in your directory; a `FOUND` candidate passes all four conditions of
  `PROBLEM_STATEMENT.md` with a script that reproduces the check.
- Report failures as plainly as successes.

## Lessons

Append a lesson to the round's `KNOWLEDGE.md` only if it would change a future decision: a method that worked, an
approach that failed and why (with its scope), a tool pitfall. A few lines, with a pointer; if it corrects an entry of
the knowledge base, name it ("corrects K63"). Lanes put their lessons into `result.md`; the referee appends those
that hold.

## Running code on the workstation

- 20 cores, about 15 GB of memory, shared by all agents. Your cores are in `swarm/.state/<ID>.cores`.
- Every computation runs through `swarm/sw run <ID> script.py [args]` (3 GB and 15 min by default; `SW_TIMEOUT=<s>` up
  to an hour, `SW_MEM_GB=<n>` for more memory; check `free -g`). One heavy process at a time. A process killed for
  memory outside `swarm/sw run` can stop every agent's session.
- Make a computation small by reformulating the mathematics, never by engineering the same computation to squeeze
  into memory. If it does not fit, write down what it would need.
- Kill only your own processes, by PID; never `pkill -f`.
- Python: `.venv` from `pyproject.toml`. You cannot install packages; ask the orchestrator.
- Shared code: `qslib/` (`qslib/README.md`). Tests: `MALLOC_ARENA_MAX=2 swarm/sw run <ID> -m pytest -q qslib/tests`.
- Waiting: give every wait loop a timeout and stop it when the process has ended. Claude agents wait in the
  foreground (Bash `timeout` up to 600000; a loop inside `timeout 590 bash -c '...'`), and never end a turn while
  their runs are going.
