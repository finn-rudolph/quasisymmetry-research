Last updated 2026-11-24 12:03 by the rules cleanup (Claude Opus 5.5)

# Rules cleanup: proposals (2026-11-24)

The orchestrator changed the brief: propose only, apply nothing. Nothing under `rules/` was edited; the only
change there is the user's own uncommitted deletion in `rules/CLUSTER.md`. This file is the only file written in the
repository. The proposals below are exact old -> new pairs, numbered and grouped so that they can be accepted one
by one.

## Summary

Sizes (lines), now -> after all A-D proposals (A11 left out: it is the alternative to C3):

| File | now | after A-D | after A-D + E9 + E10 |
|---|---|---|---|
| COMMON.md | 112 | 107 | 127 |
| LANE.md | 113 | 108 | 79 |
| REFEREE.md | 77 | 76 | 76 |
| ORCH.md | 176 | 165 | 165 |
| CLUSTER.md | 99 | 92 | 92 |
| total | 577 | 548 | 539 |

The saving in lines is small (5 %). Most of the text is substantive. The gain is in other places: one copy of
each rule, no dangling pointers, five rules no longer contradicting each other, and duties moved to the role that
reads them. E9 and E10 are restructurings: they move the msolve rules and the `swarm/sw run` limits out of
LANE.md, into COMMON.md and qslib/README.md. Referees and checkers use both but never read LANE.md.

Main findings:
- Duplicates. Who commits is stated three times. The no-secrets rule is stated twice. The model policy is in
  COMMON.md and again in ORCH.md. "Opus xhigh" is repeated five times inside ORCH.md, besides the Effort rule.
  The cluster policy is in COMMON.md, twice in LANE.md, and in ORCH.md and CLUSTER.md. The pause protocol is in
  LANE.md and ORCH.md. The rules for reading an msolve answer are in LANE.md, qslib/README.md, knowledge/INDEX.md
  and COMMON.md. The cluster-result check is described in REFEREE.md, ORCH.md and CLUSTER.md. The size principle
  is in ORCH.md and twice in REFEREE.md. The review_log rule is three times in ORCH.md. "Pull before submitting"
  is twice in CLUSTER.md. The graph schema is in ORCH.md and in knowledge/graph/README.md.
- Contradictions: 17, listed after the proposals. The ones that matter:
  - "A user may raise a pending job's time limit" against the later lesson that users cannot (X1).
  - "2-3 GB each" against the new SW_MEM_GB rule (X2).
  - Who writes IDEAS.md (X3).
  - `SW_TIMEOUT` up to 3 h against "no runs of hours here" (X5).
  - Lanes told to run `git ls-files` and `git add -f`, although no git is allowed for them (X7).
  - Who may read on the cluster (X8).
  - The Codex launcher forces a paused lane to write result.md and stop (X14, outside rules/).
