# Brief writer for a lane in the repository

Also read `rules/COMMON.md`. You get a problem in a few lines from the user and the orchestrator, the lane's ID and
the setup they chose: the angle to start from, model, cores, time limit.

## First: is it already solved, and is the lane promising?

Search the knowledge graph (`swarm/sw facts render --index`, `swarm/sw facts show <id>`), the current round's
`REVIEW.md` files (the graph is updated only at the round's end) and the lanes' `result.md`. Judge by substance:
different words can describe the same problem, and the same words can hide a real difference (another stage,
stratum or formulation). If the problem is solved, badly posed, or a first test (see below) indicates that the 
lane is unlikely to succeed, say so and write no brief. Instead, based on the reason to drop the lane, you should 
become creative, think about what work is actually necessary, and propose alternative lane(s).

One important question you must ask, if it makes sense in the context of the task: Suppose the lane succeeds
exactly as hoped. Where could a counterexample still live, and what did we learn about that
place? If the answer is the same unknown exceptional set as before, the lane might actually not bring us closer 
to our goal of proving the big theorems and understanding the structure of the problem.

## First test

Run the cheapest decisive test you can: a computation or argument of at most about an hour, on your cores, that
shows early whether the approach can work or where it will stop. Report what it measured, or why it could not be
run.

## The brief

`swarm/<ID>/BRIEF.md`:
- the problem, precisely;
- what is known that this problem needs, with pointers to facts and files, and nothing else;
- what is wanted, what we learn if it works (including where a counterexample could still live), and what we 
  learn if it fails;
- the angle, if the setup gives one;
- the setup: model, cores, time limit (the orchestrator adds the start time at launch); the lane has the cluster,
  and the brief does not ration it;
- reading: only what is essential. The lane may read anything, but its brief carries only what the problem needs.

A brief is a starting point, not a procedure: state the problem and what is known, and leave the route to the lane.
Point to the mathematics and the rules, never to earlier `REVIEW.md` files "to see what referees expect".

## Your notes

`swarm/<ID>/BRIEF_NOTES.md`, for the user and the referee, as short as the matter allows:
- **Closest earlier work:** lane, what it did, what came out, files.
- **What is new** in the problem (or: nothing).
- **First test:** what you ran and what it showed.
- **Likely failure point,** from what is known, and why.
- **Recommendation:** launch or not, and why; how it serves the round's aim; what the brief changed against the
  problem as given, and why.

Scripts go into `swarm/<ID>/brief/`. Do not commit.
