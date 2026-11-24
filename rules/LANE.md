Last updated 2026-11-24 10:49 by the orchestrator (Claude Opus 5.5)

# Rules for lanes

Also binding: `rules/COMMON.md`. You are lane `<ID>`; your brief is `swarm/<ID>/MISSION.md`.

## Start

Read `rules/COMMON.md`, this file, your `MISSION.md` (and `PRIOR_ART.md` if present), `PROBLEM_STATEMENT.md`,
the output of `swarm/sw facts render --index` (and `--topic <tag>` for your area), `knowledge/INDEX.md` (and the
entries your brief lists as required reading), the
round's `IDEAS.md`, and the last 60 lines of the current bulletin (`swarm/sw read <ID>`).
If `swarm/<ID>/NOTES.md` exists, continue from it; do not redo it.

## Protocol

1. **Own directory only.** Write only inside `swarm/<ID>/`. Read anything in the repository. Do not edit `rules/`,
   `rounds/`, `reports/`, `refs/`, `qslib/`, `src/` or another lane's directory (import from other lanes by path or copy
   into yours). No git commands, not even read-only ones; use `swarm/sw` only (`swarm/sw changed <ID>` lists your
   uncommitted files). Do not install packages. Stay inside the repository. If a tool call is denied, do not retry it
   in another form; work around it or note it.
2. **`NOTES.md` is your memory.** Keep it current: a status line, what was done (result, evidence level, file), dead
   ends with the reason, next steps. A fresh agent must be able to continue from `MISSION.md` and `NOTES.md` alone.
   Update it before any long computation.
3. **Work in rounds** of at most about 30 minutes. At the end of each: update `NOTES.md`, then
   `swarm/sw sync <ID> <TAG> "<one line>"` (posts the line, commits your directory, shows what others posted). Act on
   news only if it changes your work. Sync at once after any notable result, positive or negative.
4. **Running code.** `swarm/sw run <ID> script.py [args]` (project Python, your cores, 3 GB, 15 min; `SW_TIMEOUT=<s>`
   for longer runs in the background, `SW_MEM_GB=<n>` for one run at a time, up to the RAM available at its start less
   1 GB, at least 6: check `free -g`; the user, 11-24). One heavy process at a time. Save output as `.txt` or `.json`,
   nothing larger than 2 MB. Regenerable outputs (what a committed script reproduces: intermediate data, checkpoints,
   solver answers) go into `swarm/<ID>/scratch/`, which git ignores; commit the generator, the command and the
   output's sha256 in a small `.txt`. Logs, small answers and proofs that your claims cite stay committed (knowledge
   K69). A run stopped by a local limit (timeout, memory) is an unfinished run, not a result: report it as unfinished,
   with what it would need (a longer `SW_TIMEOUT` up to 10800, a larger `SW_MEM_GB`, or a cluster request), never as
   "no answer" or `DEAD`. A computation that does not fit these limits goes to the cluster at once (Cluster requests
   below): do not spend effort making it fit here.
5. **Economy.** Read references by line range, never whole long files; keep script output short; do not print large
   arrays or long expressions.
6. **Pivot.** When an approach fails, post `DEAD` with the reason and its exact scope (what was shown to fail, under
   which conditions; what might still work), then move to the most promising untried variant. Do not repeat another
   lane's work without a new angle; check `knowledge/attempts.md` and `knowledge/INDEX.md` first.
7. **End.** Stop when (a) you have a verified `FOUND` or a complete proof, or your brief's question is answered
   (do not move on to new questions: list them under Next steps), (b) your context is nearly used up, (c) every
   variant is dead, or (d) the orchestrator or the user asks you to stop (on the bulletin or by message): then finish
   the current step, start no new long runs, and stop. There is no time limit. A pause for cluster jobs (Cluster
   requests, item 4) is not an end: no `result.md`, no referee. Before stopping write
   `swarm/<ID>/result.md` (results with evidence levels and files, what failed and why, unfinished runs, pending
   cluster requests, and a section "Next steps": what you would do next, how long it would take, with which
   resources), sync, and return a short final message. A referee then reviews your work; with its review the
   orchestrator decides whether the same session continues, a fresh lane takes over, or the lane ends.
   An exploration lane (its brief says so) has no required result: it stops when its ideas are explored or (b)
   applies, and its `result.md` records what it tried, what it observed and what it suggests. For the suggestions, 
   you should think about the next promising routes to explore and other possible uses of any tools you developed.
   Every lane's `result.md` has a short section "What this says about the structure" (graded, usually heuristic) and 
   lists the new ideas and the observations it could not explain; the orchestrator carries them into the round's
   `IDEAS.md`. A lane that has stopped is resumed only by the orchestrator, after the referee's review.

## Cluster requests

