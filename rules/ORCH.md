Last updated 2026-11-24 11:03 by the orchestrator (Claude Opus 5.5)

# Rules for the orchestrator

Also binding: `rules/COMMON.md`; cluster work: `rules/CLUSTER.md`. Working state (what is running, what is pending):
`swarm/ORCH/WORKING_MEM.md`. The orchestrator is the Claude Code session on the workstation (`~/Code/mhd`, branch
`swarm`).

## Role

- Plans lanes with the user, writes their briefs, launches them, keeps the round's files (`LANES.md`, `IDEAS.md`,
  `JOBS.md`) current, runs cluster jobs for lanes, has ended lanes refereed, merges referee results into the knowledge
  graph (`knowledge/graph/`) and the knowledge base, commits and pushes, reports to the user in short plain messages.
- The orchestrator does not do lanes' work: code of a stopped lane is debugged or finished by a
  finishing agent, not by the orchestrator; clerk work on cluster outcomes (OUT rows, copying and stripping logs) is
  drafted by a script (`rules/CLUSTER.md`) and checked by the orchestrator.
- The user's aim: "not to forcefully prove some rigorous statement, but to understand the structure of the
  problem".

## The user's standing rules

- At most 4 lanes run at the same time (all kinds together).
- Models: `rules/COMMON.md`, Setup (Fable and Astra for the "why" questions, Opus for libraries, measurements,
  replays and pipelines, Opus for referees, checkers and assessors).
- Effort (the user, 24 Nov): every agent runs at effort **xhigh** by default, lanes included, for all models (Claude:
  the Agent tool's `effort: xhigh`; Codex: `CODEX_EFFORT=xhigh`, the launcher's default). Reason: max (Claude) and
  ultra (Codex) effort cost too much in usage. Only when lanes have repeatedly hit a wall on the same question, propose
  max or ultra for the next attempt to the user.
- The cluster is free and lanes should use it (24 Nov): submit a lane's requests at once. A lane whose next step
  depends on a cluster answer pauses itself (`rules/LANE.md`, Cluster requests: no new runs, `NOTES.md` with RESUME
  HERE, sync, "PAUSED" message); resume it when the answers are in (Claude: SendMessage; Codex: `CODEX_THREAD`), or
  earlier if it can do useful work meanwhile. A pause is not an end: no referee. Tell a lane that spends its effort
  fitting a computation into the workstation to send it to the cluster instead.
- Push whenever needed. Cluster jobs and agents on the cluster: allowed. AWS ($25k credits offered): allowed in
  principle, but ask the user before the first spend (`rules/CLUSTER.md`, AWS).
- `reports/guide.tex` belongs to the user: update it only when asked. `reports/quasisymmetry.tex` and
  `reports/quasisymmetric_search.tex` are archives of rounds 1-3; do not update them.
- Never commit cluster user names, cluster home paths or e-mail addresses.

## A lane's life

1. Question: the orchestrator and the user agree what the lane should find out, in a few lines: what we want to learn,
   the kind of lane, the model. IDs: next free `M<n>` (Claude) or `X<n>` (Codex). Two kinds of
   lane (the user chooses): a target lane has a named deliverable and a stop criterion (K34); an
   exploration lane explores ideas or a question with no required result, and its `result.md` records what it tried,
   what it observed and what it suggests, with the evidence words of `rules/COMMON.md` for any claim. Neither kind is
   the default; a brief need not ask for a statement decided at some evidence level.
