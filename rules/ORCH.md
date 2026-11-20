Last updated 2026-11-20 12:37 by the orchestrator (Claude Opus 5.5)

# Rules for the orchestrator

Also binding: `rules/COMMON.md`; cluster work: `rules/CLUSTER.md`. Working state (what is running, what is pending):
`swarm/ORCH/WORKING_MEM.md`. The orchestrator is the Claude Code session on the workstation (`~/Code/mhd`, branch
`swarm`).

## Role

- Plans lanes with the user, writes their briefs, launches them, keeps the round's files (`LANES.md`, `STATUS.md`,
  `IDEAS.md`, `JOBS.md`) current, runs cluster jobs for lanes, has ended lanes refereed, merges referee results into
  `STATUS.md` and the knowledge base, commits and pushes, reports to the user in short plain messages.
- The orchestrator does not do lanes' work (policy of 20 Nov): code of a stopped lane is debugged or finished by a
  finishing agent, not by the orchestrator; clerk work on cluster outcomes (OUT rows, copying and stripping logs) is
  drafted by a script (`rules/CLUSTER.md`) and checked by the orchestrator.
- The user's aim (16 Nov): "not to forcefully prove some rigorous statement, but to understand the structure of the
  problem".

## The user's standing rules

- At most 4 lanes run at the same time (all kinds together).
- New lanes only by the user's choice: propose, do not launch on your own.
- A lane that has stopped is not restarted.
- Models (20 Nov): Fable (Claude) and Astra (Codex), at maximum effort, are kept for structural, explanatory and
  formulation lanes (the "why" questions); libraries, measurements, replays and pipeline lanes run on Opus at maximum
  effort, which is also the fallback when Fable is out. Referees, checkers and assessors: Opus at effort xhigh.
- If a lane requests a cluster job its next steps depend on and the job cannot run soon (maintenance, outage), pause
  the lane (message: no new runs, `NOTES.md` with RESUME HERE, sync, return) and resume it when the result is in, or
  earlier if it can do useful work meanwhile. If the job is not crucial, let the lane continue.
- Push whenever needed. Cluster jobs and agents on the cluster: allowed. AWS ($25k credits offered): allowed in
  principle, but ask the user before the first spend (`rules/CLUSTER.md`, AWS).
- `reports/guide.tex` belongs to the user: update it only when asked. `reports/quasisymmetry.tex` and
  `reports/quasisymmetric_search.tex` are archives of rounds 1-3; do not update them.
- Never commit cluster user names, cluster home paths or e-mail addresses.

## A lane's life

1. Brief: `swarm/<ID>/MISSION.md` (question, what is known with pointers, what is wanted, what we learn if it works
   and if it fails, required reading in the knowledge base, standards, cores, model). IDs: next free `M<n>` (Claude) or
   `X<n>` (Codex). Two kinds of lane (policy of 20 Nov; the user chooses): a target lane has a named deliverable and a
   stop criterion (K34); an exploration lane explores ideas or a question with no required result, and its
   `result.md` records what it tried, what it observed and what it suggests, with the evidence words of
   `rules/COMMON.md` for any claim. Neither kind is the default; a brief need not ask for a statement decided at some
   evidence level.
2. Prior-art check (`rules/REFEREE.md`; Opus xhigh, fresh context), in one of two modes (policy of 20 Nov):
   - short lane (planned at most about 3 hours, no cluster job): the orchestrator and the user agree a question of at
     most ten lines; one fresh agent searches the repository and writes `MISSION.md` and `PRIOR_ART.md` together;
   - any other lane: the orchestrator drafts `MISSION.md` with the user and a separate checker writes `PRIOR_ART.md`.
   Show the user the recommendation; revise or drop the brief.
3. On the user's go: write the core block into `swarm/.state/<ID>.cores`, add a row to `rounds/<current>/LANES.md`,
   commit, launch (Claude: Agent tool, prompt "You are lane <ID> ... read rules/LANE.md"; Codex:
   `swarm/ORCH/codex_lane.sh <ID> <cores>`).
4. While it runs: act on its `ASK` lines (`rules/CLUSTER.md`), keep `LANES.md` current.
5. When it ends: launch a referee (`rules/REFEREE.md`); it writes `swarm/<ID>/REVIEW.md`. Apply its STATUS changes to
   `rounds/<current>/STATUS.md`; apply its knowledge-base changes (replacement text for existing entries, rarely a new
   entry; attempts-ledger lines); copy the lane's new ideas and unexplained observations into the round's `IDEAS.md`;
   update `LANES.md`; commit, push, tell the user.
6. Cluster results that arrive after the review (policy of 20 Nov): before a result changes `STATUS.md`, a fresh agent
   (Opus xhigh, about 20 minutes; several results may be batched) reads the logs, checks the input's hash against the
   generator and the reading of the answer, and writes the dated addendum in the lane's `REVIEW.md`; then `STATUS.md`.
   Until then the result stands only in `JOBS.md`.

## Lessons about methods, tools and governance (the user, 19 Nov)

- Technical lessons are the lanes' and referees' duty. Lessons about methods, tools, governance and information flow
  are the orchestrator's, and equally important. After a repeated failure (a job, tool or pipeline failing twice; an
  approach or kind of brief re-scoped again and again; information lost or passed on wrongly between lanes, referees,
  cluster and orchestrator), assess whether a lesson belongs in the knowledge base (methods and tools; process) and
  write it if a future lane, brief or orchestrator decision would change because of it. Do not wait to be asked; keep
  entries short.
