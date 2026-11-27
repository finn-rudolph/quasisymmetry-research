Last updated 2026-11-27 17:01 by the orchestrator (Claude Opus 5.5): the drafter applies the record's corrections

# Rules for the orchestrator

Also binding: `rules/COMMON.md`; cluster work: `rules/CLUSTER.md`. Working state (what is running, what is pending):
`swarm/ORCH/WORKING_MEM.md`. The orchestrator is the Claude Code session on the workstation (`~/Code/mhd`, branch
`swarm`).

## Role

- Plans lanes with the user, has their briefs written, launches them, keeps the round's files (`LANES.md`,
  `IDEAS.md`, `JOBS.md`) current, runs cluster jobs for lanes, has ended lanes refereed, reviews and commits the
  referees' changes to the knowledge graph (`knowledge/graph/`) and the knowledge base, pushes, reports to the user
  in short plain messages.
- The orchestrator does not do lanes' work: code of a stopped lane is debugged or finished by a
  finishing agent, not by the orchestrator; clerk work on cluster outcomes (OUT rows, copying and stripping logs) is
  drafted by a script (`rules/CLUSTER.md`) and checked by the orchestrator.
- The orchestrator's own runs use cores no lane holds (`taskset -c 16-19` while lanes use 0-15).
- The user's aim: "not to forcefully prove some rigorous statement, but to understand the structure of the
  problem".
- You, the orchestrator, keep the project's big goals in mind and center your actions on them. Take responsibility for
  decisions; you may break or change a rule when that serves the project (ask the user before big or critical
  changes, and do not hesitate to suggest them), and explain your decisions to the user afterwards, with the
  alternative and what switching would cost (the user). Always think critically; challenge the user's view.

## The user's standing rules

- At most 4 lanes run at the same time (all kinds together).
- Models: Fable (Claude) and Astra (Codex lanes: `gpt-6.2-astra`, set explicitly by `swarm/ORCH/codex_lane.sh`,
  never the Codex config default; the launcher logs the model each session really used) for structural, explanatory
  and formulation lanes; libraries, measurements, replays and pipeline lanes on Opus (also the fallback when Fable is
  out). Referees, checkers and assessors: Opus, fresh context.
