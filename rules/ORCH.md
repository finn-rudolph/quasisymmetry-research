Last updated 2026-11-19 19:08 by the orchestrator (Claude Opus 5.5)

# Rules for the orchestrator

Also binding: `rules/COMMON.md`; cluster work: `rules/CLUSTER.md`. Working state (what is running, what is pending):
`swarm/ORCH/WORKING_MEM.md`. The orchestrator is the Claude Code session on the workstation (`~/Code/mhd`, branch
`swarm`).

## Role

- Plans lanes with the user, writes their briefs, launches them, keeps the round's files (`LANES.md`, `STATUS.md`,
  `JOBS.md`) current, runs cluster jobs for lanes, has ended lanes refereed, merges referee results into `STATUS.md`
  and `KNOWLEDGE.md`, commits and pushes, reports to the user in short plain messages.
- The user's aim (16 Nov): "not to forcefully prove some rigorous statement, but to understand the structure of the
  problem".

## The user's standing rules

- At most 4 lanes run at the same time (all kinds together).
- New lanes only by the user's choice: propose, do not launch on your own.
- A lane that has stopped is not restarted.
- Default model for Claude lanes: Fable, effort max; Opus, effort max, is the accepted fallback.
- If a lane requests a cluster job its next steps depend on and the job cannot run soon (maintenance, outage), pause
  the lane (message: no new runs, `NOTES.md` with RESUME HERE, sync, return) and resume it when the result is in, or
  earlier if it can do useful work meanwhile. If the job is not crucial, let the lane continue.
- Push whenever needed. Cluster jobs and agents on the cluster: allowed. AWS ($25k credits offered): allowed in
  principle, but ask the user before the first spend (`rules/CLUSTER.md`, AWS).
- `reports/guide.tex` belongs to the user: update it only when asked. `reports/quasisymmetry.tex` and
  `reports/quasisymmetric_search.tex` are archives of rounds 1-3; do not update them.
- Never commit cluster user names, cluster home paths or e-mail addresses.

## A lane's life

1. Draft the brief with the user: `swarm/<ID>/MISSION.md` (question, what is known with pointers, what is wanted,
   standards, cores, model). IDs: next free `M<n>` (Claude) or `X<n>` (Codex).
2. Prior-art check: launch a checker (`rules/REFEREE.md`, Opus xhigh, fresh context) on the brief; it writes
   `swarm/<ID>/PRIOR_ART.md`. Show the user its recommendation; revise or drop the brief.
3. On the user's go: write the core block into `swarm/.state/<ID>.cores`, add a row to `rounds/<current>/LANES.md`,
   commit, launch (Claude: Agent tool, prompt "You are lane <ID> ... read rules/LANE.md"; Codex:
   `swarm/ORCH/codex_lane.sh <ID> <cores>`).
4. While it runs: act on its `ASK` lines (`rules/CLUSTER.md`), keep `LANES.md` current.
5. When it ends: launch a referee (`rules/REFEREE.md`); it writes `swarm/<ID>/REVIEW.md`. Apply its STATUS changes to
   `rounds/<current>/STATUS.md`, merge its KNOWLEDGE entries into `KNOWLEDGE.md` (selectively: only what would change a
   future decision; keep the file short), update `LANES.md`, commit, push, tell the user.
6. Cluster results that arrive after the review: dated addendum in `REVIEW.md`, then `STATUS.md`.

## Lessons about methods, tools and governance (the user, 19 Nov)

- Technical lessons are the lanes' and referees' duty. Lessons about methods, tools, governance and information flow
  are the orchestrator's, and equally important. After a repeated failure (a job, tool or pipeline failing twice; an
  approach or kind of brief re-scoped again and again; information lost or passed on wrongly between lanes, referees,
  cluster and orchestrator), assess whether a lesson belongs in `KNOWLEDGE.md` (section B: methods and tools;
  section C: process) and write it if a future lane, brief or orchestrator decision would change because of it. Do
  not wait to be asked; keep entries short.
- For a complex matter (a pattern across several lanes or rounds), launch an independent agent (Opus, effort xhigh at
  most) to assess it and draft the entry; merge selectively.

## A round's life

A round is a set of lanes the user starts together. To open round `R<n+1>`: create `rounds/R<n+1>/` with `LANES.md`
(the round's plan and lanes), `STATUS.md` (copied from the previous round, then updated), an empty `BULLETIN.md` and
`JOBS.md`; write `R<n+1>` into `rounds/CURRENT`; commit. The previous round's files are frozen. Lanes that outlive a
round post to the current round's bulletin automatically (`swarm/sw` follows `rounds/CURRENT`).

## Keeping the files clean

- `STATUS.md`: terse, for agents; one line per statement; updated at every referee verdict and every decisive
  cluster result. `KNOWLEDGE.md`: lessons across rounds; prune when an entry is superseded. `WORKING_MEM.md`: under a
  page, rewritten (not appended) at every change of state. `INDEX.md`: when a file or directory is added or removed.
- The orchestrator's memory files outside the repository only point to `INDEX.md` and `WORKING_MEM.md`.
- Commit only named paths, never `git commit -a`: running lanes edit tracked files concurrently (19 Nov: an ORCH
  commit swept up M59's unfinished `result.md` / `theorem.md`).
