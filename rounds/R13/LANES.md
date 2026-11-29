Last updated 2026-11-28 21:02 by the orchestrator (swarm/ORCH/open_round.sh)

# Round 13: lanes

Last merge commit: `7f3423a1152aa4a20fec79ed7c17059042361656` (2026-11-27 17:03, "[ORCH] round 11 closed; round 12 opened (LANES, JOBS with NOTE rows for six running jobs, BULLETIN, IDEAS by X57; CURREN...").

Status: opened 28 Nov 21:02, the first round of the new process. Round 12 was not closed (the user: little happened
in it); its reviews go to this round's close, which merges everything since the last merge commit above. Aim: to be
agreed with the user.

## Open items carried over

- Decisions waiting for the user: `swarm/ORCH/WORKING_MEM.md`, "Waiting for the user".
- For this round's graph merge: the reviews since the last merge commit (R12's M93, M107-M112, M115 among them) and
  the results M117 found outside the graph (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`).

## Next lanes

At most three lines, each removed when its lane is launched or dropped (`rules/ORCH.md`, A lane's life).

- none

## Lanes

Next free IDs: M119 (Claude), X59 (Codex). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