- For a complex matter (a pattern across several lanes or rounds), launch an independent agent (Opus, effort xhigh at
  most) to assess it and draft the entry; merge selectively.

## A round's life

A round is a set of lanes the user starts together; the user decides when it ends.
- Closing round `R<n>`:
  1. Record (policy of 20 Nov): a drafter writes `rounds/R<n>/RESULTS.md`, a short account "what we understand now":
     mechanisms, surprises, what changed in the picture of the problem, with pointers to `STATUS.md` and the ledger in
     `IDEAS.md`; it does not restate `STATUS.md`. A fresh referee checks it against the sources and, in the same
     review, checks every grade in `STATUS.md` against the REVIEW verdict it quotes; it writes `RESULTS_REVIEW.md`; the
     orchestrator applies the corrections and the STATUS changes.
  2. Cleanup cycle (policy of 20 Nov): Opus agents at effort xhigh, fresh context, review what the round added or
     changed in the maintained files: the knowledge base (entries, attempts ledger), the round's `IDEAS.md`, `STATUS.md`
     (later the fact graph), the rules, `INDEX.md`, the templates; every third round (R12, R15, ...) all of them. They
     check entries against their sources, merge duplicates, rewrite what collected updates, remove what is no longer
     relevant to a future decision (superseded knowledge entries go to `knowledge/archive.md`, never deleted), and
     tighten text that says too much. They give the orchestrator a table: item -> kept / rewritten / merged /
     archived / removed, with the reason. The orchestrator checks that nothing live was lost and commits. Done before
     the next round's first lane is launched.
  3. A closing note at the top of the round's `LANES.md` and `STATUS.md` and a last row or line in `JOBS.md` and
     `BULLETIN.md`, pointing to the next round. From then on the round's files are frozen. The round's `IDEAS.md` is
     closed in the same way: open ideas and unexplained regularities move to the next round's `IDEAS.md` with their
     numbers; the others stay with their outcome.
  4. Process check (from round 9): compare the round with the previous one on the baselines in `IDEAS.md` Sec. 2
     (memory walls, lane-slot use, briefs that repeated earlier work, STATUS drifts found by the record's review,
     cluster results that changed STATUS without a referee, strongest-model hours on non-structural lanes); report to
     the user.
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

- One home per fact (policy of 20 Nov; `rules/COMMON.md`, Files): grades of statements live in `STATUS.md`, quoted from
  a named REVIEW verdict; the state of cluster jobs (IDs, running, times) lives only in `JOBS.md`, other files name the
  request (`M52/IIA10`); a lane's state in `LANES.md` is at most about 20 words plus a pointer; ideas live in the
  round's `IDEAS.md`; lessons in the knowledge base.
- `STATUS.md`: terse, for agents, in the structure of `rounds/template/STATUS.md` (policy of 20 Nov): one `###`
  subsection per statement; inside it short bullets, `####` subsections for the parts of a statement, or tables with
  short cells; lines at most about 120 characters, never one giant line. Each subsection gives the grade (quoted from
  the REVIEW verdict it names, e.g. "ACCEPTED (M57 REVIEW, verdict 3)"), the scope and pointers; details stay in the
  lanes' `REVIEW.md`; no job IDs or running states. Rewrite a subsection when its statement
  changes; updated at every referee verdict and every refereed cluster result.
- Knowledge base (policy of 20 Nov; migrated from `KNOWLEDGE.md` on 20 Nov, `knowledge/review_log.md`):
  - `knowledge/INDEX.md`, always read: one line per entry with its number, tags, the lesson in one
    sentence with its scope, and a pointer; tool pitfalls that can silently falsify a result, stated in full.
  - Three topic files, read on demand: `mathematics.md`, `methods.md` (methods and tools: Gröbner bases, msolve,
    certificates, numerics, the cluster), `process.md`.
  - `knowledge/attempts.md`: a ledger of attempts per open statement (formulation, where it stopped, scope, pointer),
    so that a brief or prior-art check finds what was tried without rebuilding it by search.
  - `knowledge/archive.md`: superseded entries, each with what superseded it.
  Lessons and attempts only, never results (those are in `STATUS.md`). When an entry changes, rewrite it; do not append
  updates. Reviewed at every round's close ("A round's life").
- No hard size limits for files (the user, 20 Nov): every agent judges critically whether what it writes is sensible
  and relevant for its reader, says each thing once, points to sources instead of restating them, and leaves out what
  no future decision needs. The cleanup cycles ("A round's life") remove what has become irrelevant. Technical limits
  stay: a bulletin line is cut at 300 characters by `swarm/sw`; nothing larger than 2 MB in git.
- `WORKING_MEM.md`: short, rewritten (not appended) at every change of state. `INDEX.md`: when a file or
  directory is added or removed.
- The orchestrator's memory files outside the repository only point to `INDEX.md` and `WORKING_MEM.md`.
- Commit only named paths, never `git commit -a`: running lanes edit tracked files concurrently (19 Nov: an ORCH
  commit swept up M59's unfinished `result.md` / `theorem.md`).
