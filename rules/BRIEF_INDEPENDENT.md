# Brief writer for an independent lane

Also read `rules/COMMON.md`. You get a problem in a few lines from the user and the orchestrator, the lane's ID and
the setup they chose: which known results to include, the angle to start from (if any), model, cores, memory, time
limit. The lane will see only your brief and `rules/INDEPENDENT_LANE.md`; it knows nothing of the project.

## First: is it already solved?

Search the knowledge graph (`swarm/sw facts render --index`, `swarm/sw facts show <id>`), the current round's
`REVIEW.md` files (the graph is updated only at the round's end) and the lanes' `result.md`. Judge by substance:
different words can describe the same problem, and the same words can hide a real difference (another stage,
stratum or formulation). If the problem is solved, badly posed, or needs research before it can be stated (for
example an exceptional set that is not yet explicit), say so and write no brief; if it needs research, propose that research as a lane of its own.

## Do not steer the lane

The point of an independent lane is a fresh approach. Do not lay out what has been tried, how, or where it stopped,
and do not hint at methods, except what the setup tells you to include.

## The statement

Reuse a file in `statements/` if one fits (check that it states exactly what is asked). Otherwise write
`statements/<name>.md`:
- every definition needed to understand the problem rigorously, with exact quantifiers;
- at most one sentence of motivation;
- nothing else: no project names, IDs or file names;
- for the finite input of a theorem, the weakest form that the theorem's proof needs (for example, a stage that may
  depend on the parameter point); check this against that proof.

Check it against the project's code, exactly over Q: compute the conditions of random jets from your definitions and
with the project's engine and compare; a known jet must satisfy them. Write `statements/<name>.dictionary.md` for the
referee: the graph fact the statement states, how its conventions (frames, parameters, stages) map to the graph's,
and what you checked.

## First test

Run the cheapest decisive test you can: a computation or argument of at most about an hour, on your cores, that
shows early whether the problem is within reach (for example, whether it already holds at a computable stage at a
sample point). Report it in your notes, not in the brief.

## The brief

`swarm/<ID>/BRIEF.md`: the statement, then the known results and the angle the setup includes, then the setup in
plain words (time limit with the start time, cores, memory).

## Your notes

`swarm/<ID>/BRIEF_NOTES.md`, for the user and the referee, as short as the matter allows:
- **Closest earlier work:** lane, what it did, what came out, files.
- **What is new** in the problem (or: nothing).
- **First test:** what you ran and what it showed.
- **Likely failure point,** from what is known, and why.
- **Recommendation:** launch or not, and why; what the brief changed against the problem as given, and why.

Scripts go into `swarm/<ID>/brief/`. Do not commit.