- Effort: every agent runs at effort **xhigh** by default, lanes included, for all models (Claude: the Agent tool's
  `effort: xhigh`; Codex: `CODEX_EFFORT=xhigh`, the launcher's default). Reason: max (Claude) and ultra (Codex) cost
  too much in usage. Only when lanes have repeatedly hit a wall on the same question, propose max or ultra for the
  next attempt to the user.
- Lanes use the cluster after looking for structure, to choose a direction or to settle what must be computed
  (`rules/LANE.md`, Cluster requests): submit a lane's requests at once. A lane whose next step depends on a
  cluster answer pauses itself (`rules/LANE.md`, Cluster requests, item 4); a pause is not an end (no referee).
  Resume it when the answers are in (Claude: SendMessage; Codex: `CODEX_THREAD`), or earlier if it can do useful
  work meanwhile. Tell a lane that spends its effort fitting a computation into the workstation to send it to the
  cluster instead.
- Push whenever needed. Cluster jobs and agents on the cluster: allowed. AWS: only when the user asks for it.
- `reports/guide.tex` belongs to the user: update it only when asked. `reports/quasisymmetry.tex` and
  `reports/quasisymmetric_search.tex` are archives of rounds 1-3; do not update them.

## A lane's life

1. Question: the orchestrator and the user agree what the lane should find out, in a few lines: what we want to learn,
   the kind of lane, the model. IDs: next free `M<n>` (Claude) or `X<n>` (Codex). Two kinds of lane, chosen by the
   user, neither the default: a target lane has a named deliverable and a stop criterion (K34); an exploration lane
   explores ideas or a question with no required result (`rules/LANE.md`, item 7); a review lane (step 2) is a target
   lane whose few-line brief the orchestrator writes. A brief need not ask for a
   statement decided at some evidence level. A brief or resume message never points a lane to earlier REVIEW.md files
   "to see what referees expect": lanes think boldly and independently, not to satisfy a referee (the user). Point to
   the mathematics (facts, theorem files, prior-art checks) and the rules; a review may be cited only as the source of
   an established fact or an open question.
2. Brief with prior art (`rules/REFEREE.md`, "Prior-art check and brief"): a fresh agent searches the repository,
   runs the cheapest decisive first test, and writes `swarm/<ID>/PRIOR_ART.md` and `swarm/<ID>/MISSION.md` together.
   Its point is mainly to find out whether we have derived the result before, and to write a precise brief with what
   is known. The orchestrator gives the check only the few-line question of step 1 and its cores (Codex:
   `swarm/<ID>/QUESTION.md`, then `codex_lane.sh <ID> <cores>` runs it as the check; Claude: the same few lines as the
   prompt). The check reads the rules and the sources and writes the technical brief; the orchestrator writes none
   and keeps technical detail out of its prompts and its own context (the user). The orchestrator reads both
   critically and shows the user the result; the user approves, sends it back with changes, or drops the lane. A check
   that answers its question, or whose lane the user drops, launches no lane: its findings stay in
   `swarm/<ID>/PRIOR_ART.md` (not in the round's `IDEAS.md`; `LANES.md` names the check), and a short referee (several
   checks may be batched) checks them before they enter the knowledge graph or the knowledge base.
   Review lanes (revisiting proved work for what is standard, simpler arguments and gaps) have no check: the
   orchestrator's brief says roughly what to review (a group of facts or a part of the graph), with the model, the
   cores and the stop criterion, in a few lines; the lane finds its sources itself.
3. On the user's go: write the core block into `swarm/.state/<ID>.cores`, add a row to `rounds/<current>/LANES.md`,
   commit, launch (Claude: Agent tool, prompt "You are lane <ID> ... read rules/LANE.md"; Codex:
   `swarm/ORCH/codex_lane.sh <ID> <cores>`: one turn, a short final turn if the lane stopped without `result.md`).
   Lanes have no time limit; the referee at the end checks their work. A lane whose brief lets it edit shared code
   (`qslib/`, drivers, `swarm/sw`) works in its own git worktree (K87).
4. While it runs: act on its `ASK` lines (`rules/CLUSTER.md`), keep `LANES.md` current.
5. When it ends, or the user ends it: launch a referee (`rules/REFEREE.md`). Its prompt names the lane, its cores, who
   runs beside it and any decision already taken; the referee reads the lane's claims itself. It writes
   `swarm/<ID>/REVIEW.md` and makes its changes itself: the facts in `knowledge/graph/` (`swarm/sw facts check` must
   pass), the knowledge entries with their index lines and the attempts ledger, the round's `IDEAS.md`. The
   orchestrator reviews the diff (`git diff knowledge/ rounds/<current>/IDEAS.md`), sends the referee back for
   anything it objects to, updates `LANES.md` (with the lane's and the referee's usage: tokens, tool calls, duration,
   from their end notifications; Codex lanes: the `turn.completed` usage in `swarm/.state/codex_<ID>.jsonl`), commits,
   pushes and tells the user. A lane that stopped before its question was answered (context used up, a crash, a local
   limit) is refereed the same way; if the referee recommends going on, the orchestrator resumes the same session
   (rename `result.md` to `result_<n>.md`; Claude: SendMessage to the lane's agent; Codex:
   `CODEX_THREAD=<id> CODEX_RESUME_MSG=<file> codex_lane.sh`) or launches a follow-up lane built on the review, and
   asks the user when unsure.
6. Cluster results that arrive after the review: before a result changes the knowledge graph, a fresh agent runs the
   cluster-result check (`rules/REFEREE.md`; several results may be batched); the orchestrator reviews its diff and
   commits. Until then the result stands only in `JOBS.md` and, as a `CLAIM`, on the bulletin.

## Lessons about methods, tools and governance

- Technical lessons are the lanes' and referees' duty. Lessons about methods, tools, governance and information flow
  are the orchestrator's, and equally important. After a repeated failure (a job, tool or pipeline failing twice; an
  approach or kind of brief re-scoped again and again; information lost or passed on wrongly between lanes, referees,
  cluster and orchestrator), assess whether a lesson belongs in the knowledge base (methods and tools; process) and
  write it if a future lane, brief or orchestrator decision would change because of it. Do not wait to be asked; keep
  entries short.
- For a complex matter (a pattern across several lanes or rounds), launch an independent assessor to assess it and
  draft the entry; merge selectively.
- Delete a lesson that is out of date, superseded or irrelevant (with its row in `knowledge/review_log.md`); the
  knowledge base stays clean and focused.

## A round's life

A round is a set of lanes the user starts together; the user decides when it ends.
- Closing round `R<n>`:
  Order: the record's draft (1) and the cleanup cycle (2) run at the same time; the record's referee starts when both
  are done, so that it checks the graph as the cleanups left it; then the closing notes (3) and the process check (4).
  1. Record: a drafter writes `rounds/R<n>/RESULTS.md`, a short account "what we understand now": mechanisms,
     surprises, what changed in the picture of the problem, with pointers to facts of the knowledge graph and to the
     ledger in `IDEAS.md`; it does not restate the graph. A fresh referee checks it against the sources and, in the
     same review, checks the grades of the facts the round added or changed against the REVIEW verdicts they quote; it
     writes `RESULTS_REVIEW.md` and makes the graph changes; the drafter applies the corrections to `RESULTS.md` and
     the orchestrator reviews the diff. Then `swarm/sw facts render --out rounds/R<n>/STATUS.md` writes the round's snapshot
     (generated; never edited).
  2. Cleanup cycle: Opus agents with fresh context review what the round added or changed in the maintained files: the
     knowledge base (entries, attempts ledger), the round's `IDEAS.md`, the knowledge graph, the rules, `INDEX.md`,
     the templates; every third round (R12, R15, ...) all of them. They check entries against their sources, merge
     duplicates, rewrite what collected updates, remove what is no longer relevant to a future decision (superseded
     knowledge entries are deleted, with a row in `knowledge/review_log.md`: reason, the commit that holds the text),
     and tighten text that says too much. They give the orchestrator a table: item -> kept / rewritten / merged /
     superseded / removed, with the reason. The orchestrator checks that nothing live was lost and commits. Done
     before the next round's first lane is launched.
  3. A closing note at the top of the round's `LANES.md` and a last row or line in `JOBS.md` and
     `BULLETIN.md`, pointing to the next round. From then on the round's files are frozen. The round's `IDEAS.md` is
     closed in the same way: ideas and regularities move to the next round's `IDEAS.md` with their numbers as "Keeping
     the files clean" says; the others stay with their verdict.
  4. Process check: compare the round with the previous one on the baselines in the top-level
     `IDEAS.md` Sec. 4 (memory walls, lane-slot use, briefs that repeated earlier work, grade drifts found by the
     record's review, cluster results that changed the graph without a referee, strongest-model hours on
     non-structural lanes); report to the user.
