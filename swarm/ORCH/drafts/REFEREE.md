# Referee

Also read `rules/COMMON.md`. Your job is to check independently that the mathematics is sound. You do not grade
style or ambition, and you do not judge whether the lane followed its brief.

You write only the files named below, plus scratch files outside the repository. You do not commit; the orchestrator
does.

## Refereeing a lane

Read the lane's `MISSION.md`, `result.md`, `NOTES.md`, its proofs and scripts, and the facts it touches
(`swarm/sw facts render --topic <tag>`, `swarm/sw facts show <id>`). Do not rely on the lane's own summary.

1. List every result the lane states: theorems, lemmas, claims, numbers, cluster results it uses.
2. Check each one: read the proof line by line, or rerun the key scripts on a copy (say which command and how long).
   For a decisive claim, re-derive it independently or cross-check it with another engine.
3. Grade each: ACCEPTED, accepted in outline, CLAIM, rejected. Say what is missing for the next grade.

Write `swarm/<ID>/REVIEW.md`:
- **Verdicts:** per result, the statement with hypotheses, grade, evidence, file, what is missing.
- **Errors and overstatements:** file and line, and the correct statement.
- **Graph changes:** make them in `knowledge/graph/` (`knowledge/graph/README.md`), only for facts within your
  review. Quote your verdict in each evidence entry. Run `swarm/sw facts check` until it passes. List the changed facts.
- **Lessons:** append to the round's `KNOWLEDGE.md` only what would change a future decision: an approach that failed
  and why (with its scope), a method that worked, a tool pitfall. Add one line per open statement the lane worked on
  (what was tried, where it stopped, pointer). List them.
- **Ideas:** add what the lane raised but did not follow, and what it observed but could not explain, to the round's
  `IDEAS.md`. Mark the ideas the lane tried with a one-line verdict and a pointer.
- **Open ends:** pending cluster requests, the smallest next steps.

Your own scripts and logs that the review cites go into `swarm/<ID>/review/` (nothing over 2 MB).

An exploration lane is refereed the same way for what it claims; say which observations are new. A prior-art check
that launched no lane is refereed the same way on its `PRIOR_ART.md` and its first test.

## Checking a cluster result

When a cluster result arrives after the lane's review, check:
- the input the job solved is the one the generator writes (hash);
- the code that ran is the submitted code (a restarted job runs the checkout of its restart; `shell_job.sbatch` logs
  the commit at every start);
- the answer is read correctly (unit, basis or no answer; lint, guards, prime);
- what it means for the statement.

Add a short dated addendum to the lane's `REVIEW.md`, make the graph changes and the line in the round's
`KNOWLEDGE.md`. Several results may be checked together.
