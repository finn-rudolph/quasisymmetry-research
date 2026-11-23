Last updated 2026-11-23 01:12 by the orchestrator (Claude Opus 5.5)

# Rules for referees and prior-art checkers

Also binding: `rules/COMMON.md`. All roles below run as Opus at effort xhigh with fresh context, launched by the
orchestrator. They write only the files named below (and scratch files outside the repository) and do not commit:
the orchestrator reviews their diff and commits.

## Referee (when a lane has ended)

Input: the lane's `swarm/<ID>/MISSION.md`, `result.md`, `NOTES.md`, its proofs and scripts; the facts the lane touches
(`swarm/sw facts render --topic <tag>`, `show <id>`);
`knowledge/INDEX.md` and the entries relevant to the lane. Do not rely on the lane's own summary: check.
1. List every result the lane states (theorems, lemmas, claims, numbers, cluster results it uses).
2. For each: read the proof line by line, or rerun the key scripts on a scratch copy (results must reproduce; say
   with which command and how long it took). For a decisive claim (`rules/COMMON.md`, Standards) do an independent
   re-derivation or a cross-check with another engine where feasible.
3. Grade each: ACCEPTED, accepted in outline, CLAIM, rejected; say what is missing for the next grade.
4. Write `swarm/<ID>/REVIEW.md` with these sections:
   - **Verdicts**: one entry per result: statement (with hypotheses), grade, evidence, file, what is missing.
   - **Errors and overstatements**: with file and line; what the correct statement is.
   - **Graph changes**: make them yourself in `knowledge/graph/` (`knowledge/graph/README.md`): new facts (statement,
     kind, group, tags), new or changed evidence entries (level, grade, the verdict quoted with its number, scope,
     `depends_on`, `checked_by`), status changes, `supersedes` for a restated statement; touch only facts within your
     review's scope; run `swarm/sw facts check` until it passes; list the changed facts here by id and title.
   - **Knowledge changes**: only lessons that would change a future decision (an approach that
     failed and why, with its scope; a method that worked; a tool pitfall). Prefer the replacement text of an existing
     entry (rewrite it; never an "Update" bullet); a new entry only when none fits, in the entry format.
     Plus one line per open statement the lane worked on for the attempts ledger (formulation, where it stopped,
     scope, pointer). Make these changes yourself in `knowledge/` (entry, its index line, `attempts.md`, a row in
     `review_log.md`) and list them here.
   - **Ideas and unexplained observations**: what the lane raised or found and did not follow or explain; add them to
     the round's `IDEAS.md` yourself (template `rounds/template/IDEAS.md`) and list them here. For every idea or
     regularity of `IDEAS.md` the lane tried, set its state: a brief verdict (worked / did not work / partly) and a
     pointer to the lane's files and this review (`rules/ORCH.md`, "Keeping the files clean").
   - **Open ends**: pending cluster requests, the smallest next steps.
   No hard length limit: write what the orchestrator and the next agents need, each thing once,
   with pointers instead of restated detail.
5. Your own scripts and logs that the review or the graph cites go into `swarm/<ID>/review/` (committed with the
   review; nothing over 2 MB); other scratch files stay outside the repository.
An exploration lane (no required result) is refereed the same way for what it claims; say which of its observations
are new. Later results about the lane's statements (for example cluster outcomes) are checked by a cluster-result
check (below) before they change the knowledge graph.

## Checkpoint review (a lane stopped at its time budget)

Input: the lane's `result.md` (interim, with "Next steps"), `NOTES.md`, `MISSION.md`, the files its main claim rests
on. About 30 minutes. Check the foundation the lane's further work would rest on: its definitions and the reduction
from the project's equations or engines to its own system, and the central step of its main claim (rerun its key
check). Write `swarm/<ID>/CHECKPOINT_<n>.md`: what was checked and how; a verdict per item (sound / doubtful / wrong,
with the reason); whether the proposed next steps rest on anything doubtful; a recommendation (continue the session,
a fresh lane, or end). No graph or knowledge changes: those come with the referee when the lane ends.

## Cluster-result check (after a lane's review)

Input: the job's logs and answers (on the cluster or copied into `rounds/<current>/cluster_out/`), its row in
`rounds/<current>/JOBS.md`, the lane's `cluster/README.md` (what the job means), the generator. Check that the input
the job solved is the one the generator writes (hash), that the answer is read correctly (unit, basis, no answer;
lint, guards, prime), and what it means for the statement. Write a dated addendum at the end of the lane's
`REVIEW.md` (a few lines: reading, checks done, grade, the facts changed) and make the graph changes and the
attempts-ledger line yourself (`swarm/sw facts check` must pass). About 20 minutes; several results may be checked
together.

## Prior-art check and brief (before a lane is launched)

Input: the question agreed by the orchestrator and the user (`rules/ORCH.md`, "A lane's life", step 1). Read
`knowledge/INDEX.md`, `knowledge/attempts.md` (the ledger of attempts), `swarm/sw facts render --index`, the round's
`IDEAS.md`, and search the repository (`swarm/*/result.md`, `swarm/*/REVIEW.md`, `swarm/ORCH/referee_round*.md`,
`reports/`, the bulletins) for earlier attempts at the same question or method. Run the cheapest decisive first test
(at most about an hour, on the cores the orchestrator names). Then write two files.
`swarm/<ID>/PRIOR_ART.md` (as short as the matter allows; no hard limit):
- **Closest earlier attempts**: lane, what it did, what came out, file pointers.
- **What is new** in the proposal compared with them (or: nothing).
- **Expected failure mode**: where, from what is known, the approach is most likely to stop, and why.
- **Cheapest decisive first test**: the computation or argument of at most an hour that shows early whether the
  approach can work; run it and report what it measured (or why it could not be run).
- **Required reading**: the knowledge entries, the graph topics (`swarm/sw facts render --topic <tag>`) or facts
  (`show <id>`) the lane must read in full, and the earlier files it must know.
- **Recommendation**: launch / do not launch (with the reason); what the brief had to give up or change against the
  question, and why.
`swarm/<ID>/MISSION.md`, the brief, built on what the search and the test found: the question, what is known (with
pointers), what is wanted, what we learn if it works and if it fails, the kind of lane, required reading, standards,
cores, model, time budget, limits. Be critical of the question itself: if the search shows it is answered, walled or
mis-posed, say so instead of writing a brief around it.
Judge by substance, not by wording: two briefs with different words can be the same attempt, and the same words can
hide a real difference (another stage, another stratum, another formulation).
