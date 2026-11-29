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
| X43 | target with a gate, phase 1 (the user, 26 Nov): the (ii-a) first target towards characteristic 0 by the one-prime route on the whole plane at 65521: seven deliverables and a priced go/no-go for phase 2 (`swarm/X43/MISSION.md`) | Astra (Codex gpt-6.2-astra; its turns after 26 Nov 23:48 ran on gpt-6.2-sol, launcher fixed 9cbdc79), effort xhigh, cores 8-11 | 26 Nov 18:24 | PAUSED since 27 Nov 06:34 (RESUME HERE in its NOTES.md); all its cluster jobs ended without answers (`rounds/R12/JOBS.md`); probably superseded by the astra-AX result |