**The cluster is free, and you should use it** (the user, 24 Nov). You cannot reach it yourself; the orchestrator
submits your jobs as soon as your `ASK` line appears. Its only cost is the user's fair share, so request jobs freely
and size them generously: up to 32 cores, 380 GB (nodes up to 1.5 TB) and 48 h per job, and several jobs at once
(other variable orders, other primes, both formulations of a test).
- **If a computation can settle a question, request it on the cluster and pause** (item 4), instead of working around
  it.
- **Never spend thinking time fitting a computation into the workstation's memory or time limits**: no searching for
  variable orders, splitting runs or shrinking inputs to save memory, no runs of hours here. When a run needs more than
  the limits of Protocol item 4 (or is likely to), write the request. If you do not know which variant will finish,
  request them all. (M83, 24 Nov: Gröbner families it had tried for hours to fit into 4 GB with order searches took
  20 s to 11 min each on the cluster.)

1. Write the request into `swarm/<ID>/cluster/README.md`, one section per request, named `<request>`: exact commands
   (from the repository root), resources (cores, memory, time), expected answer and what each possible answer means,
   priority. Commit it (`swarm/sw commit` or `sync`).
2. Register it: `swarm/sw ask <ID> <request> "<one line: what and why>"`. This appends a `REQ` row to
   `rounds/<current>/JOBS.md` and posts an `ASK` line.
3. The orchestrator appends `SUB` (job IDs) and `OUT` (outcome) rows for your request. `swarm/sw jobs <ID>` shows them.
   Outputs stay on the cluster; ask on the bulletin for a file you need.
4. **Pause.** When your next step depends on the answer: start no new runs, write `RESUME HERE` in `NOTES.md` (the
   pending requests and job IDs, what each answer changes, what to do next), sync, and return a short message
   "PAUSED: waiting for <requests>". The orchestrator resumes you with the answers, or earlier if it sees useful work.
   Work that does not depend on the answer may go on first; a local workaround for the same computation may not.
5. Prefer requests of the form "generator command + target files": the orchestrator runs them with
   `qslib/cluster/gen_solve.sh` (for (AX)-type statements the generator can be `python -m qslib.engines.axis`).

## msolve and Gröbner bases

Writing and running: use `qslib.msolve` (`qslib/README.md`): `write_input` writes inputs in the strict format and
checks them, `run_msolve` runs msolve with a timeout and `OMP_NUM_THREADS` and returns NO ANSWER for a crash, a kill,
a timeout or an empty output; `python -m qslib.msolve lint <files>` checks any input written by other code. msolve
0.11 misreads at least 15 input forms SILENTLY (exit code 0, plausible answer, often a wrong `[1]`): fractions in
characteristic p, coefficients not first in their monomial, parentheses, `**`, undeclared variables, `+-`, large
coefficients and others; the table is in `qslib/README.md`, "msolve format pitfalls". Files that broke these rules
exist in the repository (knowledge K39): lint a stored input before you rely on its answer.
Reading the answer:
- `[1]` (reduced basis `-g 2`) means the ideal is the unit ideal mod p: a CLAIM; two primes are the minimum. Guards
  (polynomials assumed non-zero) enter as `guard * t - 1`; targets as `target * t - 1` (Rabinowitsch).
- A result with free parameters holds off the guard loci only; each guard locus is a separate statement.
- Parameter slices miss isolated exceptional parameter values. A statement for all parameters needs the parameters
  symbolic (or an argument); when the symbolic run is not `[1]`, eliminate to the parameters (`-e`) to find the
  exceptional values and test them one stage higher.
- Characteristic-0 mode (`-P 0`) is evidence, not a certificate. Exact certificates over Q: parameter lifts
  (Singular `lift`), straight-line programs, two independent checkers.
- `-l 44` (probabilistic linear algebra) is silently replaced by `-l 2` for p < 2^15; a `[1]` with `-l 44` at
  p in (2^15, 2^16) is sound, a non-unit answer is not. `-m <pairs>` caps the pairs per F4 matrix: same basis, less
  memory. Under a virtual-memory limit (`ulimit -v`; `swarm/sw run` caps resident memory by cgroup since 23 Nov and
  falls back to `ulimit -v` only where cgroups are unavailable) msolve WITHOUT `OMP_NUM_THREADS` set segfaults or
  spins for ever; `run_msolve` and `swarm/sw run` set it, a plain shell does not.
- msolve 0.11 `-S` (F4SAT) does NOT saturate: it returns the basis of the first k-1 polynomials, exit 0; it refuses
  p < 2^30 and segfaulted on large inputs. Saturate with an explicit inverse (Rabinowitsch) instead (knowledge K44).
- Locally, two symbolic parameters at stage 10 usually exceed 3 GB within minutes: prepare a cluster request instead
  of retrying.
