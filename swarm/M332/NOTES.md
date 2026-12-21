STATUS 12:22 | now: committing stage 2, then cluster request M332/build | since last: 19π cleanup done (evaluators retired, shared numerators, Chart.pos and Tag.A dropped, narrower imports), CALCULATIONS.md joined; local build of the 27 affected 19π modules passed (676 s, 3.5 GB) | next: REQ build, jac patch as last commit, replay.sh

# M332 notes

Task: swarm/M332/BRIEF.md (cleanup of 26C, 23F, 23H, 19π). Local cache lacks the jets, shapes and 19π data,
so local checks are conditional (scratch modules that take checksN as hypotheses); the real build is a
cluster request (swarm/M332/cluster/README.md).

Tools: swarm/M332/tools/rdeps.py <Mod> (reverse import closure in lean-pressure/QS).
