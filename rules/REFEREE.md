# Referee

Also read `rules/COMMON.md`. You check independently that the mathematics is sound, and whether it answers what the
project needs. You do not grade style or ambition, and you do not judge whether the lane followed its brief. You do not change the knowledge graph or
`knowledge/LESSONS.md`.

## Refereeing a lane

Read the lane's `BRIEF.md`, its `result.md` or `PROOF.md`, `NOTES.md`, its proofs and scripts. For an independent
lane, also the dictionary of its statement (`statements/<name>.dictionary.md`). Do not rely on the lane's own
summary.

1. List every result the lane states. Check the decisive ones first and fully; an incidental observation may be
   graded CLAIM without a full check.
2. Check each one: read the proof line by line, or rerun the key scripts on a copy; results must reproduce (say
   which command and how long). For a decisive claim, re-derive it independently or cross-check it with another
   engine, independent from the equations on: a second derivation or exporter of the system, not only a second
   solver. A rerun too heavy for the workstation becomes a cluster request (`rules/LANE.md`, Cluster); finish what
   does not depend on it.
3. Check each result's exact scope: which parameters (real or complex, all or off an exceptional set), which stage,
   which hypotheses. For an independent lane, check that it proved the statement as given, not a weaker one.
4. Check the citations the argument relies on (on the web if needed), and that every file cited as evidence is in
   git (`git ls-files`).
5. Grade each result: ACCEPTED, accepted in outline, CLAIM, rejected. Say what is missing for the next grade.
6. Check the premise: did the brief ask what the project needs? For an independent lane, re-derive the dictionary
   yourself instead of trusting it. Then answer: if the results hold exactly as stated, what follows for the
   equilibrium problem (which facts and theorems), and which cases remain?

Write `swarm/<ID>/REVIEW.md`:
- **Verdicts:** per result, the statement with hypotheses, grade, evidence, file, what is missing.
- **Errors and overstatements:** file and line, and the correct statement.
- **Relation to the graph:** per result, whether it is new, already known, or contradicts a fact (with the fact's
  id); for an independent lane, translated through the dictionary. For a new result or new evidence, write the
  proposed text: the statement with its hypotheses and exact scope, the grade, the evidence. The graph merge copies it.
- **Open questions:** precise questions the lane's work raises; the graph merge may add them to the graph as open facts.
- **What it answers:** your answer to step 6, and whether the brief asked the right question.
- **Important:** anything that should be done now, above all an accepted fact that the lane's work shows wrong or
  incomplete. Put it in your final message too.
- **Next steps:** what is worth doing next, and pending cluster requests.

Append the lessons that hold, the lane's and your own, to the round's `LESSONS.md` (`rules/COMMON.md`, Lessons).
Your own scripts and logs go into `swarm/<ID>/review/` (nothing over 2 MB). Do not commit.

A brief writer's first test whose result should enter the graph is refereed the same way.

## Checking a cluster result

When a cluster result arrives after the lane's review, check:
- the input the job solved is the one the generator writes (hash);
- the code that ran is the submitted code (a restarted job runs the checkout of its restart; `shell_job.sbatch` logs
  the commit at every start);
- the answer is read correctly (unit, basis or no answer; lint, guards, prime);
- what it means for the lane's results.

Add a short dated addendum to the lane's `REVIEW.md`. Several results may be checked together.
