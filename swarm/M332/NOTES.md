STATUS 12:25 | now: URGENT: REQ build (swarm/M332/cluster/README.md: before/after Lake times and axioms of 26C, 23F, 23H, 19π at 1a2dc51 on a copy of the int-end cache; 2 cores, 128 GiB, 3 h) | since last: stages 1-2 committed, all generators replay byte for byte, register 450 rows 0 failures | next: jac patch as last commit, result.md

# M332 notes

Task: swarm/M332/BRIEF.md (cleanup of 26C, 23F, 23H, 19π). Local cache lacks the jets, shapes and 19π data,
so local checks are conditional (scratch modules that take checksN as hypotheses); the real build is a
cluster request (swarm/M332/cluster/README.md).

Tools: swarm/M332/tools/rdeps.py <Mod> (reverse import closure in lean-pressure/QS).