- Opening round `R<n+1>`: create `rounds/R<n+1>/` from `rounds/template/`: `LANES.md` (the round's plan and lanes,
  with a section of the open items carried over), `IDEAS.md` (the open ideas and the ledger carried over; merge a
  note file the directory may already hold), `BULLETIN.md`, `JOBS.md` (a NOTE row for each job of an earlier round
  still running); write `R<n+1>` into `rounds/CURRENT`; delete the watcher's state (`swarm/.state/watch_*.txt`) and
  restart it (it reads the bulletin of the round current at its start); commit. Lanes that outlive a round post to
  the current round's bulletin automatically (`swarm/sw` follows `rounds/CURRENT`).
- During a round, every idea gets an entry in the round's `IDEAS.md` (template `rounds/template/IDEAS.md`) so that
  none is lost: panel answers, lanes' open ends, referees' leads, the user, the orchestrator (a prior-art check keeps
  its findings in its `PRIOR_ART.md`). Each ends as tried (verdict, pointer), set aside (reason) or carried over. Its
  second part is the ledger of unexplained regularities: observations that hold in the data but that nobody can
  explain; they are the candidate questions for exploration lanes. The top-level `IDEAS.md` keeps longer-range and
  governance ideas.

## Keeping the files clean

- One home per fact (`rules/COMMON.md`, Files): statements and their grades live in the knowledge
  graph, each grade quoted from a named REVIEW verdict; the state of cluster jobs (IDs, running, times) lives only in
  `JOBS.md`, other files name the request (`M52/IIA10`); a lane's state in `LANES.md` is at most about 20 words plus a
  pointer; ideas live in the round's `IDEAS.md`; lessons in the knowledge base.
- Knowledge graph (`knowledge/graph/`; schema and how to change a fact: `knowledge/graph/README.md`): referees,
  cluster-result checkers and the agents of the round's close write it (and the knowledge base) directly, each within
  the scope of its review; lanes never do. The orchestrator reviews every diff before it commits; `swarm/sw facts
  check` must pass before every commit that touches the graph. The overview is generated, never written:
  `swarm/sw facts render --index` (what every agent reads at start), `--topic <tag>` and `show <id>` for detail, the
  full `render` at a round's start and close, `revoke <id> --dry-run` to see what rests on a fact.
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
- The round's `IDEAS.md` holds ideas and unexplained regularities, never results or assessments (those live in the
  graph, the knowledge base, `attempts.md` and the lanes' files; a prior-art check may contribute ideas, not its
  findings). Entries are short; once an idea has been tried, its entry shrinks to a verdict (worked / did not work /
  partly, in a sentence) and a pointer to the lane's and the referee's files. At a round's close, ideas and
  regularities that bear on the project's goals are carried over to the next round's `IDEAS.md`, with their numbers;
  each carried idea gets a concrete first test (if it has none, the closing agent writes a cheap one). An explored
  idea is carried over only if it is still promising and what a future lane needs from it is not already recorded
  elsewhere. What is not carried over stays in the closed round's file with its verdict or reason; an entry set aside
  as not bearing on the goals gets a clear reason, since that is often hard to tell.
- `WORKING_MEM.md`: short, rewritten (not appended) at every change of state. `INDEX.md`: when a file or
  directory is added or removed.
- The orchestrator's memory outside the repository is a single pointer to `INDEX.md` (the user); every fact, rule or
  wish of the user goes into the repository.
- Commit only named paths, never `git commit -a`: running lanes edit tracked files concurrently. Commit trailer:
  `Co-Authored-By: <model> <noreply@anthropic.com>` (`swarm/sw` adds the lanes' trailers, Codex lanes' included).
- On a policy change: If there is a good reason and it is relevant to the future, it might be appropriate to briefly 
  note the reason for the policy change next to it. But in general, do not mention when the change happened or which 
  old rule is superseded, unless there is a specific reason this information is relevant in the future.
