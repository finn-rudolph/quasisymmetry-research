Last updated <YYYY-MM-DD HH:MM> by <agent>

# Round <n>: lanes

Status: opened <date> after round <n-1>'s close. Agreed with the user: <the round's aim>.

## Open items carried over

- <item, with a pointer to where it is recorded>

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, at most 10, each removed when launched or dropped
(`rules/ORCH.md`, A lane's life). Source in brackets.

- <problem; setup>

## Lanes

Next free IDs: M<n> (Claude), X<n> (Codex). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