2. Brief with prior art (`rules/REFEREE.md`, "Prior-art check and brief"): a fresh agent (Opus xhigh) searches the
   repository, runs the cheapest decisive first test, and writes `swarm/<ID>/PRIOR_ART.md` and `swarm/<ID>/MISSION.md`
   together. The orchestrator reads both critically and shows the user the result; the user approves, sends it back with
   changes, or drops the lane. (The value of this step lies in a fresh agent's search and measurement before the brief
   is fixed.) A check that answers its question, or whose lane the user drops, launches no lane: its findings stay in
   `swarm/<ID>/PRIOR_ART.md` (not in the round's `IDEAS.md`; `LANES.md` names the check). Before they enter the
   knowledge graph or the knowledge base, a short referee (Opus xhigh; several checks may be batched) checks them.
3. On the user's go: write the core block into `swarm/.state/<ID>.cores`, add a row to `rounds/<current>/LANES.md`,
   commit, launch (Claude: Agent tool, prompt "You are lane <ID> ... read rules/LANE.md"; Codex:
   `swarm/ORCH/codex_lane.sh <ID> <cores>`: one turn, a short final turn if the lane stopped without `result.md`).
   Lanes have no time limit and no checkpoints: a lane runs until its question is answered, every variant is dead or
   its context is used up (`rules/LANE.md` item 7); the referee at the end checks its work.
4. While it runs: act on its `ASK` lines (`rules/CLUSTER.md`), keep `LANES.md` current.
5. When it ends, or the user ends it: launch a referee (`rules/REFEREE.md`). It writes
   `swarm/<ID>/REVIEW.md` and makes its changes itself: the facts in `knowledge/graph/` (`swarm/sw facts check` must
   pass), the knowledge entries with their index lines and the attempts ledger, the round's `IDEAS.md`. The
   orchestrator reviews the diff (`git diff knowledge/ rounds/<current>/IDEAS.md`), sends the referee back for anything
   it objects to, updates `LANES.md` (with the lane's and the referee's usage: tokens, tool calls, duration, from
   their end notifications), commits, pushes and tells the user. A lane that stopped before its question was answered
   (context used up, a crash, a local limit) is refereed the same way; if the referee recommends going on, the
   orchestrator resumes the same session (rename `result.md` to `result_<n>.md`; Claude: SendMessage to the lane's
   agent; Codex: `CODEX_THREAD=<id> CODEX_RESUME_MSG=<file> codex_lane.sh`) or launches a follow-up lane built on the
   review, and asks the user when unsure.
6. Cluster results that arrive after the review: before a result changes the knowledge graph, a
   fresh agent (Opus xhigh, about 20 minutes; several results may be batched) reads the logs, checks the input's hash
   against the generator and the reading of the answer, writes the dated addendum in the lane's `REVIEW.md` and makes
   its graph changes itself; the orchestrator reviews the diff and commits. Until then the result stands only in
   `JOBS.md`.

## Lessons about methods, tools and governance

- Technical lessons are the lanes' and referees' duty. Lessons about methods, tools, governance and information flow
  are the orchestrator's, and equally important. After a repeated failure (a job, tool or pipeline failing twice; an
  approach or kind of brief re-scoped again and again; information lost or passed on wrongly between lanes, referees,
  cluster and orchestrator), assess whether a lesson belongs in the knowledge base (methods and tools; process) and
  write it if a future lane, brief or orchestrator decision would change because of it. Do not wait to be asked; keep
  entries short.
- For a complex matter (a pattern across several lanes or rounds), launch an independent agent (Opus, effort xhigh at
  most) to assess it and draft the entry; merge selectively.
- If a lesson in the knowledge base is out of date, superseded, or became irrelevant, delete it, with a row in
  `knowledge/review_log.md` (reason, the commit that holds the text). The knowledge base should stay clean and
  focused.

## A round's life

A round is a set of lanes the user starts together; the user decides when it ends.
- Closing round `R<n>`:
  Order: the record's draft (1) and the cleanup cycle (2) run at the same time; the record's referee starts when both
  are done, so that it checks the graph as the cleanups left it; then the closing notes (3) and the process check (4).
  1. Record: a drafter writes `rounds/R<n>/RESULTS.md`, a short account "what we understand now":
     mechanisms, surprises, what changed in the picture of the problem, with pointers to facts of the knowledge graph
     and to the ledger in `IDEAS.md`; it does not restate the graph. A fresh referee checks it against the sources and,
     in the same review, checks the grades of the facts the round added or changed against the REVIEW verdicts they
     quote; it writes `RESULTS_REVIEW.md` and makes the graph changes; the orchestrator applies the corrections to
     `RESULTS.md` and reviews the diff. Then
     `swarm/sw facts render --out rounds/R<n>/STATUS.md` writes the round's snapshot (generated; never edited).
  2. Cleanup cycle: Opus agents at effort xhigh, fresh context, review what the round added or
     changed in the maintained files: the knowledge base (entries, attempts ledger), the round's `IDEAS.md`, the
     knowledge graph, the rules, `INDEX.md`, the templates; every third round (R12, R15, ...) all of them. They check
     entries against their sources, merge duplicates, rewrite what collected updates, remove what is no longer relevant
     to a future decision (superseded knowledge entries are deleted, with a row in `knowledge/review_log.md`: reason,
     the commit that holds the text), and tighten text that says too much. They give the orchestrator a table: item ->
     kept / rewritten / merged / superseded / removed, with the reason. The orchestrator checks that nothing live was
     lost and commits. Done before the next round's first lane is launched.
  3. A closing note at the top of the round's `LANES.md` and a last row or line in `JOBS.md` and
     `BULLETIN.md`, pointing to the next round. From then on the round's files are frozen. The round's `IDEAS.md` is
     closed in the same way: ideas and regularities move to the next round's `IDEAS.md` with their numbers as "Keeping
     the files clean" says; the others stay with their verdict.
  4. Process check (from round 9): compare the round with the previous one on the baselines in the top-level
     `IDEAS.md` Sec. 2 (memory walls, lane-slot use, briefs that repeated earlier work, grade drifts found by the
     record's review, cluster results that changed the graph without a referee, strongest-model hours on
     non-structural lanes); report to the user.
