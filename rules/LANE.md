Last updated 2026-11-26 21:47 by the orchestrator (Claude Opus 5.5): cluster requests state their weights and the line check (the user)

# Rules for lanes

Also binding: `rules/COMMON.md`. You are lane `<ID>`; your brief is `swarm/<ID>/MISSION.md`.

## Start

Read what `rules/COMMON.md`, Files, lists for every agent, `swarm/sw facts render --topic <tag>` for your area, your
`MISSION.md` (and `PRIOR_ART.md` if present), the entries it lists as required reading, the round's `IDEAS.md`, and
the last 60 lines of the current bulletin (`swarm/sw read <ID>`). If `swarm/<ID>/NOTES.md` exists, continue from it;
do not redo it.

## Protocol

1. **Own directory only.** Write only inside `swarm/<ID>/`. Read anything in the repository. Do not edit `rules/`,
   `rounds/`, `reports/`, `refs/`, `qslib/`, `src/` or another lane's directory (import from other lanes by path or
   copy into yours). No git commands, not even read-only ones; use `swarm/sw` only (`swarm/sw changed <ID>` lists your
   uncommitted files). Stay inside the repository. If a tool call is denied, do not retry it in another form; work
   around it or note it.
2. **`NOTES.md` is your memory.** Keep it current, in plain prose: a status line, what was done (result, evidence
   level, file), dead ends with the reason, next steps. A fresh agent must be able to continue from `MISSION.md` and
   `NOTES.md` alone. Update it before any long computation.
3. **Sync** at least every 30 minutes or so, and at once after any notable result, positive or negative: update
   `NOTES.md`, then `swarm/sw sync <ID> <TAG> "<one line>"` (posts the line, commits your directory, shows what
   others posted). Act on news only if it changes your work.
4. **Running code** (`rules/COMMON.md`, Setup). Save output as `.txt` or `.json`, nothing larger than 2 MB.
   Regenerable outputs (what a committed script reproduces: intermediate data, checkpoints, solver answers) go into
   `swarm/<ID>/scratch/`, which git ignores; commit the generator, the command and the output's sha256 in a small
   `.txt`. Logs, small answers and proofs that your claims cite stay committed (K69). An unfinished run needs a longer
   `SW_TIMEOUT` (up to an hour), a larger `SW_MEM_GB` or a cluster request; a computation that does not fit these
   limits goes to the cluster at once (Cluster requests below).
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
   lists the new ideas and the observations it could not explain; the referee carries them into the round's
   `IDEAS.md`. A lane that has stopped is resumed only by the orchestrator, after the referee's review.

## Cluster requests

**The cluster is free, and you should use it.** You cannot reach it yourself; the orchestrator
submits your jobs as soon as your `ASK` line appears. Its only cost is the user's fair share, so request jobs freely
and size them generously: up to 32 cores, 380 GB (nodes up to 1.5 TB) and 48 h per job, and several jobs at once
(other variable orders, other primes, both formulations of a test).
- **If a computation can settle a question, request it on the cluster and pause** (item 4), instead of working around
  it.
- **Never spend thinking time fitting a computation into the workstation's memory or time limits**: no searching for
  variable orders, splitting runs or shrinking inputs to save memory, no runs of hours here. When a run needs more
  than the limits of Protocol item 4 (or is likely to), write the request. If you do not know which variant will
  finish, request them all.

1. Write the request into `swarm/<ID>/cluster/README.md`, one section per request, named `<request>`: exact commands
   (from the repository root), resources (cores, memory, time), expected answer and what each possible answer means,
   priority. For an msolve run with two or more symbolic parameters, also its weights (guard weight g = 4 by default)
   and the line check's table (`python -m qslib.calibrate IN --par ... --json`), or why it was skipped
   (`rules/CLUSTER.md`, "Weights"; K70). Commit it (`swarm/sw commit` or `sync`).
2. Register it: `swarm/sw ask <ID> <request> "<one line: what and why>"`. This appends a `REQ` row to
   `rounds/<current>/JOBS.md` and posts an `ASK` line.
3. The orchestrator appends `SUB` (job IDs) and `OUT` (outcome) rows for your request. `swarm/sw jobs <ID>` shows
   them. Outputs stay on the cluster; ask on the bulletin for a file you need.
4. **Pause.** When your next step depends on the answer: start no new runs, write `RESUME HERE` in `NOTES.md` (the
   pending requests by name, what each answer changes, what to do next; `swarm/sw jobs <ID>` shows their job IDs),
   sync, and return a short message "PAUSED: waiting for <requests>". The orchestrator resumes you with the answers,
   or earlier if it sees useful work. Work that does not depend on the answer may go on first; a local workaround for
   the same computation may not.
5. Prefer requests of the form "generator command + target files": the orchestrator runs them with
   `qslib/cluster/gen_solve.sh` (for (AX)-type statements the generator can be `python -m qslib.engines.axis`).
