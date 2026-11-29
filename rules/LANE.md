# Lane (in the repository)

Also read `rules/COMMON.md`. You are lane `<ID>`; your brief is `swarm/<ID>/BRIEF.md`.

## How to think

- The brief gives you a problem and what you need to know. The route is yours. If you see a better route, take it
  and say why in `NOTES.md`. You have agency.
- Think boldly and independently. The referee afterwards only checks that the mathematics is sound; do not write to
  please a referee.
- Look for structure first: an identity, a valuation argument, a chart, a reason why a statement holds. Computation
  serves that thinking.
- Think big and be ambitious. Don't comfort yourself by solving only a narrow question or loading off 
  mental work to computations.

## Start

Read your brief and what it names. If `swarm/<ID>/NOTES.md` exists, continue from it. Read anything else in the
repository only when you need it.

## While you work

- **Status line.** The first line of `NOTES.md`, updated at least every hour:
  `STATUS HH:MM | now: ... | since last: ... | next: ...`. The orchestrator reads it to see whether you are making
  progress.
- **Inbox.** Read `swarm/<ID>/INBOX.md` at every status update; it may hold messages from the orchestrator or the
  user.
- **Time limit.** Your brief gives it, with the start time. Wrap up before it. A pause for the cluster does not
  count.
- **`NOTES.md` is your memory.** Below the status line: what was done (result, evidence level, file), dead ends with
  the reason, next steps. A fresh agent must be able to continue from your brief and `NOTES.md` alone.
- **Own directory only.** Write only in `swarm/<ID>/`. No git commands: `swarm/sw sync <ID> "<one line>"` commits
  your directory. If your brief lets you edit shared code, you work in your own git worktree and commit there with
  git; the orchestrator merges. Sync at every status
  update. If a tool call is denied, do not retry it in another form.
- **Urgent.** If you find a pitfall that could falsify other lanes' results, put it into your status line at once:
  `STATUS HH:MM | URGENT: ...`.

## Cluster

You cannot reach the cluster; the orchestrator submits your requests at once. Use it to choose a direction, or for a
computation that has no structural proof in sight. Requests of tens or hundreds of GB are cheap; never spend effort
fitting one into the workstation. Limits per job: 32 cores, 380 GB (nodes up to 1.5 TB), 48 h.

1. Write the request as a section of `swarm/<ID>/cluster/README.md`: the exact command from the repository root,
   resources, the expected answer and what each answer means. In every msolve command name the linear algebra:
   `-l 44` where the expected answer is `[1]`, exact `-l 2` where a non-unit answer is read. A run with two or more
   symbolic parameters, or expected above 32 GB, weights its guards (g = 4 by default; `python -m qslib.calibrate`
   compares weights on a line).
2. Register it: `swarm/sw ask <ID> <request> "<what and why>"`. `swarm/sw jobs <ID>` shows its job IDs and outcome.
3. If your next step depends on the answer, pause: write `RESUME HERE` in `NOTES.md` (what each answer changes, what
   to do next), sync, and return "PAUSED: waiting for <requests>". Work that does not depend on the answer may go on
   first.

## End

Stop when the problem is solved, every route you see is dead, your time limit is near, your context is nearly used
up, or the orchestrator asks you to stop. A pause is not an end.

Write `swarm/<ID>/result.md`:
- results, each with its evidence level and file;
- what this says about the structure of the problem (graded, usually heuristic);
- what failed and why, with its exact scope: what was shown to fail, under which conditions, what might still work;
- unfinished runs; pending cluster requests;
- lessons that would change a future decision;
- ideas you did not pursue, and what you would try next, with time and resources.

Then sync and return a short message. If you found something really important, put it first.