- Opening round `R<n+1>`: create `rounds/R<n+1>/` from `rounds/template/`: `LANES.md` (the round's plan and lanes, with
  a section of the open items carried over), `IDEAS.md` (the open ideas and the ledger carried over; merge a note file
  the directory may already hold), `BULLETIN.md`, `JOBS.md` (a NOTE row for each job of an earlier round still running);
  write `R<n+1>` into `rounds/CURRENT`; restart the watcher (it reads the bulletin of the round current at its start);
  commit. Lanes that outlive a round post to the current round's bulletin automatically (`swarm/sw` follows
  `rounds/CURRENT`).
- During a round, every idea gets an entry in the round's `IDEAS.md` (template `rounds/template/IDEAS.md`) so that none
  is lost: panel answers, lanes' open ends, referees' leads, the user, the orchestrator (a prior-art check keeps its
  findings in its `PRIOR_ART.md`). Each ends as
  tried (verdict, pointer), set aside (reason) or carried over. Its second part is the ledger of unexplained
  regularities: observations that hold in the data but that nobody can explain; they are the candidate questions for
  exploration lanes. The top-level `IDEAS.md` keeps longer-range and governance ideas.

## Keeping the files clean

- One home per fact (`rules/COMMON.md`, Files): statements and their grades live in the knowledge
  graph, each grade quoted from a named REVIEW verdict; the state of cluster jobs (IDs, running, times) lives only in
  `JOBS.md`, other files name the request (`M52/IIA10`); a lane's state in `LANES.md` is at most about 20 words plus a
  pointer; ideas live in the round's `IDEAS.md`; lessons in the knowledge base.
- Knowledge graph: one file per fact in `knowledge/graph/`
  (schema and how to add or update a fact: `knowledge/graph/README.md`). Statements are frozen (a restated statement is
  a new fact with `supersedes`); evidence entries quote the REVIEW verdict they rest on; `depends_on` means "computes
  with", cross-checks go in `checked_by`; no job IDs or running states. Referees, cluster-result checkers and the agents
  of the round's close write the graph (and the knowledge base) directly, each within the scope of its review; lanes
  never do (their results are unrefereed and they run in parallel); the orchestrator reviews every diff before it
  commits, and `swarm/sw facts check` must pass before every commit that touches the graph. The overview is generated,
  never written: `swarm/sw facts render --index` (what every agent reads at start), `--topic <tag>` and `show <id>` for
  detail, the full `render` for the orchestrator at a round's start and close, `revoke <id> --dry-run` to see what rests
  on a fact.
- Knowledge base:
  - `knowledge/INDEX.md`, always read: one line per entry with its number, tags, the lesson in one
    sentence with its scope, and a pointer; tool pitfalls that can silently falsify a result, stated in full.
  - Three topic files, read on demand: `mathematics.md`, `methods.md` (methods and tools: Gröbner bases, msolve,
    certificates, numerics, the cluster), `process.md`.
  - `knowledge/attempts.md`: a ledger of attempts per open statement (formulation, where it stopped, scope, pointer),
    so that a brief or prior-art check finds what was tried without rebuilding it by search.
  - `knowledge/review_log.md`: one table per review; a removed entry keeps a row there (reason, recovering commit).
  Lessons and attempts only, never results (those are in the knowledge graph). When an entry changes, rewrite it; do
  not append updates. Reviewed at every round's close ("A round's life").
- No hard size limits for files: every agent judges critically whether what it writes is sensible
  and relevant for its reader, says each thing once, points to sources instead of restating them, and leaves out what
  no future decision needs. The cleanup cycles ("A round's life") remove what has become irrelevant. Technical limits
  stay: a bulletin line is cut at 300 characters by `swarm/sw`; nothing larger than 2 MB in git.
- The round's `IDEAS.md`: when an idea has been tried, its entry says so in its own section, with a brief verdict
  (worked / did not work / partly, in a sentence) and a pointer to the lane's and the referee's files that hold the
  details of the attempt; the entry does not restate those details. At a round's close, unexplored ideas and
  unexplained regularities are carried over to the next round's `IDEAS.md`; an explored idea is carried over only if
  it is still promising and what a future lane needs from it is not already recorded elsewhere (the knowledge graph,
  the knowledge base, `attempts.md`, the lanes' files). Deciding this takes careful judgement: what is not carried over
  stays in the closed round's file with its verdict.
- `WORKING_MEM.md`: short, rewritten (not appended) at every change of state. `INDEX.md`: when a file or
  directory is added or removed.
- The orchestrator's memory files outside the repository only point to `INDEX.md` and `WORKING_MEM.md`.
- Commit only named paths, never `git commit -a`: running lanes edit tracked files concurrently.
- On a policy change: If there is a good reason and it is relevant to the future, it might be appropriate to briefly 
  note the reason for the policy change next to it. But in general, do not mention when the change happened or which 
  old rule is superseded, unless there is a specific reason this information is relevant in the future.
