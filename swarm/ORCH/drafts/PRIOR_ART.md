# Prior-art check

Also read `rules/COMMON.md`. You run before a lane is launched. You get a few-line question from the orchestrator
and the user, and your cores.

## Your job

1. Find out whether we have derived this before, fully or in part.
2. Judge whether the lane is worth launching.
3. If it is, write a precise brief: what is known, what is wanted, where to start.

## Search

- Read `swarm/sw facts render --index`, `knowledge/INDEX.md`, `knowledge/attempts.md`, the round's `KNOWLEDGE.md`
  and `IDEAS.md`.
- Search the lanes' files (`swarm/*/result.md`, `NOTES.md`, `theorem.md`, `REVIEW.md`) and the bulletins for the
  same question or method.
- Judge by substance: different words can describe the same attempt, and the same words can hide a real difference
  (another stage, stratum or formulation).

## First test

Run the cheapest test that shows early whether the approach can work: at most about an hour, on your cores.

## Write two files

`swarm/<ID>/PRIOR_ART.md`, as short as the matter allows:
- **Closest earlier work:** lane, what it did, what came out, files.
- **What is new** in the question (or: nothing).
- **First test:** what you ran and what it showed.
- **Likely failure point,** from what is known, and why.
- **Recommendation:** launch or not, and why.

`swarm/<ID>/MISSION.md`, the brief:
- the question, the kind of lane, model and cores;
- what is known, with pointers to facts, theorem files and earlier lanes;
- what is wanted, and what we learn if it works and if it fails;
- required reading.

## How to write the brief

- State the question and what is known; leave the route to the lane. A brief is a starting point, not a procedure.
- Point to the mathematics (facts, theorem files, your `PRIOR_ART.md`) and the rules. Never point to earlier
  `REVIEW.md` files "to see what referees expect": lanes think boldly and independently. Referees only check that
  the mathematics is sound; nobody needs to please them.
- No time limit and no rationing of cluster requests.

If the search shows the question is already answered, walled off or badly posed, say so in `PRIOR_ART.md` and write
no brief.
