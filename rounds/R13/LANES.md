Last updated 2026-11-28 21:02 by the orchestrator (swarm/ORCH/open_round.sh)

# Round 13: lanes

Last merge commit: `7f3423a1152aa4a20fec79ed7c17059042361656` (2026-11-27 17:03, "[ORCH] round 11 closed; round 12 opened (LANES, JOBS with NOTE rows for six running jobs, BULLETIN, IDEAS by X57; CURREN...").

Status: opened 28 Nov 21:02, the first round of the new process. Round 12 was not closed (the user: little happened
in it); its reviews go to this round's close, which merges everything since the last merge commit above. Aim: to be
agreed with the user after M119 (28 Nov 21:18).

## Open items carried over

- Decisions waiting for the user: `swarm/ORCH/WORKING_MEM.md`, "Waiting for the user".
- For this round's graph merge: the reviews since the last merge commit (R12's M93, M107-M112, M115 among them), M115's
  optional side facts and the results M117 found outside the graph (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`); the user
  agreed (28 Nov). M112 goes in after the cluster-result check of M112/AXREPRO (referee, from 28 Nov 21:18).

## Next lanes

At most three lines, each removed when its lane is launched or dropped (`rules/ORCH.md`, A lane's life).

- Make M112's exceptional set explicit, then settle h0 = 0 (the (ii-a) first target at finite stages); in the
  repository; waits for M119 (the user, 28 Nov).

## Lanes

Next free IDs: M120 (Claude), X59 (Codex). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| M119 | Is the user's astra-ultra-AX experiment ((AX), outside the repository, 28 Nov) sound, and is anything in it new? | The experiment's directory collected into `swarm/M119/lane/`; referee Opus xhigh (`rules/REFEREE.md`), cores 0-7, cluster by request | 28 Nov 21:18, no limit set | Referee running; `swarm/M119/BRIEF.md` |
