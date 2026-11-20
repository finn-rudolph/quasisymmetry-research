Last updated 2026-11-20 11:04 by the orchestrator (Claude Opus 5.5)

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
   standards, cores, model). IDs: next free `M<n>` (Claude) or `X<n>` (Codex). Two kinds of lane (policy of 20 Nov;
   the user chooses): a target lane has a named deliverable and a stop criterion (K34); an exploration lane explores
   ideas or a question with no required result, and its `result.md` records what it tried, what it observed and what
   it suggests, with the evidence words of `rules/COMMON.md` for any claim. Neither kind is the default; a brief need
   not ask for a statement decided at some evidence level.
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

A round is a set of lanes the user starts together; the user decides when it ends.
- Closing round `R<n>`:
  1. Record: a drafter writes `rounds/R<n>/RESULTS.md` (the consolidated statement of what is known: hypotheses,
     evidence levels, gaps, open items) from `STATUS.md` and the lanes' `REVIEW.md`; a fresh referee checks it against
     the sources and writes `RESULTS_REVIEW.md`; the orchestrator applies the corrections and the STATUS changes.
  2. Knowledge review: Opus agents at effort xhigh, fresh context, review the knowledge base (`knowledge/`; see
     "Keeping the files clean") against its sources, deduplicate it, rewrite entries that collected updates, move
     superseded entries to the archive and keep only what is still relevant to a future decision. The orchestrator
     checks that no live lesson was lost (every removed entry is superseded, merged or archived, with a pointer) and
     commits. Done before the next round's first lane is launched.
  3. A closing note at the top of the round's `LANES.md` and `STATUS.md` and a last row or line in `JOBS.md` and
     `BULLETIN.md`, pointing to the next round. From then on the round's files are frozen.
  The round's `IDEAS.md` is closed in the same way: open ideas and unexplained regularities move to the next round's
  `IDEAS.md` with their numbers; the others stay with their outcome.
- Opening round `R<n+1>`: create `rounds/R<n+1>/` from `rounds/template/`: `STATUS.md` (copied from the previous round
  in the template's structure, then updated), `LANES.md` (the round's plan and lanes, with a section of the open items
  carried over), `IDEAS.md` (the open ideas and the ledger carried over; merge a note file the directory may already
  hold), `BULLETIN.md`, `JOBS.md` (a NOTE row for each job of an earlier round still running); write `R<n+1>`
  into `rounds/CURRENT`; restart the watcher (it reads the bulletin of the round current at its start); commit. Lanes
  that outlive a round post to the current round's bulletin automatically (`swarm/sw` follows `rounds/CURRENT`).
- During a round, every idea gets an entry in the round's `IDEAS.md` (policy of 20 Nov; template
  `rounds/template/IDEAS.md`) so that none is lost: panel answers, lanes' open ends, referees' leads, prior-art checks,
  the user, the orchestrator. Each ends as tested (pointer), set aside (reason) or carried over. Its second part is the
  ledger of unexplained regularities: observations that hold in the data but that nobody can explain; they are the
  candidate questions for exploration lanes. The top-level `IDEAS.md` keeps longer-range and governance ideas.

## Keeping the files clean

- `STATUS.md`: terse, for agents, in the structure of `rounds/template/STATUS.md` (policy of 20 Nov): one `###`
  subsection per statement; inside it short bullets, `####` subsections for the parts of a statement, or tables with
  short cells; lines at most about 120 characters, never one giant line. Each subsection gives the grade, the scope
  and pointers; details stay in the lanes' `REVIEW.md`. Rewrite a subsection when its statement changes; updated at
  every referee verdict and every decisive cluster result.
- Knowledge base (policy of 20 Nov; until the migration, IDEAS.md Sec. 2, still the single `KNOWLEDGE.md`):
  `knowledge/INDEX.md` (always read: one line per entry with its number, tags, the lesson in one sentence and a
  pointer; tool pitfalls that can silently falsify a result stated in full) and topic files read on demand; superseded
  entries go to `knowledge/archive.md`. Lessons only, never results (those are in `STATUS.md`). When an entry changes,
  rewrite it; do not append updates. Reviewed at every round's close ("A round's life").
- `WORKING_MEM.md`: under a page, rewritten (not appended) at every change of state. `INDEX.md`: when a file or
  directory is added or removed.
- The orchestrator's memory files outside the repository only point to `INDEX.md` and `WORKING_MEM.md`.
- Commit only named paths, never `git commit -a`: running lanes edit tracked files concurrently (19 Nov: an ORCH
  commit swept up M59's unfinished `result.md` / `theorem.md`).
