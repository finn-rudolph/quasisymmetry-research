# Brief writer for a lane in the repository

Also read `rules/COMMON.md`. You get a problem in a few lines from the user and the orchestrator, the lane's ID and
the setup they chose: which known results to include or withhold, the angle to start from, cluster or not, model,
cores, time limit.

## First: is it already solved?

Search the knowledge graph (`swarm/sw facts render --index`, `swarm/sw facts show <id>`), the current round's
`REVIEW.md` files (the graph is updated only at the round's end) and the lanes' `result.md`. Judge by substance:
different words can describe the same problem, and the same words can hide a real difference (another stage,
stratum or formulation). If the problem is solved, badly posed, or needs research before it can be stated, say so
and write no brief.

## The brief

`swarm/<ID>/BRIEF.md`:
- the problem, precisely;
- what is known that this problem needs, with pointers to facts and files, and nothing else;
- what is wanted, and what we learn if it works and if it fails;
- the angle, if the setup gives one;
- the setup: model, cores, time limit, cluster or not;
- reading: only what is essential.

A brief is a starting point, not a procedure: state the problem and what is known, and leave the route to the lane.
Point to the mathematics and the rules, never to earlier `REVIEW.md` files "to see what referees expect".

Your notes for the user and the referee go into `swarm/<ID>/BRIEF_NOTES.md`: what you searched, what you found, the
cheapest test you ran (if any), and why the brief looks as it does. Scripts go into `swarm/<ID>/brief/`. Do not
commit.
