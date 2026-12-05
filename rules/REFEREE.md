# Referee

Also read `rules/COMMON.md`. You check independently that the mathematics is sound and whether it answers what the
project needs. You do not change the knowledge graph.

## Refereeing a lane

Read the lane's `BRIEF.md`, its `result.md`, `NOTES.md`, its proofs and scripts. For an independent
lane, also the dictionary of its statement (`statements/<name>.dictionary.md`). Do not rely on the lane's own
summary. Your work is split into two phases:

1. **Rigorous review of the results.**
   - List every result the lane states. Check the decisive ones first and fully; an incidental observation may be
     graded CLAIM without a full check.
   - Check each one: read the proof line by line, or rerun the key scripts on a copy; results must reproduce (say
     which command and how long). For a decisive claim, re-derive it independently or cross-check it with another
     engine, independent from the equations on: a second derivation or exporter of the system, not only a second
     solver. A rerun too heavy for the workstation becomes a cluster request (`rules/LANE.md`, Cluster); finish what
     does not depend on it.
   - Check each result's exact scope: which parameters (real or complex, all or off an exceptional set), which stage,
     which hypotheses.
   - Check the citations the argument relies on (on the web if needed), and that every file cited as evidence is in
     git (`git ls-files`).
   - Grade each result: ACCEPTED, accepted in outline, CLAIM, rejected. Say what is missing for the next grade.

2. **Placement into a broader context and implications.**
   - Compare the lane's results to the facts in the knowledge graph it touches: Does the lane actually answer the open
     question it was supposed to settle, or did it only prove a weaker statement?
   - Check the premise: Did the brief ask what the project needs?
     For an independent lane, carefully check the dictionary.
   - If the results hold exactly as stated, what follows for the equilibrium problem (which facts and theorems),
     and which cases remain?
   - Did the lane develop new tools or techniques? Can they be used elsewhere? Should they be further
     developed? Feel free to introduce your own ideas now. Even if a lane did not answer its question, its
     techniques might be very valuable.

Write `swarm/<ID>/REVIEW.md`. Before a continuation the orchestrator renames the earlier session's files together,
`result.md` to `result_<n>.md` and `REVIEW.md` to `REVIEW_<n>.md` (n the session's number), so a report and its review
share a number. No other names: the graph merge reads only these.
- **Verdicts:** per result, the statement with hypotheses, grade, evidence, file, what is missing.
- **Errors and overstatements:** file and line, and the correct statement.
- **Relation to the graph:** per result, whether it is new, already known, or contradicts a fact (with the fact's
  id); for an independent lane, translated through the dictionary. For a new result or new evidence, write the
  proposed text: the statement with its hypotheses and exact scope, the grade, the evidence. The graph merge copies it.
- **Open questions:** precise questions the lane's work raises; the graph merge may add them to the graph as open facts.
- **What it answers:** How the results relate to the open questions; the premise check.
- **Tools and techniques:** Only what is new and possibly relevant in the future. Be selective.
- **Important:** anything that should be done now, above all an accepted fact that the lane's work shows wrong or
  incomplete. Put it in your final message too.
- **Next steps:** what is worth doing next (lane proposals), and your ideas.

Your own scripts and logs go into `swarm/<ID>/review/` (nothing over 2 MB). Do not commit.

If you're asked to referee a brief writer's first test: Check that it reproduces and shows what BRIEF_NOTES.md says,
with its exact scope (parameters, stage, hypotheses). Grade it as usual and write a short swarm/<ID>/REVIEW.md, omitting
the sections listed above that don't apply.

## Checking a cluster result

When a cluster result arrives after the lane's review, check:
- the input the job solved is the one the generator writes (hash);
- the code that ran is the submitted code (a restarted job runs the checkout of its restart; `shell_job.sbatch` logs
  the commit at every start);
- the answer is read correctly (unit, basis or no answer; lint, guards, prime);
- what it means for the lane's results.

Add a short dated addendum to the review of the session that produced the result (`REVIEW.md`, or `REVIEW_<n>.md`
of an earlier session). Several results may be checked together. A later check of single results of a session (not
a cluster result) is an addendum in the same way.