- Stale entries:
  - the AWS pointers that dangle after the user's deletion;
  - the Role line "merges referee results into the knowledge graph";
  - "(from round 9)";
  - dates and incident notes (M79's referee, M81/ARCS, M83, node failures of 11-23, "hand-written times were
    wrong twice"). ORCH.md's own rule "On a policy change" says not to keep them.
- Misplaced rules:
  - the model policy and the commit trailer belong to the orchestrator only;
  - "no hard size limits" binds every agent but sits in ORCH.md;
  - "briefs need not ration cluster requests" sits in CLUSTER.md, which brief writers do not read;
  - two duties of the cluster-result checker (compare the commit a restarted job ran; a master answer needs a
    0.11.0 run that agrees) are stated only in CLUSTER.md, which checkers do not read.

The five most important proposals:
1. Outside rules/, `swarm/ORCH/codex_lane.sh`: a Codex lane that pauses for cluster jobs ends its turn without
   result.md. The launcher then runs its final turn: "Write it now ... Start no new computations". This defeats
   the pause rule of 24 Nov. Skip the final turn when the lane's last message starts with "PAUSED" (item O1).
2. C5: give the cluster-result checker the two duties it cannot see today (the commit at restart, the 0.11.0
   cross-check of a master answer).
3. E1: decide between `SW_TIMEOUT` "up to 10800" and "no runs of hours here". Recommended: runs of up to an hour
   locally, everything longer on the cluster.
4. E9 + E10: one home in COMMON.md for the msolve rules and for the `swarm/sw run` limits with "an unfinished run
   is not a result". Referees and checkers use both and do not read LANE.md.
5. E2 and E6:
   - E2: lanes are told to use git commands they are forbidden to run.
   - E6: the watcher's saved ASK count must be deleted when a round opens; otherwise ASK lines on the new
     bulletin are missed.

Also wrong as the rules stand:
- B1. The scontrol advice in CLUSTER.md fails.
- E14. A command-line `--exclude` replaces the drivers' `#SBATCH --exclude=node1305`. Excluding only the new bad
  nodes on the command line readmits node1305.
- E7. Four of the six drivers end COMPLETED when their command fails, so `afternotok` does not fire on them
  (K37).
- E4. K76 cites a rule "NOTES.md in plain prose (item 2)" that no rule file contains.

## How to apply

- Line numbers refer to the working tree as it is now, with `rules/CLUSTER.md` after the user's deletion.
- Each old text occurs exactly once in its file, so a proposal can be applied by exact string replacement.
- The A-D proposals do not overlap; apply any subset in any order.
- The A-D sizes were computed on scratch copies. The scratch copies, the script and the results (temporary) are in
  `/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad/` (`proposals.py`,
  `render.py`, `after/`).
- Some E proposals quote the text as it reads after an A-D proposal (marked "text as it reads after X"). If X is
  rejected, adapt the quote.
- Exclusive pairs:
  - A11 is the alternative to C3.
  - E13 is not needed if E10 is accepted.
- C1 leaves a short line in CLUSTER.md, Cost: rewrap that paragraph when applying.
- Refresh the first line of every changed file from `date '+%Y-%m-%d %H:%M'`.
- Every new line is at most 118 characters.
- Optional, mechanical: rewrap the remaining lines of 119-120 characters. The files were wrapped at 120:
  - COMMON.md 44 (E2 rewrites it);
  - LANE.md 18, 68, 78;
  - ORCH.md 64, 99, 107, 120, 122, 126, 168;
  - CLUSTER.md 53.
- Left alone on purpose:
  - COMMON.md "General principles" (the user's section; no change suggested; lines 10-14 end in spaces);
  - ORCH.md "On a policy change" (the user's wording; two lines end in spaces).

## Proposals

### A. Duplicates and dangling references (mechanical)

#### A1. ORCH.md: dangling pointer to the deleted AWS section
- Reason: `rules/CLUSTER.md` no longer has an AWS section (the user's deletion); the rule itself (ask before the first
  spend) stays here.
- Changes behaviour: none

`rules/ORCH.md`, lines 34-35, old:

```text
- Push whenever needed. Cluster jobs and agents on the cluster: allowed. AWS ($25k credits offered): allowed in
  principle, but ask the user before the first spend (`rules/CLUSTER.md`, AWS).
```

new:

```text
- Push whenever needed. Cluster jobs and agents on the cluster: allowed. AWS ($25k credits offered): allowed in
  principle, but ask the user before the first spend.
```

#### A2. CLUSTER.md: dangling pointer "When to spend more"
- Reason: The section was deleted by the user; the AWS rule lives in ORCH.md, standing rules.
- Changes behaviour: none

`rules/CLUSTER.md`, line 24, old:

```text
  justification. AWS costs money ("When to spend more").
```

new:

```text
  justification. AWS costs money (`rules/ORCH.md`, standing rules).
```

#### A3. ORCH.md: the no-secrets commit rule stated twice
- Reason: Same rule as `rules/COMMON.md`, Git (binding for the orchestrator too).
- Changes behaviour: none

`rules/ORCH.md`, line 38, old:

```text
- Never commit cluster user names, cluster home paths or e-mail addresses.
```

new: delete.

#### A4. COMMON.md: who commits, stated three times
- Reason: Lanes: `rules/LANE.md` item 1 (in more detail); referees and checkers: `rules/REFEREE.md` intro;
  orchestrator: `rules/ORCH.md`, "A lane's life" 5. Each role file keeps its own copy.
- Changes behaviour: none

`rules/COMMON.md`, lines 38-39, old:

```text
- Lanes never run git themselves; `swarm/sw` commits for them. Referees and checkers do not commit; the orchestrator
  does.
```

new: delete.

#### A5. COMMON.md: the cluster bullet restates the lanes' cluster rule
- Reason: "freely and pause ... instead of fitting computations into the workstation" is the lanes' rule and is stated
  in full in `rules/LANE.md`, Cluster requests; referees and checkers do not need it.
- Changes behaviour: none

`rules/COMMON.md`, lines 103-105, old:

```text
- Cluster (MIT Engaging): free; only the orchestrator uses it; lanes request jobs freely and pause for the answers
  instead of fitting computations into the workstation (`rules/LANE.md`, Cluster requests). Details:
  `rules/CLUSTER.md`.
```

new:

```text
- Cluster (MIT Engaging): free; only the orchestrator uses it; lanes request jobs (`rules/LANE.md`, Cluster
  requests). Details: `rules/CLUSTER.md`.
```

#### A6. LANE.md: the start reading list restates COMMON.md
- Reason: `rules/COMMON.md`, Files ("Read before you start") lists PROBLEM_STATEMENT.md, the facts index and
  knowledge/INDEX.md for every agent; LANE.md keeps only what is lane-specific.
- Changes behaviour: none

`rules/LANE.md`, lines 9-13, old:

```text
Read `rules/COMMON.md`, this file, your `MISSION.md` (and `PRIOR_ART.md` if present), `PROBLEM_STATEMENT.md`,
the output of `swarm/sw facts render --index` (and `--topic <tag>` for your area), `knowledge/INDEX.md` (and the
entries your brief lists as required reading), the
round's `IDEAS.md`, and the last 60 lines of the current bulletin (`swarm/sw read <ID>`).
If `swarm/<ID>/NOTES.md` exists, continue from it; do not redo it.
```

new:

```text
Read what `rules/COMMON.md`, Files, lists for every agent, `swarm/sw facts render --topic <tag>` for your area, your
`MISSION.md` (and `PRIOR_ART.md` if present), the entries it lists as required reading, the round's `IDEAS.md`, and
the last 60 lines of the current bulletin (`swarm/sw read <ID>`). If `swarm/<ID>/NOTES.md` exists, continue from it;
do not redo it.
```

#### A7. LANE.md: "Do not install packages" stated twice
- Reason: `rules/COMMON.md`, Setup, Python says it with how to ask for a dependency.
- Changes behaviour: none

`rules/LANE.md`, lines 20-21, old:

```text
   uncommitted files). Do not install packages. Stay inside the repository. If a tool call is denied, do not retry it
   in another form; work around it or note it.
```

new:

```text
   uncommitted files). Stay inside the repository. If a tool call is denied, do not retry it in another form; work
   around it or note it.
```

#### A8. LANE.md, msolve: the evidence level of `[1]` restated
- Reason: "`[1]` ... a CLAIM; two primes are the minimum" is `rules/COMMON.md`, Evidence levels (CLAIM). The "(reduced
  basis `-g 2`)" qualifier was also narrower than the truth (`-g 1` too, qslib/README.md).
- Changes behaviour: none

`rules/LANE.md`, lines 96-98, old:

```text
Reading the answer:
- `[1]` (reduced basis `-g 2`) means the ideal is the unit ideal mod p: a CLAIM; two primes are the minimum. Guards
  (polynomials assumed non-zero) enter as `guard * t - 1`; targets as `target * t - 1` (Rabinowitsch).
```

new:

```text
Reading the answer (a `[1]`, the unit ideal mod p, is a CLAIM: `rules/COMMON.md`, Evidence levels):
- Guards (polynomials assumed non-zero) enter as `guard * t - 1`; targets as `target * t - 1` (Rabinowitsch).
```

#### A9. REFEREE.md: intro restates the model policy and the commit rule
- Reason: The model of each role is the orchestrator's choice (`rules/ORCH.md` after C3, or COMMON.md now); a referee
  does not need it to act.
- Changes behaviour: none

`rules/REFEREE.md`, lines 5-7, old:

```text
Also binding: `rules/COMMON.md`. All roles below run as Opus with fresh context, launched by the
orchestrator. They write only the files named below (and scratch files outside the repository) and do not commit:
the orchestrator reviews their diff and commits.
```

new:

```text
Also binding: `rules/COMMON.md`. The orchestrator launches each role below. You write only the files named below
(and scratch files outside the repository) and do not commit: the orchestrator reviews your diff and commits.
```

#### A10. REFEREE.md: pointer into ORCH.md that referees do not read
- Reason: The IDEAS.md verdict rule is stated in full in the same bullet (and in the IDEAS.md template header).
- Changes behaviour: none

`rules/REFEREE.md`, line 35, old:

```text
     pointer to the lane's files and this review (`rules/ORCH.md`, "Keeping the files clean").
```

new:

```text
     pointer to the lane's files and this review.
```

#### A11. ORCH.md: the models line restates COMMON.md (superseded by C3 if C3 is accepted)
- Reason: Only if C3 is rejected: keep the pointer, drop the restated content.
- Changes behaviour: none
- Note: Alternative to C3; do not apply both.

`rules/ORCH.md`, lines 23-24, old:

```text
- Models: `rules/COMMON.md`, Setup (Fable and Astra for the "why" questions, Opus for libraries, measurements,
  replays and pipelines, Opus for referees, checkers and assessors).
```

new:

```text
- Models: `rules/COMMON.md`, Setup.
```

#### A12. ORCH.md: the cluster standing rule restates the lanes' pause protocol
- Reason: The pause steps are `rules/LANE.md`, Cluster requests, item 4; the date is noise (rule in ORCH.md, "On a
  policy change").
- Changes behaviour: none
- History of what is removed: git 3d3b6da

`rules/ORCH.md`, lines 29-33, old:

```text
- The cluster is free and lanes should use it (24 Nov): submit a lane's requests at once. A lane whose next step
  depends on a cluster answer pauses itself (`rules/LANE.md`, Cluster requests: no new runs, `NOTES.md` with RESUME
  HERE, sync, "PAUSED" message); resume it when the answers are in (Claude: SendMessage; Codex: `CODEX_THREAD`), or
  earlier if it can do useful work meanwhile. A pause is not an end: no referee. Tell a lane that spends its effort
  fitting a computation into the workstation to send it to the cluster instead.
```

new:

```text
- The cluster is free and lanes should use it: submit a lane's requests at once. A lane whose next step depends on a
  cluster answer pauses itself (`rules/LANE.md`, Cluster requests, item 4); a pause is not an end (no referee).
  Resume it when the answers are in (Claude: SendMessage; Codex: `CODEX_THREAD`), or earlier if it can do useful
  work meanwhile. Tell a lane that spends its effort fitting a computation into the workstation to send it to the
  cluster instead.
```

#### A13. ORCH.md, "A lane's life" 1: the exploration lane's result.md restated
- Reason: What an exploration lane's result.md holds is `rules/LANE.md` item 7.
- Changes behaviour: none

`rules/ORCH.md`, lines 42-47, old:

```text
1. Question: the orchestrator and the user agree what the lane should find out, in a few lines: what we want to learn,
   the kind of lane, the model. IDs: next free `M<n>` (Claude) or `X<n>` (Codex). Two kinds of
   lane (the user chooses): a target lane has a named deliverable and a stop criterion (K34); an
   exploration lane explores ideas or a question with no required result, and its `result.md` records what it tried,
   what it observed and what it suggests, with the evidence words of `rules/COMMON.md` for any claim. Neither kind is
   the default; a brief need not ask for a statement decided at some evidence level.
```

new:

```text
1. Question: the orchestrator and the user agree what the lane should find out, in a few lines: what we want to learn,
   the kind of lane, the model. IDs: next free `M<n>` (Claude) or `X<n>` (Codex). Two kinds of lane, chosen by the
   user, neither the default: a target lane has a named deliverable and a stop criterion (K34); an exploration lane
   explores ideas or a question with no required result (`rules/LANE.md`, item 7). A brief need not ask for a
   statement decided at some evidence level.
```

#### A14. ORCH.md, "A lane's life" 2: model and effort restated; a why-sentence
- Reason: "(Opus xhigh)" twice: the Models and Effort standing rules already say it (checkers: Opus; every agent:
  xhigh). "(The value of this step lies in ...)" explains why, not what (K68 holds the reason).
- Changes behaviour: none
- History of what is removed: git df8dad9; knowledge/process.md K68

`rules/ORCH.md`, lines 48-54, old:

```text
2. Brief with prior art (`rules/REFEREE.md`, "Prior-art check and brief"): a fresh agent (Opus xhigh) searches the
   repository, runs the cheapest decisive first test, and writes `swarm/<ID>/PRIOR_ART.md` and `swarm/<ID>/MISSION.md`
   together. The orchestrator reads both critically and shows the user the result; the user approves, sends it back with
   changes, or drops the lane. (The value of this step lies in a fresh agent's search and measurement before the brief
   is fixed.) A check that answers its question, or whose lane the user drops, launches no lane: its findings stay in
   `swarm/<ID>/PRIOR_ART.md` (not in the round's `IDEAS.md`; `LANES.md` names the check). Before they enter the
   knowledge graph or the knowledge base, a short referee (Opus xhigh; several checks may be batched) checks them.
```

new:

```text
2. Brief with prior art (`rules/REFEREE.md`, "Prior-art check and brief"): a fresh agent searches the repository,
   runs the cheapest decisive first test, and writes `swarm/<ID>/PRIOR_ART.md` and `swarm/<ID>/MISSION.md` together.
   The orchestrator reads both critically and shows the user the result; the user approves, sends it back with
   changes, or drops the lane. A check that answers its question, or whose lane the user drops, launches no lane: its
   findings stay in `swarm/<ID>/PRIOR_ART.md` (not in the round's `IDEAS.md`; `LANES.md` names the check), and a short
   referee (several checks may be batched) checks them before they enter the knowledge graph or the knowledge base.
```

#### A15. ORCH.md, "A lane's life" 3: the lanes' stop criteria restated
- Reason: The stop criteria are `rules/LANE.md` item 7, which the sentence already cites.
- Changes behaviour: none

`rules/ORCH.md`, lines 58-59, old:

```text
   Lanes have no time limit and no checkpoints: a lane runs until its question is answered, every variant is dead or
   its context is used up (`rules/LANE.md` item 7); the referee at the end checks its work.
```

new:

```text
   Lanes have no time limit and no checkpoints (`rules/LANE.md`, item 7); the referee at the end checks their work.
```

#### A16. ORCH.md, "A lane's life" 6: the cluster-result check restated
- Reason: What the checker does is `rules/REFEREE.md`, "Cluster-result check"; model and effort: standing rules. "and,
  as a CLAIM, on the bulletin" reconciles it with CLUSTER.md (contradiction X9).
- Changes behaviour: none

`rules/ORCH.md`, lines 71-75, old:

```text
6. Cluster results that arrive after the review: before a result changes the knowledge graph, a
   fresh agent (Opus xhigh, about 20 minutes; several results may be batched) reads the logs, checks the input's hash
   against the generator and the reading of the answer, writes the dated addendum in the lane's `REVIEW.md` and makes
   its graph changes itself; the orchestrator reviews the diff and commits. Until then the result stands only in
   `JOBS.md`.
```

new:

```text
6. Cluster results that arrive after the review: before a result changes the knowledge graph, a fresh agent runs the
   cluster-result check (`rules/REFEREE.md`; several results may be batched); the orchestrator reviews its diff and
   commits. Until then the result stands only in `JOBS.md` and, as a `CLAIM`, on the bulletin.
```

#### A17. ORCH.md, Lessons: effort restated for the assessor
- Reason: "Opus, effort xhigh at most": assessors run Opus (Models) at xhigh (Effort; max only for lanes after
  repeated walls).
- Changes behaviour: none

`rules/ORCH.md`, lines 85-86, old:

```text
- For a complex matter (a pattern across several lanes or rounds), launch an independent agent (Opus, effort xhigh at
  most) to assess it and draft the entry; merge selectively.
```

new:

```text
- For a complex matter (a pattern across several lanes or rounds), launch an independent assessor to assess it and
  draft the entry; merge selectively.
```

#### A18. ORCH.md, Lessons: the review_log rule stated a third time
- Reason: Also in "A round's life" 2 and "Keeping the files clean" (knowledge base) and knowledge/INDEX.md.
- Changes behaviour: none

`rules/ORCH.md`, lines 87-89, old:

```text
- If a lesson in the knowledge base is out of date, superseded, or became irrelevant, delete it, with a row in
  `knowledge/review_log.md` (reason, the commit that holds the text). The knowledge base should stay clean and
  focused.
```

new:

```text
- Delete a lesson that is out of date, superseded or irrelevant (with its row in `knowledge/review_log.md`); the
  knowledge base stays clean and focused.
```

#### A19. ORCH.md, round close 2: effort restated
- Reason: "at effort xhigh": the Effort standing rule.
- Changes behaviour: none

`rules/ORCH.md`, line 104, old:

```text
  2. Cleanup cycle: Opus agents at effort xhigh, fresh context, review what the round added or
```

new:

```text
  2. Cleanup cycle: Opus agents with fresh context review what the round added or
```

#### A20. ORCH.md, "Keeping the files clean": the graph schema restated
- Reason: Frozen statements, `supersedes`, verdict quotes, `depends_on`/`checked_by`, no job IDs, lanes never write:
  all in `knowledge/graph/README.md` (which referees follow). ORCH.md keeps who writes, review and check.
- Changes behaviour: none

`rules/ORCH.md`, lines 139-148, old:

```text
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
```

new:

```text
- Knowledge graph (`knowledge/graph/`; schema and how to change a fact: `knowledge/graph/README.md`): referees,
  cluster-result checkers and the agents of the round's close write it (and the knowledge base) directly, each within
  the scope of its review; lanes never do. The orchestrator reviews every diff before it commits; `swarm/sw facts
  check` must pass before every commit that touches the graph. The overview is generated, never written:
  `swarm/sw facts render --index` (what every agent reads at start), `--topic <tag>` and `show <id>` for detail, the
  full `render` at a round's start and close, `revoke <id> --dry-run` to see what rests on a fact.
```

#### A21. CLUSTER.md: "pull before submitting" stated twice (Access and Lessons (a))
- Reason: Merged into Access; Lessons (a) goes. Lessons (c)'s parenthetical is an incident note. Lessons (b) is kept
  (see B1).
- Changes behaviour: none
- History of what is removed: git 23e3e83 (lessons of 19 Nov)

`rules/CLUSTER.md`, lines 14-16, old:

```text
- Orchestrator checkout: `~/orcd/scratch/orch/mhd` (branch `swarm`; `git pull -q --ff-only origin swarm` before
  submitting). Inputs `~/orcd/scratch/orch/in/`, outputs `~/orcd/scratch/orch/out/<lane>/`. Conda env `qs`
  (python-flint, sympy, numpy, scipy, Singular); msolve 0.11 builds in `~/opt` (picked per CPU by the drivers).
```

new:

```text
- Orchestrator checkout: `~/orcd/scratch/orch/mhd` (branch `swarm`). Before every submission push the lanes' commits,
  then `git pull -q --ff-only origin swarm` there: a job runs the scripts the checkout holds at its start. Inputs
  `~/orcd/scratch/orch/in/`, outputs `~/orcd/scratch/orch/out/<lane>/`. Conda env `qs` (python-flint, sympy, numpy,
  scipy, Singular); msolve 0.11 builds in `~/opt` (picked per CPU by the drivers).
```

`rules/CLUSTER.md`, lines 28-32, old:

```text
- Lessons: (a) push lane commits and pull the cluster checkout BEFORE every submission (a job runs the scripts
  at start time); (b) users cannot raise a pending job's time limit: cancel and resubmit with the same dependencies;
  (c) a running job's node-local /tmp can be reached with `srun --jobid=<id> --overlap -n1 -c1 --mem=200M bash -c '...'`
  (used to salvage outputs from a job whose code had a known bug); (d) an `afterany` dependency also fires when the
  parent failed: the child must check the parent's output (e.g. G4's "CHECK OK").
```

new:

```text
- Users cannot raise a pending job's time limit: cancel it and resubmit with the same dependencies. A running job's
  node-local /tmp can be reached with `srun --jobid=<id> --overlap -n1 -c1 --mem=200M bash -c '...'`. An `afterany`
  dependency also fires when the parent failed: the child must check the parent's output (e.g. G4's "CHECK OK").
```

#### A22. CLUSTER.md, After submitting: the copy target stated twice; the graph rule restated
- Reason: One description of `cluster_out.py` (it drafts the row and copies the stripped logs); the graph rule points
  to ORCH.md, "A lane's life" 6.
- Changes behaviour: none

`rules/CLUSTER.md`, lines 78-86, old:

```text
- After submitting: an `SUB` row in `rounds/<current>/JOBS.md` (request, job IDs, resources) and, for a lane, a bulletin
  line with the IDs. When a job ends: read its output on the cluster, add an `OUT` row (outcome, time, peak memory),
  copy its small logs into `rounds/<current>/cluster_out/<lane>_<request>/` (stripped), resume a paused lane. A decisive
  result changes the knowledge graph only after the cluster-result check (`rules/REFEREE.md`); until
  then it stands in `JOBS.md` (and as a `CLAIM` on the bulletin). `swarm/ORCH/cluster_out.py <lane>/<request> <job IDs>
  [-o <dir under out/>]` drafts the OUT row (sacct state, times, restarts, batch peak memory; gen_solve's answers with
  seconds, GB and F4 tails) and copies the stripped logs to `rounds/<current>/cluster_out/<lane>_<request>/` (read-only
  on the cluster; refuses if a user name, `/home/` path or e-mail survives); check the draft, then rerun with `--meaning
  "<what it means>" --append`.
```

new:

```text
- After submitting: a `SUB` row in `rounds/<current>/JOBS.md` (request, job IDs, resources) and, for a lane, a
  bulletin line with the IDs. When a job ends: read its output on the cluster; `swarm/ORCH/cluster_out.py
  <lane>/<request> <job IDs> [-o <dir under out/>]` drafts the `OUT` row (sacct state, times, restarts, batch peak
  memory; gen_solve's answers with seconds, GB and F4 tails) and copies its small logs, stripped, into
  `rounds/<current>/cluster_out/<lane>_<request>/` (read-only on the cluster; it refuses if a user name, `/home/`
  path or e-mail survives); check the draft, then rerun it with `--meaning "<what it means>" --append`. Resume a
  paused lane. A decisive result changes the knowledge graph only after the cluster-result check (`rules/ORCH.md`,
  "A lane's life" 6); until then it stands in `JOBS.md` (and as a `CLAIM` on the bulletin).
```

#### A23. CLUSTER.md, Rows of JOBS.md: the time rule restated with an incident note
- Reason: Times from `date` is `rules/COMMON.md`, Files; "hand-written times were wrong twice" is history.
- Changes behaviour: none
- History of what is removed: git 7268627, 8eab476 (no K-entry)

`rules/CLUSTER.md`, lines 89-92, old:

```text
- Rows of `JOBS.md`: `| time | request | event | job IDs | details |`, events `REQ` (lane, via `swarm/sw ask`),
  `SUB`, `OUT`, `NOTE`. Append only; never edit earlier rows. Times from `date '+%m-%d %H:%M'` or `cluster_out.py`
  (`rules/COMMON.md`, Files; hand-written times were wrong twice). Jobs of earlier rounds are logged in the current
  round's `JOBS.md` when they report.
```

new:

```text
- Rows of `JOBS.md`: `| time | request | event | job IDs | details |`, events `REQ` (lane, via `swarm/sw ask`),
  `SUB`, `OUT`, `NOTE`. Append only; never edit earlier rows. Times from `date '+%m-%d %H:%M'` or `cluster_out.py`.
  Jobs of earlier rounds are logged in the current round's `JOBS.md` when they report.
```

### B. Stale entries

#### B1. CLUSTER.md: "a user may raise the time limit of a PENDING job" (contradiction X1)
- Reason: Contradicted by the later lesson (b) of 19 Nov ("users cannot raise a pending job's time limit"; Slurm lets
  users only lower limits). The `afternotok` replacement stays.
- Changes behaviour: the orchestrator stops trying `scontrol update ... TimeLimit` (which the 19 Nov lesson says
  fails)

`rules/CLUSTER.md`, lines 42-43, old:

```text
- A user may raise the time limit of a PENDING job (`scontrol update JobId=<id> TimeLimit=2-00:00:00`), not of a
  running one. To continue after a likely timeout, queue a replacement with `--dependency=afternotok:<id>`.
```

new:

```text
- To continue after a likely timeout, queue a replacement with `--dependency=afternotok:<id>`.
```

#### B2. COMMON.md, Setup: the old memory allowance; the orchestrator's cores move to ORCH.md
- Reason: "2-3 GB each" and "about 7 GB free for lanes" predate the SW_MEM_GB rule of 11-24 (`rules/LANE.md` item 4,
  `swarm/sw`; contradiction X2). `taskset -c 16-19` concerns only the orchestrator (misplaced).
- Changes behaviour: none (`swarm/sw run` enforces the limits)

`rules/COMMON.md`, lines 88-89, old:

```text
- 20 cores, about 15 GB RAM in total, of which about 7 GB are free for lanes. Lanes get core blocks (written by the
  orchestrator into `swarm/.state/<ID>.cores`) and 2-3 GB each; the orchestrator's own runs use `taskset -c 16-19`.
```

new:

```text
- 20 cores, about 15 GB RAM in total. Lanes get core blocks (written by the orchestrator into
  `swarm/.state/<ID>.cores`); memory per run: `swarm/sw run` (`rules/LANE.md`, item 4).
```

`rules/ORCH.md`, line 16; insert one line after line 16, old:

```text
  drafted by a script (`rules/CLUSTER.md`) and checked by the orchestrator.
```

new:

```text
  drafted by a script (`rules/CLUSTER.md`) and checked by the orchestrator.
- The orchestrator's own runs use `taskset -c 16-19`.
```

#### B3. LANE.md item 7: "the orchestrator carries them into the round's IDEAS.md" (contradiction X3)
- Reason: Referees write IDEAS.md themselves (`rules/REFEREE.md` step 4, `rules/ORCH.md` step 5; git a33a7ef).
- Changes behaviour: none for lanes (they only list the ideas)

`rules/LANE.md`, line 56, old:

```text
   lists the new ideas and the observations it could not explain; the orchestrator carries them into the round's
```

new:

```text
   lists the new ideas and the observations it could not explain; the referee carries them into the round's
```

#### B4. ORCH.md, Role: "writes their briefs", "merges referee results into the knowledge graph" (X4)
- Reason: A prior-art agent writes the brief (step 2; git df8dad9); referees write the graph and the knowledge base,
  the orchestrator reviews and commits (step 5; git a33a7ef).
- Changes behaviour: none

`rules/ORCH.md`, lines 11-13, old:

```text
- Plans lanes with the user, writes their briefs, launches them, keeps the round's files (`LANES.md`, `IDEAS.md`,
  `JOBS.md`) current, runs cluster jobs for lanes, has ended lanes refereed, merges referee results into the knowledge
  graph (`knowledge/graph/`) and the knowledge base, commits and pushes, reports to the user in short plain messages.
```

new:

```text
- Plans lanes with the user, has their briefs written, launches them, keeps the round's files (`LANES.md`,
  `IDEAS.md`, `JOBS.md`) current, runs cluster jobs for lanes, has ended lanes refereed, reviews and commits the
  referees' changes to the knowledge graph (`knowledge/graph/`) and the knowledge base, pushes, reports to the user
  in short plain messages.
```

#### B5. ORCH.md, round close 4: "(from round 9)"
- Reason: Round 10 is current; the qualifier no longer selects anything.
- Changes behaviour: none

`rules/ORCH.md`, line 116, old:

```text
  4. Process check (from round 9): compare the round with the previous one on the baselines in the top-level
```

new:

```text
  4. Process check: compare the round with the previous one on the baselines in the top-level
```

### C. Misplaced rules

#### C1. "Briefs need not ration cluster requests": from CLUSTER.md to the brief writer
- Reason: Briefs are written by the prior-art agent (`rules/REFEREE.md`), who never reads CLUSTER.md. The edit also
  rewraps REFEREE.md line 74 (130 characters).
- Changes behaviour: prior-art agents now see the rule (the orchestrator, who reviews briefs, keeps it via REFEREE.md)
- Note: The CLUSTER.md line then wraps short: rewrap the Cost paragraph when applying.

`rules/CLUSTER.md`, line 23, old:

```text
  it whenever a run helps: briefs need not ration cluster requests, and a census or a second prime needs no special
```

new:

```text
  it whenever a run helps: a census or a second prime needs no special
```

`rules/REFEREE.md`, lines 72-75, old:

```text
`swarm/<ID>/MISSION.md`, the brief, built on what the search and the test found: the question, what is known (with
pointers), what is wanted, what we learn if it works and if it fails, the kind of lane, required reading, standards,
cores, model, limits (lanes have no time limit). Be critical of the question itself: if the search shows it is answered, walled or
mis-posed, say so instead of writing a brief around it.
```

new:

```text
`swarm/<ID>/MISSION.md`, the brief, built on what the search and the test found: the question, what is known (with
pointers), what is wanted, what we learn if it works and if it fails, the kind of lane, required reading, standards,
cores, model, limits (lanes have no time limit; a brief does not ration cluster requests). Be critical of the question
itself: if the search shows it is answered, walled or mis-posed, say so instead of writing a brief around it.
```

#### C2. "No hard size limits": a rule for every agent, now only in ORCH.md
- Reason: It says "every agent judges ..." but sits in ORCH.md, which only the orchestrator reads; REFEREE.md restates
  it twice. Its last sentences restate COMMON.md (bulletin 300 characters, 2 MB) and "A round's life" 2.
- Changes behaviour: none in practice (lanes, referees and checkers now read it where they look)

`rules/COMMON.md`, line 26; insert two lines after line 26, old:

```text
- Each fact lives in one place. When you move text, delete it where it was; refer to it by file and section.
```

new:

```text
- Each fact lives in one place. When you move text, delete it where it was; refer to it by file and section.
- No file has a hard size limit: judge whether what you write is sensible and relevant for its reader, say each
  thing once, point to sources instead of restating them, and leave out what no future decision needs.
```

`rules/ORCH.md`, lines 159-162, old:

```text
- No hard size limits for files: every agent judges critically whether what it writes is sensible
  and relevant for its reader, says each thing once, points to sources instead of restating them, and leaves out what
  no future decision needs. The cleanup cycles ("A round's life") remove what has become irrelevant. Technical limits
  stay: a bulletin line is cut at 300 characters by `swarm/sw`; nothing larger than 2 MB in git.
```

new: delete.

`rules/REFEREE.md`, lines 37-38, old:

```text
   No hard length limit: write what the orchestrator and the next agents need, each thing once,
   with pointers instead of restated detail.
```

new: delete.

`rules/REFEREE.md`, line 62, old:

```text
`swarm/<ID>/PRIOR_ART.md` (as short as the matter allows; no hard limit):
```

new:

```text
`swarm/<ID>/PRIOR_ART.md` (as short as the matter allows):
```

#### C3. The model policy: from COMMON.md to ORCH.md (like the effort rule)
- Reason: Only the orchestrator chooses models; ORCH.md restates it with a pointer. Same reasoning as the effort move
  (git 42c9c03, 52569fe). Do not apply A11 with it.
- Changes behaviour: none

`rules/COMMON.md`, lines 100-102, old:

```text
- Models: Fable (Claude) and Astra (Codex lanes, `gpt-6-astra`, `swarm/ORCH/codex_lane.sh`) for structural,
  explanatory and formulation lanes; libraries, measurements, replays and pipeline lanes on Opus (also the fallback
  when Fable is out). Referees, checkers and assessors: Opus, fresh context.
```

new: delete.

`rules/ORCH.md`, lines 23-24, old:

```text
- Models: `rules/COMMON.md`, Setup (Fable and Astra for the "why" questions, Opus for libraries, measurements,
  replays and pipelines, Opus for referees, checkers and assessors).
```

new:

```text
- Models: Fable (Claude) and Astra (Codex lanes, `gpt-6-astra`, `swarm/ORCH/codex_lane.sh`) for structural,
  explanatory and formulation lanes; libraries, measurements, replays and pipeline lanes on Opus (also the fallback
  when Fable is out). Referees, checkers and assessors: Opus, fresh context.
```

#### C4. The commit trailer: from COMMON.md to ORCH.md
- Reason: Lanes never commit (`swarm/sw` adds their trailer, Codex's included), referees and checkers do not commit:
  only the orchestrator writes a trailer by hand.
- Changes behaviour: none

`rules/COMMON.md`, lines 41-42, old:

```text
- Commit trailer: `Co-Authored-By: <model> <noreply@anthropic.com>` (Codex lanes: `Co-Authored-By: Codex
  <noreply@openai.com>`; `swarm/sw` adds it).
```

new: delete.

`rules/ORCH.md`, line 173, old:

```text
- Commit only named paths, never `git commit -a`: running lanes edit tracked files concurrently.
```

new:

```text
- Commit only named paths, never `git commit -a`: running lanes edit tracked files concurrently. Commit trailer:
  `Co-Authored-By: <model> <noreply@anthropic.com>` (`swarm/sw` adds the lanes' trailers, Codex lanes' included).
```

#### C5. Two duties of the cluster-result checker stated only in CLUSTER.md
- Reason: CLUSTER.md says "a cluster-result check compares [the logged commit] with the submission's" and "a `[1]`
  from master ... is cross-checked with 0.11.0 before it changes a fact"; checkers read REFEREE.md, not CLUSTER.md.
- Changes behaviour: yes, for checkers: they now see two checks CLUSTER.md already assigns to them (the M81/ARCS
  checker did the first on its own)

`rules/REFEREE.md`, lines 47-53, old:

```text
Input: the job's logs and answers (on the cluster or copied into `rounds/<current>/cluster_out/`), its row in
`rounds/<current>/JOBS.md`, the lane's `cluster/README.md` (what the job means), the generator. Check that the input
the job solved is the one the generator writes (hash), that the answer is read correctly (unit, basis, no answer;
lint, guards, prime), and what it means for the statement. Write a dated addendum at the end of the lane's
`REVIEW.md` (a few lines: reading, checks done, grade, the facts changed) and make the graph changes and the
attempts-ledger line yourself (`swarm/sw facts check` must pass). About 20 minutes; several results may be checked
together.
```

new:

```text
Input: the job's logs and answers (on the cluster or copied into `rounds/<current>/cluster_out/`), its row in
`rounds/<current>/JOBS.md`, the lane's `cluster/README.md` (what the job means), the generator. Check that the input
the job solved is the one the generator writes (hash); that the code that ran is the submitted one (a restarted job
runs the checkout of its restart: compare the commit that `shell_job.sbatch` logs at every start); that the answer
is read correctly (unit, basis, no answer; lint, guards, prime; a `[1]` from msolve master changes a fact only after
a 0.11.0 run agrees); and what it means for the statement. Write a dated addendum at the end of the lane's
`REVIEW.md` (a few lines: reading, checks done, grade, the facts changed) and make the graph changes and the
attempts-ledger line yourself (`swarm/sw facts check` must pass). About 20 minutes; several results may be checked
together.
```

### D. Tightening of wording (and mechanical rewraps)

#### D1. COMMON.md: the waiting rule's history notes
- Reason: "as before" and "(M79's referee, 11-23)" do not change what an agent does.
- Changes behaviour: none
- History of what is removed: git only: 0a56a87, dc2ca10, 45cda1c, 91727a3 (no K-entry)

`rules/COMMON.md`, lines 109-112, old:

```text
- Claude agents (lanes, referees, checkers): wait for a run inside your turn, in the foreground, as before: run it
  with a long Bash `timeout` (up to 600000), or wait in a foreground wait loop as above (a bare leading `sleep N` is
  blocked by the harness). Never end your turn while your runs are going: a reply without a tool call ends it, and
  the harness then makes you hand back what you have (M79's referee, 11-23).
```

new:

```text
- Claude agents (lanes, referees, checkers): wait for a run inside your turn, in the foreground: run it with a long
  Bash `timeout` (up to 600000), or wait in a foreground wait loop as above (a bare leading `sleep N` is blocked by
  the harness). Never end your turn while your runs are going: a reply without a tool call ends it, and the harness
  then makes you hand back what you have.
```

#### D2. LANE.md item 3: "Work in rounds" clashes with the swarm's rounds
- Reason: A "round" is a set of lanes (COMMON.md, Files). Same rule: sync at least every ~30 min and at once after a
  notable result.
- Changes behaviour: none

`rules/LANE.md`, lines 25-27, old:

```text
3. **Work in rounds** of at most about 30 minutes. At the end of each: update `NOTES.md`, then
   `swarm/sw sync <ID> <TAG> "<one line>"` (posts the line, commits your directory, shows what others posted). Act on
   news only if it changes your work. Sync at once after any notable result, positive or negative.
```

new:

```text
3. **Sync** at least every 30 minutes or so, and at once after any notable result, positive or negative: update
   `NOTES.md`, then `swarm/sw sync <ID> <TAG> "<one line>"` (posts the line, commits your directory, shows what
   others posted). Act on news only if it changes your work.
```

#### D3. LANE.md item 4: date, an ambiguous cap, and a sentence the cluster section states
- Reason: "the user, 11-24" is a date note; "at least 6" could read as "SW_MEM_GB must be >= 6" (the code: the cap is
  the available RAM less 1 GB, or 6 if that is more); "do not spend effort making it fit here" is the Cluster requests
  bullet.
- Changes behaviour: none
- History of what is removed: git 38edadb; swarm/sw header
- Note: The 10800 is kept here; see E2.

`rules/LANE.md`, lines 28-37, old:

```text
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
```

new:

```text
4. **Running code.** `swarm/sw run <ID> script.py [args]`: the project Python on your cores, 3 GB and 15 min by
   default; `SW_TIMEOUT=<s>` for longer runs in the background; `SW_MEM_GB=<n>` for more memory, one run at a time, up
   to the RAM available at its start less 1 GB, or 6 GB if that is more (check `free -g`). One heavy process at a
   time. Save output as `.txt` or `.json`, nothing larger than 2 MB. Regenerable outputs (what a committed script
   reproduces: intermediate data, checkpoints, solver answers) go into `swarm/<ID>/scratch/`, which git ignores;
   commit the generator, the command and the output's sha256 in a small `.txt`. Logs, small answers and proofs that
   your claims cite stay committed (K69). A run stopped by a local limit (timeout, memory) is an unfinished run, not a
   result: report it as unfinished, with what it would need (a longer `SW_TIMEOUT` up to 10800, a larger
   `SW_MEM_GB`, or a cluster request), never as "no answer" or `DEAD`. A computation that does not fit these limits
   goes to the cluster at once (Cluster requests below).
```

#### D4. LANE.md, Cluster requests: date note
- Reason: "(the user, 24 Nov)" (ORCH.md, "On a policy change": do not say when).
- Changes behaviour: none
- History of what is removed: git 3d3b6da

`rules/LANE.md`, line 61, old:

```text
**The cluster is free, and you should use it** (the user, 24 Nov). You cannot reach it yourself; the orchestrator
```

new:

```text
**The cluster is free, and you should use it.** You cannot reach it yourself; the orchestrator
```

#### D5. LANE.md, Cluster requests: the M83 incident example
- Reason: An incident narrative; the rule before it is complete without it. It was added deliberately today (git
  b7a88ea): decide whether to keep it. If removed, its history lives in rounds/R10/JOBS.md (M83 rows) and swarm/M83/;
  suggestion: one sentence in K76 (process.md), which already covers early escalation.
- Changes behaviour: none
- History of what is removed: git b7a88ea; rounds/R10/JOBS.md

`rules/LANE.md`, lines 69-71, old:

```text
  the limits of Protocol item 4 (or is likely to), write the request. If you do not know which variant will finish,
  request them all. (M83, 24 Nov: Gröbner families it had tried for hours to fit into 4 GB with order searches took
  20 s to 11 min each on the cluster.)
```

new:

```text
  the limits of Protocol item 4 (or is likely to), write the request. If you do not know which variant will finish,
  request them all.
```

#### D6. LANE.md, msolve: the list of misread forms and a dated aside
- Reason: The forms are listed in knowledge/INDEX.md ("Tool pitfalls", read by every agent) and tabled in
  qslib/README.md; "msolve 0.11" -> "msolve" since master misreads some too. The cgroup aside with "since 23 Nov" is
  history (qslib/README.md, knowledge/INDEX.md keep it).
- Changes behaviour: none

`rules/LANE.md`, lines 89-95, old:

```text
Writing and running: use `qslib.msolve` (`qslib/README.md`): `write_input` writes inputs in the strict format and
checks them, `run_msolve` runs msolve with a timeout and `OMP_NUM_THREADS` and returns NO ANSWER for a crash, a kill,
a timeout or an empty output; `python -m qslib.msolve lint <files>` checks any input written by other code. msolve
0.11 misreads at least 15 input forms SILENTLY (exit code 0, plausible answer, often a wrong `[1]`): fractions in
characteristic p, coefficients not first in their monomial, parentheses, `**`, undeclared variables, `+-`, large
coefficients and others; the table is in `qslib/README.md`, "msolve format pitfalls". Files that broke these rules
exist in the repository (knowledge K39): lint a stored input before you rely on its answer.
```

new:

```text
Writing and running: use `qslib.msolve` (`qslib/README.md`): `write_input` writes inputs in the strict format and
checks them, `run_msolve` runs msolve with a timeout and `OMP_NUM_THREADS` and returns NO ANSWER for a crash, a kill,
a timeout or an empty output; `python -m qslib.msolve lint <files>` checks any input written by other code. msolve
misreads many input forms SILENTLY (exit code 0, plausible answer, often a wrong `[1]`; list in `knowledge/INDEX.md`,
table in `qslib/README.md`, "msolve format pitfalls"). Files that broke these rules exist in the repository (K39):
lint a stored input before you rely on its answer.
```

`rules/LANE.md`, lines 107-109, old:

```text
  memory. Under a virtual-memory limit (`ulimit -v`; `swarm/sw run` caps resident memory by cgroup since 23 Nov and
  falls back to `ulimit -v` only where cgroups are unavailable) msolve WITHOUT `OMP_NUM_THREADS` set segfaults or
  spins for ever; `run_msolve` and `swarm/sw run` set it, a plain shell does not.
```

new:

```text
  memory. Under a virtual-memory limit (`ulimit -v`) msolve WITHOUT `OMP_NUM_THREADS` segfaults or spins for ever;
  `run_msolve` and `swarm/sw run` set it, a plain shell does not.
```

#### D7. CLUSTER.md, mit_preemptable: incident notes; the restart rule as its own bullet
- Reason: "(11-23, exit 0:53)" -> the failure signature only; "(M81/ARCS ran two versions ...)" is history. The
  checker's duty points to REFEREE.md (C5).
- Changes behaviour: none
- History of what is removed: rounds/R10/JOBS.md (M77/Q2PLANE rows of 11-23; M81/ARCS rows); swarm/M81/REVIEW.md; git
  d03879d

`rules/CLUSTER.md`, lines 33-39, old:

```text
- `mit_preemptable`: 1024 cores / 4 TB per user, at most 48 h; a preempted job is requeued and restarts from scratch,
  unless it checkpoints (below). Nodes up to about 1.5 TB. Exclude node1305; jobs died within 1 s at start on node4802,
  node4803 and node4100-c1 (11-23, exit 0:53): exclude them too. A restarted job runs whatever the checkout holds at
  the restart, not the code it was submitted with (M81/ARCS ran two versions of `arcs.py` across 6 restarts):
  `shell_job.sbatch` logs the commit at every start, and a cluster-result check compares it with the submission's;
  a resumable job whose code may change meanwhile is submitted from a pinned worktree (`git worktree add --detach
  ../mhd_<name> <commit>`, then submit from there: `../out` resolves the same).
```

new:

```text
- `mit_preemptable`: 1024 cores / 4 TB per user, at most 48 h; a preempted job is requeued and restarts from scratch,
  unless it checkpoints (below). Nodes up to about 1.5 TB. Exclude node1305, node4802, node4803 and node4100-c1 (jobs
  died there within 1 s of the start, exit 0:53).
- A restarted job runs whatever the checkout holds at the restart, not the code it was submitted with:
  `shell_job.sbatch` logs the commit at every start (the cluster-result check compares it with the submission's).
  Submit a resumable job whose code may change meanwhile from a pinned worktree (`git worktree add --detach
  ../mhd_<name> <commit>`, then submit from there: `../out` resolves the same).
```

#### D8. CLUSTER.md, long msolve runs: provenance line and the driver header restated
- Reason: "M84, 11-23 (...); the user adopted it 11-23" is history (K82, INFRA.md, M84 REVIEW); `<tag>.ckpt/cmd`
  details are in the driver's header.
- Changes behaviour: none
- History of what is removed: knowledge/methods.md K82; rounds/R10/algorithms/INFRA.md; swarm/M84/REVIEW.md; git
  bf85efa

`rules/CLUSTER.md`, lines 64-71, old:

```text
- Long msolve runs (over about 12 h on `mit_preemptable`): use the checkpointing driver
  `swarm/M84/cluster/msolve_ckpt.sbatch` (DMTCP in `~/opt`; usage at its top; images every 2-4 h; a requeue or a
  resubmission of the same command resumes from the newest image, also past the 48 h limit; restores only on the same
  CPU type, so restrict the nodes if the run matters; one `<outdir>/<tag>` per command: the driver records input,
  build and options in `<tag>.ckpt/cmd` and refuses another command there (exit 4); lint the input first; it does
  not parse the answer: read it with `python -m qslib.msolve answer <tag>.answer --mode g2`; delete `<tag>.ckpt/`
  after the run).
  M84, 11-23 (`rounds/R10/algorithms/INFRA.md`; review `swarm/M84/REVIEW.md`); the user adopted it 11-23.
```

new:

```text
- Long msolve runs (over about 12 h on `mit_preemptable`): the checkpointing driver
  `swarm/M84/cluster/msolve_ckpt.sbatch` (DMTCP; usage at its top; K82). Take images every 2-4 h. A requeue or a
  resubmission of the same command resumes from the newest image, also past the 48 h limit, but only on the same CPU
  type: restrict the nodes if the run matters. One `<outdir>/<tag>` per command (the driver refuses another command
  there, exit 4). Lint the input first; the driver does not parse the answer: read it with `python -m qslib.msolve
  answer <tag>.answer --mode g2`. Delete `<tag>.ckpt/` after the run.
```

#### D9. CLUSTER.md, msolve master: lines of 165 and 175 characters; a count that disagrees with K39
- Reason: The F4-statistics parenthetical is K81; "10 silent misreadings" vs "11 forms" in K39 (the same probe file):
  point to the table instead of a number.
- Changes behaviour: none
- History of what is removed: knowledge/methods.md K81

`rules/CLUSTER.md`, lines 72-77, old:

```text
- msolve master (`~/opt/msolve-master-<cpu>`, commit 0ae16f24; M84) is 4-6x faster than 0.11.0 on our inputs (same
  answers and pair counts on known cases; other reducer rows, so not the same F4 statistics): use it for new long F_p runs, through `swarm/M84/cluster/with_master.sh
  <command>` inside `shell_job.sbatch` or `MSOLVE_VER=master` with the checkpointing driver. It is unreleased: a `[1]`
  from master is a CLAIM like any other and is cross-checked with 0.11.0 before it changes a fact; record the binary
  path (master's `msolve -V` still prints 0.11.0; `qslib.msolve.msolve_version` reports it as 0.11.0+dev); for `-e` runs set `--elim-drl` explicitly (`--elim-drl 0` = 0.11.0's
  computation). Keep the lint: 10 silent misreadings remain in master (`swarm/M84/runs/pitfalls_master.txt`).
```

new:

```text
- msolve master (`~/opt/msolve-master-<cpu>`, commit 0ae16f24) is 4-6x faster than 0.11.0 on our inputs (K81): use
  it for new long F_p runs, through `swarm/M84/cluster/with_master.sh <command>` inside `shell_job.sbatch` or
  `MSOLVE_VER=master` with the checkpointing driver. It is unreleased: a `[1]` from master is a CLAIM like any other
  and is cross-checked with 0.11.0 before it changes a fact. Record the binary path (master's `msolve -V` prints
  0.11.0); for `-e` runs set `--elim-drl` explicitly (`--elim-drl 0` is 0.11.0's computation). Lint as for 0.11.0:
  master still misreads some forms silently (`qslib/README.md`, "msolve format pitfalls").
```

#### D10. REFEREE.md: the title omits the cluster-result check
- Reason: The file covers referees, cluster-result checkers and prior-art checkers.
- Changes behaviour: none

`rules/REFEREE.md`, line 3, old:

```text
# Rules for referees and prior-art checkers
```

new:

```text
# Rules for referees and checkers
```

#### D11. ORCH.md, Effort: date note
- Reason: "(the user, 24 Nov)" ("On a policy change"); the reason stays.
- Changes behaviour: none
- History of what is removed: git 13544d4

`rules/ORCH.md`, lines 25-28, old:

```text
- Effort (the user, 24 Nov): every agent runs at effort **xhigh** by default, lanes included, for all models (Claude:
  the Agent tool's `effort: xhigh`; Codex: `CODEX_EFFORT=xhigh`, the launcher's default). Reason: max (Claude) and
  ultra (Codex) effort cost too much in usage. Only when lanes have repeatedly hit a wall on the same question, propose
  max or ultra for the next attempt to the user.
```

new:

```text
- Effort: every agent runs at effort **xhigh** by default, lanes included, for all models (Claude: the Agent tool's
  `effort: xhigh`; Codex: `CODEX_EFFORT=xhigh`, the launcher's default). Reason: max (Claude) and ultra (Codex) cost
  too much in usage. Only when lanes have repeatedly hit a wall on the same question, propose max or ultra for the
  next attempt to the user.
```

#### D12a. COMMON.md: two lines over 118 characters
- Reason: Rewrap only; words unchanged.
- Changes behaviour: none

`rules/COMMON.md`, line 68, old:

```text
- `DEAD`: an approach that failed, with the reason and its scope (a candidate entry for the knowledge base, `knowledge/`);
```

new:

```text
- `DEAD`: an approach that failed, with the reason and its scope (a candidate entry for the knowledge base,
  `knowledge/`);
```

`rules/COMMON.md`, lines 77-80, old:

```text
- A decisive claim (one that would change a fact of the knowledge graph: a `[1]` that settles part of a finite statement, an
  exact certificate, a `FOUND`, a numerical "no solution" used as evidence) is cross-checked before the status changes:
  by a second, independently written engine (at least on one slice or sample) or by the referee's re-derivation. A bug
  in one engine must not decide a statement alone.
```

new:

```text
- A decisive claim (one that would change a fact of the knowledge graph: a `[1]` that settles part of a finite
  statement, an exact certificate, a `FOUND`, a numerical "no solution" used as evidence) is cross-checked before the
  status changes: by a second, independently written engine (at least on one slice or sample) or by the referee's
  re-derivation. A bug in one engine must not decide a statement alone.
```

#### D12b. CLUSTER.md: the strip command on its own line; trailing blank line
- Reason: Line 17 is 120 characters; the `sed` expression stays byte-identical (cluster_out.py cites "exactly the
  substitutions of rules/CLUSTER.md"). Line 99 is a blank line left by the deletion.
- Changes behaviour: none

`rules/CLUSTER.md`, lines 17-18, old:

```text
- Strip user names and home paths (`sed -E 's#/home/[^ ]*#~#g; s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g'`)
  from anything copied into the repository.
```

new:

```text
- Strip user names and home paths from anything copied into the repository:
  `sed -E 's#/home/[^ ]*#~#g; s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g'`.
```

`rules/CLUSTER.md`, line 98, old:

```text
output, act, restart it. It retries silently while ssh is down.

```

new:

```text
output, act, restart it. It retries silently while ssh is down.
```

#### D12c. LANE.md item 7: trailing spaces
- Reason: Two lines end in a space.
- Changes behaviour: none

`rules/LANE.md`, line 53, old:

```text
   applies, and its `result.md` records what it tried, what it observed and what it suggests. For the suggestions, 
```

new:

```text
   applies, and its `result.md` records what it tried, what it observed and what it suggests. For the suggestions,
```

`rules/LANE.md`, line 55, old:

```text
   Every lane's `result.md` has a short section "What this says about the structure" (graded, usually heuristic) and 
```

new:

```text
   Every lane's `result.md` has a short section "What this says about the structure" (graded, usually heuristic) and
```

### E. Substantive suggestions (they change what an agent must do; each needs a decision)

#### E1. LANE.md: `SW_TIMEOUT` "up to 10800" against "no runs of hours here" (contradiction X5)
- Reason: The same commit (3d3b6da) added "no runs of hours here" and kept a 3-hour local limit two paragraphs above;
  `swarm/ORCH/codex_lane.sh` also says "at most 10800". Recommended: (a) below, in line with the newest policy (never
  fit a computation into the workstation). Alternative (b): keep 10800 and write "no runs of more than three hours
  here" in the Cluster requests bullet.
- Changes behaviour: yes: local runs are capped at an hour instead of three

`rules/LANE.md`, line 35, old:

```text
`SW_TIMEOUT` up to 10800
```

new:

```text
`SW_TIMEOUT` of up to an hour
```

#### E2. COMMON.md, Git: lanes are told to run `git add -f` and `git ls-files` (contradiction X7)
- Reason: `rules/LANE.md` item 1 forbids lanes every git command, even read-only ones; `swarm/sw commit` skips ignored
  files silently. The ignore list also misses `swarm/`'s binary patterns and `scratch/`.
- Changes behaviour: yes: lanes are no longer told to use git; referees and the orchestrator check cited files (as K69
  says)

`rules/COMMON.md`, lines 43-45, old:

```text
- Nothing larger than 2 MB in git (`swarm/sw` refuses it); `*.log` and `*.out` are ignored (except under
  `rounds/*/cluster_out/`). A file cited as evidence in `result.md`, `theorem.md`, `REVIEW.md`, a fact file or `JOBS.md`
  must be in git: write such output to `.txt` (or `git add -f` it), and check with `git ls-files` before citing it.
```

new:

```text
- Nothing larger than 2 MB in git (`swarm/sw` refuses it). Git ignores `*.log` and `*.out` (except under
  `rounds/*/cluster_out/`) and, under `swarm/`, `*.pkl`, `*.npy`, `*.npz`, `*.h5`, `*.hdf5` and `scratch/`. A file
  cited as evidence in `result.md`, `theorem.md`, `REVIEW.md`, a fact file or `JOBS.md` must be in git: write it as
  `.txt` (lanes cannot force-add); referees and the orchestrator check cited files with `git ls-files`.
```

#### E3. LANE.md, Pause: job IDs in NOTES.md against "job state lives only in JOBS.md" (contradiction X6)
- Reason: `rules/ORCH.md`, "Keeping the files clean": job IDs live only in JOBS.md, other files name the request. The
  pause rule (newer) asks for job IDs in NOTES.md. Recommended: name the requests; `swarm/sw jobs <ID>` shows the IDs.
  Alternative: narrow ORCH.md to "other shared files" and leave the lane's private NOTES.md free.
- Changes behaviour: yes, slightly: lanes stop copying job IDs into NOTES.md

`rules/LANE.md`, lines 80-83, old:

```text
4. **Pause.** When your next step depends on the answer: start no new runs, write `RESUME HERE` in `NOTES.md` (the
   pending requests and job IDs, what each answer changes, what to do next), sync, and return a short message
   "PAUSED: waiting for <requests>". The orchestrator resumes you with the answers, or earlier if it sees useful work.
   Work that does not depend on the answer may go on first; a local workaround for the same computation may not.
```

new:

```text
4. **Pause.** When your next step depends on the answer: start no new runs, write `RESUME HERE` in `NOTES.md` (the
   pending requests by name, what each answer changes, what to do next; `swarm/sw jobs <ID>` shows their job IDs),
   sync, and return a short message "PAUSED: waiting for <requests>". The orchestrator resumes you with the answers,
   or earlier if it sees useful work. Work that does not depend on the answer may go on first; a local workaround for
   the same computation may not.
```

#### E4. LANE.md item 2: "NOTES.md in plain prose" is cited by K76 but is in no rule
- Reason: knowledge/process.md K76: "The rules now: ... NOTES.md in plain prose (item 2)" (X41 wrote NOTES.md without
  spaces). `git log -S 'plain prose' -- rules/` finds nothing. Either add it (below) or correct K76.
- Changes behaviour: yes, small: a format requirement for NOTES.md

`rules/LANE.md`, lines 22-24, old:

```text
2. **`NOTES.md` is your memory.** Keep it current: a status line, what was done (result, evidence level, file), dead
   ends with the reason, next steps. A fresh agent must be able to continue from `MISSION.md` and `NOTES.md` alone.
   Update it before any long computation.
```

new:

```text
2. **`NOTES.md` is your memory.** Keep it current, in plain prose: a status line, what was done (result, evidence
   level, file), dead ends with the reason, next steps. A fresh agent must be able to continue from `MISSION.md` and
   `NOTES.md` alone. Update it before any long computation.
```

#### E5. Who may read on the cluster (contradiction X8)
- Reason: COMMON.md says only the orchestrator uses the cluster; REFEREE.md gives the cluster-result checker input "on
  the cluster"; M84's referee read outputs there over read-only ssh; ORCH.md allows "agents on the cluster".
  Recommended: say what is practice. Alternative: REFEREE.md "copied by the orchestrator into
  `rounds/<current>/cluster_out/`" and no ssh for anyone but the orchestrator.
- Changes behaviour: yes: makes read-only access for referees and checkers explicit

`rules/COMMON.md` (text as it reads after A5), old:

```text
- Cluster (MIT Engaging): free; only the orchestrator uses it; lanes request jobs (`rules/LANE.md`, Cluster
  requests). Details: `rules/CLUSTER.md`.
```

new:

```text
- Cluster (MIT Engaging): free; only the orchestrator submits jobs; lanes request them (`rules/LANE.md`, Cluster
  requests). Referees and checkers may read job outputs there when the orchestrator says so (read-only:
  `timeout 60 ssh -o BatchMode=yes engaging '...'`). Details: `rules/CLUSTER.md`.
```

#### E6. The watcher's saved state after a round change; `WATCH_IGNORE`
- Reason: `swarm/ORCH/watch_cluster_local.sh` keeps the queue snapshot and the ASK count in `swarm/.state/watch_*.txt`
  across restarts and says "Delete both files after a round change": with the old count, ASK lines on the new, shorter
  bulletin are missed until the count is exceeded. No rule says so.
- Changes behaviour: yes: one more step for the orchestrator when a round opens

`rules/ORCH.md`, lines 120-125, old:

```text
- Opening round `R<n+1>`: create `rounds/R<n+1>/` from `rounds/template/`: `LANES.md` (the round's plan and lanes, with
  a section of the open items carried over), `IDEAS.md` (the open ideas and the ledger carried over; merge a note file
  the directory may already hold), `BULLETIN.md`, `JOBS.md` (a NOTE row for each job of an earlier round still running);
  write `R<n+1>` into `rounds/CURRENT`; restart the watcher (it reads the bulletin of the round current at its start);
  commit. Lanes that outlive a round post to the current round's bulletin automatically (`swarm/sw` follows
  `rounds/CURRENT`).
```

new:

```text
- Opening round `R<n+1>`: create `rounds/R<n+1>/` from `rounds/template/`: `LANES.md` (the round's plan and lanes,
  with a section of the open items carried over), `IDEAS.md` (the open ideas and the ledger carried over; merge a
  note file the directory may already hold), `BULLETIN.md`, `JOBS.md` (a NOTE row for each job of an earlier round
  still running); write `R<n+1>` into `rounds/CURRENT`; delete the watcher's state (`swarm/.state/watch_*.txt`) and
  restart it (it reads the bulletin of the round current at its start); commit. Lanes that outlive a round post to
  the current round's bulletin automatically (`swarm/sw` follows `rounds/CURRENT`).
```

`rules/CLUSTER.md`, line 98, old:

```text
output, act, restart it. It retries silently while ssh is down.
```

new:

```text
output, act, restart it. It retries silently while ssh is down. It keeps the last queue and `ASK` count in
`swarm/.state/watch_*.txt` across restarts; `WATCH_IGNORE` (a regex) leaves out jobs such as a census's array tasks:
watch a sentinel job for them instead.
```

#### E7. Drivers that end COMPLETED when their command fails
- Reason: Only `shell_job.sbatch` (so `gen_solve.sh`) and `msolve_ckpt.sbatch` pass on the command's exit status.
  `msolve_job.sbatch`, `python_job.sbatch`, `singular_cert.sbatch` and `gen_then_solve.sbatch` end with an
  `echo`/`grep`, so Slurm marks them COMPLETED when the command fails, and `afternotok` does not fire (K37's failure
  mode). Alternative: fix the drivers (outside rules/).
- Changes behaviour: yes: the orchestrator chains no `afternotok` on those drivers

`rules/CLUSTER.md`, line 59, old:

```text
  for the 256-job limit); `watch_jobs.sh` is a watcher to run ON the cluster.
```

new:

```text
  for the 256-job limit); `watch_jobs.sh` is a watcher to run ON the cluster.
- Only `shell_job.sbatch` (with `gen_solve.sh`) and `msolve_ckpt.sbatch` pass on the command's exit status;
  `msolve_job.sbatch`, `python_job.sbatch`, `singular_cert.sbatch` and `gen_then_solve.sbatch` end COMPLETED when
  their command fails (only a Slurm kill, such as the time limit, fails them): chain no `afternotok` on them for a
  failed command, and read every answer (K37).
```

#### E8. AWS after the user's deletion of "When to spend more"
- Reason: The deleted section held the only conditions for AWS: an F4 log showing the run would finish, $10-30/h, the
  ladder 380 GB -> 1.5 TB nodes / 48 h -> AWS. ORCH.md still allows AWS "in principle" after asking the user, so the
  needed rule survives (A1). Options: (a) keep A1's text; (b) the precondition below; (c) if AWS is off the table: "-
  Push whenever needed. Cluster jobs and agents on the cluster: allowed. AWS: only when the user asks for it."
- Changes behaviour: (a) none; (b) adds a precondition; (c) removes the option

`rules/ORCH.md` (text as it reads after A1), old:

```text
- Push whenever needed. Cluster jobs and agents on the cluster: allowed. AWS ($25k credits offered): allowed in
  principle, but ask the user before the first spend.
```

new:

```text
- Push whenever needed. Cluster jobs and agents on the cluster: allowed. AWS ($25k credits offered): only for a run
  whose F4 log (degree reached, matrix sizes, memory per round) shows it would finish, and only after the user's go
  for the first spend.
```

#### E9. One home for the msolve rules (LANE.md -> COMMON.md + qslib/README.md)
- Reason: Referees and cluster-result checkers run and read msolve too but never read LANE.md; the same rules are
  stated in LANE.md, qslib/README.md ("Reading the answer", "carried over from rules/LANE.md") and knowledge/INDEX.md
  ("Tool pitfalls"). Keep the rules in COMMON.md, the details in qslib/README.md. Then update the pointers listed
  under "Outside rules/" (knowledge/methods.md, qslib/README.md, qslib/tests/test_msolve_live.py,
  qslib/engines/axis.py, INDEX.md).
- Changes behaviour: yes: referees and checkers now get the msolve rules; lanes read them in COMMON.md and the details
  in qslib/README.md (`-l 44`, `-m`, `OMP_NUM_THREADS`, which knowledge/INDEX.md also states)
- Note: Sizes: LANE.md -25 lines, COMMON.md +16. Apply after A8 and D6 (it replaces the text they produce).

`rules/COMMON.md`, line 86, old:

```text
## Setup (workstation)
```

new:

```text
## msolve

- Write inputs with `qslib.msolve.write_input`; lint every other input (`python -m qslib.msolve lint <files>`) before
  you rely on its answer; run msolve through `run_msolve`, `qslib/cluster/gen_solve.sh` or `swarm/sw run`, which set a
  timeout and `OMP_NUM_THREADS`. msolve misreads many input forms silently, and files that broke the format exist in
  the repository (K39). Reading an answer (guards, `-l 44`, `-m`, characteristic 0) and the pitfall table:
  `qslib/README.md`, "Reading the answer" and "msolve format pitfalls".
- A result with free parameters holds off the guard loci only; each guard locus is a separate statement. A statement
  for all parameters needs the parameters symbolic (or an argument): when the symbolic run is not `[1]`, eliminate to
  the parameters (`-e`) and test the exceptional values one stage higher.
- Exact certificates over Q: parameter lifts (Singular `lift`), straight-line programs, two independent checkers;
  characteristic 0 (`-P 0`) is evidence, not a certificate. msolve 0.11 `-S` does not saturate (K44): saturate with
  an explicit inverse (Rabinowitsch).
- Locally, two symbolic parameters at stage 10 usually exceed 3 GB within minutes: such runs go to the cluster.

## Setup (workstation)
```

`rules/LANE.md` (text as it reads after A8, D6), old: the whole section (24 lines), from

```text
## msolve and Gröbner bases
```

to

```text
  of retrying.
```

new: delete.

#### E10. The `swarm/sw run` limits and "an unfinished run is not a result" for every agent
- Reason: Referees rerun scripts and prior-art agents run a first test with `swarm/sw run`, but its limits and the
  unfinished-run rule are only in LANE.md item 4. Move them to COMMON.md, Setup; LANE.md keeps the lane-specific
  parts. B2's pointer then reads "memory per run: Running code, below".
- Changes behaviour: yes: referees and checkers read the run limits and must not read a timeout as a result

`rules/COMMON.md` (text as it reads after B2), old:

```text
  `swarm/.state/<ID>.cores`); memory per run: `swarm/sw run` (`rules/LANE.md`, item 4).
```

new:

```text
  `swarm/.state/<ID>.cores`).
- Running code: `swarm/sw run <ID> script.py [args]` (referees and checkers: the lane's ID): the project Python on
  the agent's cores, 3 GB and 15 min by default; `SW_TIMEOUT=<s>` for longer runs in the background; `SW_MEM_GB=<n>`
  for more memory, one run at a time, up to the RAM available at its start less 1 GB, or 6 GB if that is more (check
  `free -g`). One heavy process at a time. A run stopped by a local limit (timeout, memory) is an unfinished run, not
  a result: report it as unfinished, with what it would need, never as "no answer" or `DEAD`.
```

`rules/LANE.md` (text as it reads after D3), old:

```text
4. **Running code.** `swarm/sw run <ID> script.py [args]`: the project Python on your cores, 3 GB and 15 min by
   default; `SW_TIMEOUT=<s>` for longer runs in the background; `SW_MEM_GB=<n>` for more memory, one run at a time, up
   to the RAM available at its start less 1 GB, or 6 GB if that is more (check `free -g`). One heavy process at a
   time. Save output as `.txt` or `.json`, nothing larger than 2 MB. Regenerable outputs (what a committed script
   reproduces: intermediate data, checkpoints, solver answers) go into `swarm/<ID>/scratch/`, which git ignores;
   commit the generator, the command and the output's sha256 in a small `.txt`. Logs, small answers and proofs that
   your claims cite stay committed (K69). A run stopped by a local limit (timeout, memory) is an unfinished run, not a
   result: report it as unfinished, with what it would need (a longer `SW_TIMEOUT` up to 10800, a larger
   `SW_MEM_GB`, or a cluster request), never as "no answer" or `DEAD`. A computation that does not fit these limits
   goes to the cluster at once (Cluster requests below).
```

new:

```text
4. **Running code** (`rules/COMMON.md`, Setup). Save output as `.txt` or `.json`, nothing larger than 2 MB.
   Regenerable outputs (what a committed script reproduces: intermediate data, checkpoints, solver answers) go into
   `swarm/<ID>/scratch/`, which git ignores; commit the generator, the command and the output's sha256 in a small
   `.txt`. Logs, small answers and proofs that your claims cite stay committed (K69). An unfinished run needs a longer
   `SW_TIMEOUT` (up to 10800), a larger `SW_MEM_GB` or a cluster request; a computation that does not fit these
   limits goes to the cluster at once (Cluster requests below).
```

#### E11. Wait loops longer than a Bash call
- Reason: The example loop has `timeout 3600`, but a Claude agent's Bash call ends after at most 600 s, so the loop is
  cut by the harness, not by its own timeout.
- Changes behaviour: yes, small: Claude agents wait in calls of under 600 s

`rules/COMMON.md` (text as it reads after D1), old:

```text
  then makes you hand back what you have.
```

new:

```text
  then makes you hand back what you have. A Bash call ends after at most 600 s: keep a wait loop's own timeout below
  the call's (`timeout 590 bash -c '...'` with Bash `timeout` 600000) and repeat the call.
```

#### E12. The short referee of a prior-art check that launched no lane
- Reason: ORCH.md step 2 sends such findings to "a short referee", but REFEREE.md's input is a lane's result.md and
  NOTES.md, which such a check does not have.
- Changes behaviour: yes, small: names the referee's input in that case

`rules/REFEREE.md`, line 43, old:

```text
check (below) before they change the knowledge graph.
```

new:

```text
check (below) before they change the knowledge graph. A prior-art check that launched no lane is refereed the same way
on its `PRIOR_ART.md` and the files of its first test, before its findings enter the graph or the knowledge base.
```

#### E13. Where referees and checkers run code
- Reason: No rule says it; in practice they use `swarm/sw run <lane ID>` (M83's and M84's referees). Not needed if E10
  is accepted.
- Changes behaviour: none in practice (states the practice)

`rules/REFEREE.md` (text as it reads after A9), old:

```text
(and scratch files outside the repository) and do not commit: the orchestrator reviews your diff and commits.
```

new:

```text
(and scratch files outside the repository) and do not commit: the orchestrator reviews your diff and commits. Run
code with `swarm/sw run <lane ID>`, on the cores the orchestrator names.
```

#### E14. A command-line `--exclude` replaces the drivers' `#SBATCH --exclude`
- Reason: The drivers exclude only node1305; sbatch command-line options override `#SBATCH` lines, so
  `--exclude=node4802,...` alone readmits node1305. (The M77/Q2PLANE resubmission listed all of them.)
- Changes behaviour: none if the orchestrator already passes all four; otherwise yes

`rules/CLUSTER.md` (text as it reads after D7), old:

```text
  died there within 1 s of the start, exit 0:53).
```

new:

```text
  died there within 1 s of the start, exit 0:53). The drivers' `#SBATCH --exclude` lists only node1305 and a
  command-line `--exclude` replaces it: pass all four.
```

#### E15. COMMON.md: required reading "on demand" (contradiction X10)
- Reason: COMMON.md reads as if the brief's required reading were opened on demand; LANE.md (Start) and REFEREE.md
  ("the lane must read in full") make it required at start.
- Changes behaviour: yes, small: required reading is read at start

`rules/COMMON.md`, lines 33-34, old:

```text
  and `swarm/sw facts show <id>` for the full entries), `knowledge/INDEX.md` (the knowledge
  base's index; open the topic files, `attempts.md` and the entries your brief lists as required reading on demand).
```

new:

```text
  and `swarm/sw facts show <id>` for the full entries), `knowledge/INDEX.md` (the knowledge base's index; open the
  topic files and `attempts.md` on demand), and the entries your brief lists as required reading.
```

#### E16. ORCH.md step 5: where a Codex lane's usage comes from
- Reason: Usage is recorded "from their end notifications", which Codex lanes do not send; the launcher's jsonl has
  `turn.completed` usage (input, cached, output and reasoning tokens).
- Changes behaviour: none (states the source)

`rules/ORCH.md`, lines 64-65, old:

```text
   orchestrator reviews the diff (`git diff knowledge/ rounds/<current>/IDEAS.md`), sends the referee back for anything
   it objects to, updates `LANES.md` (with the lane's and the referee's usage: tokens, tool calls, duration, from
```

new:

```text
   it objects to, updates `LANES.md` (with the lane's and the referee's usage: tokens, tool calls, duration, from
   their end notifications; Codex lanes: the `turn.completed` usage in `swarm/.state/codex_<ID>.jsonl`), commits,
   pushes and tells the user. A lane that stopped before its question was answered
```

#### E17. The orchestrator's cores 16-19 are also given to lanes
- Reason: M81 and M84 had 16-19 (`swarm/.state/*.cores`) while the rule reserves 16-19 for the orchestrator's runs.
- Changes behaviour: none in practice

`rules/ORCH.md` (text as it reads after B2), old:

```text
- The orchestrator's own runs use `taskset -c 16-19`.
```

new:

```text
- The orchestrator's own runs use cores no lane holds (`taskset -c 16-19` while lanes use 0-15).
```

#### E18. ORCH.md: "memory files only point to INDEX.md and WORKING_MEM.md"
- Reason: The memory files point to `rules/ORCH.md` and `rules/CLUSTER.md` too; the intent is "pointers only, no
  facts".
- Changes behaviour: none

`rules/ORCH.md`, line 172, old:

```text
- The orchestrator's memory files outside the repository only point to `INDEX.md` and `WORKING_MEM.md`.
```

new:

```text
- The orchestrator's memory files outside the repository hold only pointers (to `INDEX.md`, `WORKING_MEM.md` and the
  rules), no facts.
```

## Contradictions found

Each item gives both texts, which one is current and the evidence. "Proposal" names the fix above.

- X1. CLUSTER.md, "Lessons" (b): "users cannot raise a pending job's time limit: cancel and resubmit with the
  same dependencies". CLUSTER.md, line 42: "A user may raise the time limit of a PENDING job (`scontrol update
  JobId=<id> TimeLimit=2-00:00:00`), not of a running one".
  - Current: (b).
  - Evidence: (b) was added on 11-19 as a "lesson of 19 Nov" after the attempt (git 23e3e83). Line 42 dates
    from the restructure of 11-18 (git 7e60502). Slurm lets ordinary users lower a time limit, not raise it.
  - Proposal: B1 (and A21).
- X2. COMMON.md, Setup: lanes get "2-3 GB each", "about 7 GB are free for lanes". LANE.md item 4: `SW_MEM_GB` up
  to the RAM available at the start less 1 GB, at least 6.
  - Current: LANE.md and `swarm/sw` (the code enforces it).
  - Evidence: git 38edadb (11-24, "the user's decision").
  - Proposal: B2.
- X3. LANE.md item 7: "the orchestrator carries them into the round's `IDEAS.md`". REFEREE.md step 4: "add them
  to the round's `IDEAS.md` yourself"; ORCH.md step 5 agrees.
  - Current: REFEREE.md.
  - Evidence: git a33a7ef ("referees and checkers write graph, knowledge and IDEAS changes themselves").
  - Proposal: B3.
- X4. ORCH.md, Role: the orchestrator "writes their briefs" and "merges referee results into the knowledge
  graph". ORCH.md steps 2 and 5: a prior-art agent writes the brief; referees write the graph, the orchestrator
  reviews.
  - Current: the steps.
  - Evidence: git df8dad9, a33a7ef.
  - Proposal: B4.
- X5. LANE.md item 4: "a longer `SW_TIMEOUT` up to 10800" (also `codex_lane.sh`: "at most 10800"). LANE.md,
  Cluster requests: "no runs of hours here".
  - Current: the cluster bullet carries the newer intent.
  - Evidence: both texts stand in commit 3d3b6da; the 10800 dates from 5523f11 (11-22).
  - Proposal: E1 (needs a decision).
- X6. LANE.md, Pause: `NOTES.md` holds "the pending requests and job IDs". ORCH.md, "Keeping the files clean":
  "the state of cluster jobs (IDs, running, times) lives only in `JOBS.md`, other files name the request".
  - Current: the pause rule is newer (3d3b6da). The one-home rule is the general policy.
  - Proposal: E3 (needs a decision).
- X7. COMMON.md, Git: cited output must be in git, "(or `git add -f` it), and check with `git ls-files`".
  LANE.md item 1: "No git commands, not even read-only ones".
  - Current: both. The git sentence predates the no-read-only-git rule (git 7a2a6c1) and now addresses only
    referees and the orchestrator.
  - Proposal: E2.
- X8. Who uses the cluster.
  - COMMON.md, Setup: "only the orchestrator uses it".
  - REFEREE.md, cluster-result input: "on the cluster or copied into ...".
  - ORCH.md: "agents on the cluster: allowed".
  - Practice: M84's referee read outputs there over read-only ssh (`swarm/M84/REVIEW.md`, line 7).
  - Current: unclear.
  - Proposal: E5.
- X9. ORCH.md step 6: until the check, "the result stands only in `JOBS.md`". CLUSTER.md: "until then it stands
  in `JOBS.md` (and as a `CLAIM` on the bulletin)".
  - Reconciled in A16.
- X10. COMMON.md, Files: open "the entries your brief lists as required reading on demand". LANE.md, Start reads
  them at start; REFEREE.md: "the lane must read in full".
  - Current: the role files.
  - Proposal: E15.
- X11. CLUSTER.md: "10 silent misreadings remain in master". knowledge/INDEX.md K39 and knowledge/methods.md K81:
  "11 forms".
  - Both counts come from the same probe file (`swarm/M84/runs/pitfalls_master.txt`). 10 is the number of
    0.11.0's silent cases that master also misreads. The 11th is the char-0 zero coefficient, where 0.11.0 hangs
    instead.
  - Proposal: D9 drops the number.
- X12. LANE.md: "`[1]` (reduced basis `-g 2`)". qslib/README.md: "`[1]` (`-g 1` or `-g 2`)".
  - Current: qslib.
  - Proposal: A8.
- X13. LANE.md item 3: sync every "about 30 minutes" (the user changed 10 to 30: git cb5fe02, 11-23).
  `swarm/sw` reminds after 10 minutes.
  - Current: the rule; `swarm/sw` is stale (outside rules/, O2).
- X14. LANE.md item 7 and Cluster requests item 4: "A pause for cluster jobs is not an end: no `result.md`, no
  referee". `swarm/ORCH/codex_lane.sh`: if a turn ends without result.md and without a stop file, a final turn
  asks the lane to write result.md and start no new computations. A paused Codex lane is thus ended.
  - Current: the rule (3d3b6da).
  - Fix outside rules/ (O1).
- X15. LANE.md item 1: no git commands. `codex_lane.sh` continue message: "First check git status -- swarm/$id".
  - Current: the rule (git 7a2a6c1); fix outside rules/ (O1).
- X16. COMMON.md: "the orchestrator's own runs use `taskset -c 16-19`". M81 and M84 were given cores 16-19
  (`swarm/.state/*.cores`).
  - Proposal: E17 (minor).
- X17. ORCH.md: the orchestrator's memory files "only point to `INDEX.md` and `WORKING_MEM.md`". They also point
  to `rules/ORCH.md` and `rules/CLUSTER.md`.
  - Proposal: E18 (minor).

## Outside rules/ (not edited)

- O1. `swarm/ORCH/codex_lane.sh`:
  - (a) The final "WRAP" turn forces result.md on a paused lane (X14). Suggestion: no final turn when
    `swarm/.state/<ID>.last.md` starts with "PAUSED". A lane cannot create `swarm/.state/<ID>.stop` itself:
    that directory is outside `swarm/<ID>/`.
  - (b) The `NEXT` message says "First check git status -- swarm/$id": use `swarm/sw changed $id` (X15).
  - (c) The `FIRST` message says "SW_TIMEOUT (at most 10800)" (X5).
  - (d) Its list of directories not to edit lacks `refs/` (LANE.md item 1 has it).
  - (e) The `FIRST` message restates about ten rules. Each policy change has to be mirrored there, and (b) and
    (c) show that it drifts. See idea 2.
- O2. `swarm/sw`:
  - `remind()` fires after 10 minutes without a sync; the rule says about 30 (X13).
  - The `AGENTS` list ends at M40/X40. This is harmless: `need_id` accepts any ID that has a `MISSION.md`.
  - The per-ID core table of rounds 2-3 in `do_run` is dead code: every lane since M39 has a `.cores` file.
- O3. `INDEX.md` line 17 describes `rules/CLUSTER.md` with "when to spend more", a section the user deleted.
- O4. `IDEAS.md` (top level) line 226: "(AWS, after the F4-log test of `rules/CLUSTER.md`)". The test went with
  the deletion; see E8.
- O5. `knowledge/process.md` K76 says "The rules now: ... NOTES.md in plain prose (item 2)". No rule says so
  (E4).
- O6. These pointers are valid now; they must change if E9 is applied:
  - `knowledge/methods.md` line 7 ("msolve usage: `rules/LANE.md`"), line 291 ("also in the msolve section of
    `rules/LANE.md`") and line 302 ("(`rules/LANE.md`)");
  - `qslib/README.md` line 209 ("Reading the answer (carried over from `rules/LANE.md`...)");
  - `qslib/tests/test_msolve_live.py` line 375 ("The trap (rules/LANE.md)");
  - `qslib/engines/axis.py` line 19 ("A statement at numbers is a statement on a slice only (rules/LANE.md)").
    The slice rule is in COMMON.md's Evidence levels already, so this one is stale-ish today.
  - The INDEX.md line 14 description of LANE.md ("msolve pitfalls").
- O7. `swarm/ORCH/cluster/*.sbatch`:
  - The `#SBATCH --exclude` lists only node1305; the rule excludes three more nodes (E14).
  - `msolve_job.sbatch`, `python_job.sbatch`, `singular_cert.sbatch` and `gen_then_solve.sbatch` end with
    status 0 when their command fails (E7). Fixing them (`exit $rc`) would make E7 unnecessary. Mind the rule:
    never edit a driver that queued jobs run in place.
- O8. `swarm/ORCH/watch_cluster_local.sh`: "Delete both files after a round change" (its state). No rule says so
  (E6).
- O9. `rounds/template/` has no `LANES.md`, but ORCH.md, "Opening round", creates `LANES.md` "from
  `rounds/template/`".
- O10. `swarm/ORCH/cluster_out.py` strips logs "with exactly the substitutions of rules/CLUSTER.md". D12b keeps
  the `sed` expression byte-identical. Any later edit of it must keep the two in step.
- Checked and valid:
  - the pointers in `rounds/template/*.md`, `knowledge/graph/README.md`, `knowledge/INDEX.md` line 80 and
    `knowledge/methods.md` line 322;
  - the REFEREE.md pointer to `swarm/ORCH/referee_round*.md`;
  - `swarm/sw facts render --out` and `revoke --dry-run`;
  - `python -m qslib.engines.axis`;
  - every K-number the rules cite (K20, K34, K39, K44, K69; K68, K81, K82 in the proposals).

## Removed notes: where the history lives

| Removed text | Proposal | History |
|---|---|---|
| COMMON.md "as before", "(M79's referee, 11-23)" | D1 | git only (0a56a87, dc2ca10, 45cda1c, 91727a3); no K-entry |
| LANE.md "(the user, 11-24)" | D3 | git 38edadb; the header comment of `swarm/sw` |
| LANE.md "(the user, 24 Nov)" | D4 | git 3d3b6da |
| LANE.md the M83 example | D5 | git b7a88ea; `rounds/R10/JOBS.md` (M83), `swarm/M83/`; suggest a line in K76 |
| ORCH.md "(the user, 24 Nov)", "(24 Nov)" | D11, A12 | git 13544d4, 3d3b6da |
| ORCH.md "(The value of this step lies ...)" | A14 | K68 (`knowledge/process.md`); git df8dad9 |
| CLUSTER.md "(11-23, exit 0:53)" | D7 | `rounds/R10/JOBS.md`, M77/Q2PLANE rows of 11-23 (exit code kept) |
| CLUSTER.md "(M81/ARCS ran two versions ...)" | D7 | `rounds/R10/JOBS.md` (M81/ARCS), `swarm/M81/REVIEW.md` |
| CLUSTER.md "(used to salvage outputs ...)" | A21 | git 23e3e83 |
| CLUSTER.md "M84, 11-23 (...); adopted 11-23" | D8 | K82, `rounds/R10/algorithms/INFRA.md`, `swarm/M84/REVIEW.md` |
| CLUSTER.md master's F4-statistics parenthetical | D9 | K81 |
| CLUSTER.md "hand-written times were wrong twice" | A23 | git 7268627, 8eab476; no K-entry |

## Ideas beyond these files

1. A rules lint. A small check, run with `swarm/sw facts check` or before committing rules/, that tests:
   - every "`rules/X.md`, Section" pointer and every cited K-number exists;
   - no line is longer than the width.

   It would have caught both AWS pointers and K76's phantom rule. The same check could scan
   `knowledge/*.md`, `INDEX.md`, `qslib/README.md` and the launcher's prompt strings.
2. One source for the Codex prompt. `codex_lane.sh` restates about ten rules: limits, git, scratch, unfinished
   runs, the stop line. Two of them are stale now (O1 b, c). Let its first message say only "read
   rules/COMMON.md and rules/LANE.md", plus the Codex mechanics: non-interactive, how a turn ends, how to pause.
3. Facts that code enforces belong to the code. `swarm/sw run` could print its effective limits at start: cores,
   memory cap, timeout. The rules would then name only the knobs, and the numbers could not drift. The node
   exclude list could live in one file that the drivers source.
4. A pause state for Codex lanes. The launcher could record `swarm/.state/<ID>.paused` with the pending
   requests. The local watcher already wakes when a job ends; it could then list the paused lanes whose requests
   have all reported, which would make resuming a lane mechanical.
5. Rule changes carry their K-entry. When a rule is added after an incident, write the incident into
   `knowledge/process.md` in the same commit and let the rule cite the K-number. Today several incident notes
   live only in commit messages (table above).
