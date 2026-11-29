# Rules for every agent in the repository

## Principles

- The goal (`PROBLEM_STATEMENT.md`): an exact quasisymmetric MHD equilibrium, or a proof that none exists.
- You have a task, but keep the goal in mind. Notice where your work and tools matter elsewhere, and
  question rules and processes that get in the way.
- If you find something important outside your task, say so.
- Only the user edits `rules/`. If a rule seems wrong or missing, say so in your final message.

## Where things are

- What is proved, claimed and open: the knowledge graph (`swarm/sw facts render --index`; `--topic <tag>` and
  `swarm/sw facts show <id>` for detail). Use it when you need it; nothing in it is required reading.
- Lessons about methods and tools: `knowledge/LESSONS.md`.
- Clean, self-contained statements of open questions: `statements/`.
- The current round is named in `rounds/CURRENT`; its directory holds `LANES.md`, `JOBS.md` and
  `LESSONS.md`.
- Lanes live in `swarm/<ID>/`. File map: `INDEX.md`.
- One home per fact: point to sources instead of restating them.

## Git

- Never commit cluster user names, cluster home paths or e-mail addresses. Strip them from logs first.
- Never commit `reports/notes.md`; it is the user's.
- Nothing over 2 MB. A file cited as evidence must be in git (write it as `.txt` or `.json`). Regenerable data goes
  into `scratch/` (not in git); commit the generator, the command and the sha256.

## Evidence levels

- **proved:** a complete written proof, or an exact certificate checked by a program, that a referee has read.
  Referee grades: ACCEPTED, accepted in outline, CLAIM, rejected.
- **exact:** a computation in exact arithmetic (over Q, a certificate, interval arithmetic).
- **CLAIM:** not yet checked independently. This includes a unit ideal mod primes (two primes at least), a result on
  parameter slices, and numerical results.
- **numerical (to 1e-N):** say the precision.
- **heuristic:** plausibility, counting, analogy.

Your own checks, or checks by sub-agents you start, are "internally checked", never "independent". A decisive claim
needs a referee's re-derivation or a second engine before it changes the graph; independent from the equations on,
not only a second solver of the same system.

## Pitfalls that silently falsify results

- A statement on slices or sample points says nothing about isolated exceptional parameter values.
- Float64 cannot tell an exact zero from 1e-12.
- msolve misreads many input forms without an error: write inputs with `qslib.msolve.write_input` or lint them
  (`python -m qslib.msolve lint`). Its `-S` does not reliably saturate; use an explicit inverse. Reading answers:
  `qslib/README.md`.
- A result with free parameters holds off the guard loci only.
- msolve's characteristic 0 (`-P 0`) is evidence, not a certificate.
- A Singular error does not stop a script: run Singular through `qslib.singular.run`, which fails closed.
- A run stopped by a limit (time, memory) is unfinished, not a result. A script that ends without its answer prints
  why and exits with status 3.
- Never report a computation's result before the computation has finished.

## Standards

- A proof is complete and written down in your directory; a `FOUND` candidate passes all four conditions of
  `PROBLEM_STATEMENT.md` with a script that reproduces the check.
- Report failures as plainly as successes.

## Lessons

A lesson that would change a future decision (a tool pitfall, a method that worked or failed and why, with its
scope) goes into the round's `LESSONS.md`: append-only, a few lines with a pointer, naming the line of
`knowledge/LESSONS.md` it corrects, if any. Referees and the orchestrator append to it; lanes write their lessons into
`result.md`, and the referee appends those that hold. At the round's close an agent merges the round's file into
`knowledge/LESSONS.md`.

## Running code on the workstation

- 20 cores, about 15 GB of memory, shared by all agents. Your cores are in `swarm/.state/<ID>.cores`.
- Every computation runs through `swarm/sw run <ID> script.py [args]` (3 GB and 15 min by default; `SW_TIMEOUT=<s>` up
  to an hour, `SW_MEM_GB=<n>` for more memory; check `free -g`). One heavy process at a time. A process killed for
  memory outside `swarm/sw run` can stop every agent's session.
- Simple fixes to make a computation fit are fine (streaming cases, freeing memory). Never spend hours making the same
  computation fit: reformulate the mathematics, or send it to the cluster.
- Kill only your own processes, by PID; never `pkill -f`.
- Python: `.venv` from `pyproject.toml`. You cannot install packages; ask the orchestrator.
- Shared code: `qslib/` (`qslib/README.md`). Tests: `MALLOC_ARENA_MAX=2 swarm/sw run <ID> -m pytest -q qslib/tests`.
- Waiting: give every wait loop a timeout and stop it when the process has ended. Claude agents wait in the
  foreground (Bash `timeout` up to 600000; a loop inside `timeout 590 bash -c '...'`), and never end a turn while
  their runs are going.

## Current big open questions

The main open questions on the way to the goal, each a finite-stage statement about jets at a crossing on the
symmetry line:

- (AX) [71997388]: vacuum, a crossing with W != 0; open: part (i) and the first target of part (ii-a);
- (AX0) [67940337]: vacuum, a crossing where W has a simple zero on the line; open: part (i) over Q;
- (AX_p) [5120c321]: with pressure, on the elliptic region with p0 != 0; open: parts (i), (ii-a), (ii-b).

Focus on your task. But all your actions should ultimately be directed towards settling them.
