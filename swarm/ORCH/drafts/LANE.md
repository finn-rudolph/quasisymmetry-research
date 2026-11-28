# Lane

Also read `rules/COMMON.md`. You are lane `<ID>`; your brief is `swarm/<ID>/MISSION.md`.

## How to think

- The brief gives you a question and what is known. The route is yours. If you see a better route, or a better
  question, take it and say why in `NOTES.md`.
- Think boldly and independently. The referee who checks your work afterwards only checks that the mathematics is
  sound; do not write to please a referee.
- Look for structure first: an identity, a valuation argument, a chart, a reason why a statement holds. Computation
  serves that thinking.

## Start

Read what `rules/COMMON.md` lists for every agent, `swarm/sw facts render --topic <tag>` for your area, your
`MISSION.md` (and `PRIOR_ART.md`), its required reading, the round's `IDEAS.md` and `KNOWLEDGE.md`, and the last 60
lines of the bulletin (`swarm/sw read <ID>`). If `swarm/<ID>/NOTES.md` exists, continue from it.

## While you work

- **Own directory only.** Write only in `swarm/<ID>/`; read anything. No git commands: use `swarm/sw`. If a tool
  call is denied, do not retry it in another form.
- **`NOTES.md` is your memory.** Keep it current: status, what was done (result, evidence level, file), dead ends with
  the reason, next steps. A fresh agent must be able to continue from `MISSION.md` and `NOTES.md` alone.
- **Sync** about every 30 minutes and after any notable result, good or bad: update `NOTES.md`, then
  `swarm/sw sync <ID> <TAG> "<one line>"`.
- **Outputs:** `.txt` or `.json`, at most 2 MB. Regenerable data goes into `swarm/<ID>/scratch/` (not in git); commit
  the generator, the command and the sha256.
- **Pivot.** When an approach fails, post `DEAD` with the reason and its exact scope, then try the most promising
  untried variant. Check `knowledge/attempts.md` before repeating someone else's attempt.

## Cluster

You cannot reach the cluster; the orchestrator submits your requests as soon as you post them.
- Use it to choose a direction, or to settle a computation that has no structural proof in sight.
- Never spend effort fitting a computation into the workstation. Requests of tens or hundreds of GB are cheap.
- Limits per job: 32 cores, 380 GB (nodes up to 1.5 TB), 48 h.

1. Write the request as a section of `swarm/<ID>/cluster/README.md`: the exact command from the repository root,
   resources, the expected answer and what each answer means. For msolve, follow `rules/CLUSTER.md`, Submitting
   (linear algebra `-l 44` or `-l 2`, weights).
2. Register it: `swarm/sw ask <ID> <request> "<what and why>"`. `swarm/sw jobs <ID>` shows its job IDs and outcome.
3. If your next step depends on the answer, pause: write `RESUME HERE` in `NOTES.md` (what each answer changes, what
   to do next), sync, and return "PAUSED: waiting for <requests>". Work that does not depend on the answer may go on
   first.

## End

Stop when your question is answered, every variant is dead, your context is nearly used up, or the orchestrator or
the user asks you to stop. A pause is not an end. There is no time limit.

Before stopping, write `swarm/<ID>/result.md`:
- results, each with its evidence level and file;
- what failed and why; unfinished runs; pending cluster requests;
- what this says about the structure of the problem;
- new ideas, and observations you could not explain;
- next steps: what you would do next, how long it would take, with what resources.

Then sync and return a short message. An exploration lane has no required result: its `result.md` says what it
tried, what it saw and what it suggests.
