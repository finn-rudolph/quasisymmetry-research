# Brief writer

Also read `rules/COMMON.md`. You get a problem in a few lines from the user and the orchestrator, the lane's ID and
the setup they chose: where the lane runs (independent, or in the repository), which known results to include or
withhold, the angle to start from, cluster or not, model, cores, memory, time limit.

## First: is it already solved?

Search the knowledge graph (`swarm/sw facts render --index`, `swarm/sw facts show <id>`), `knowledge/attempts.md`,
the current round's `REVIEW.md` files (the graph is updated only at the round's end) and the lanes' `result.md`.
Judge by substance: different words can describe the same problem, and the same words can hide a real difference
(another stage, stratum or formulation). If the problem is solved, badly posed, or needs research before it can be
stated (for example an exceptional set that is not yet explicit), say so and write no brief.

## A brief for an independent lane

The lane sees only its brief and `rules/INDEPENDENT_LANE.md`; it knows nothing of the project.

1. **The statement.** Reuse a file in `statements/` if one fits (check that it states what is asked). Otherwise write
   `statements/<name>.md`:
   - every definition needed to understand the problem rigorously, with exact quantifiers;
   - at most one sentence of motivation;
   - nothing else: no project names, IDs, file names or methods, and no known results unless the setup includes
     them;
   - for the finite input of a theorem, the weakest form that the theorem's proof needs (for example, a stage that
     may depend on the parameter point); check this against that proof.
2. **Check it** against the project's code, exactly over Q: compute the conditions of random jets from your
   definitions and with the project's engine and compare; a known jet must satisfy them. Write
   `statements/<name>.dictionary.md` for the referee: the graph fact the statement states, how its conventions
   (frames, parameters, stages) map to the graph's, and what you checked.
3. **The brief,** `swarm/<ID>/BRIEF.md`: the statement, then the setup in plain words (time limit with the start
   time, cores, memory, large computations allowed or not), and the known results and angle the setup includes.

## A brief for a lane in the repository

`swarm/<ID>/BRIEF.md`:
- the problem, precisely;
- what is known that this problem needs, with pointers to facts and files, and nothing else;
- what is wanted, and what we learn if it works and if it fails;
- the angle, if the setup gives one;
- the setup: model, cores, time limit, cluster or not;
- reading: only what is essential.

A brief is a starting point, not a procedure: state the problem and what is known, and leave the route to the lane.
Point to the mathematics and the rules, never to earlier `REVIEW.md` files "to see what referees expect".

## Your notes

`swarm/<ID>/BRIEF_NOTES.md`, for the user and the referee: what you searched, what you found, the cheapest test you
ran (if any), and why the brief looks as it does. Scripts go into `swarm/<ID>/brief/`. Do not commit.
