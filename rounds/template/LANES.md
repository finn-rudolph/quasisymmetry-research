Last updated <YYYY-MM-DD HH:MM> by <agent>

# Round <n>: lanes

Status: opened <date> after round <n-1>'s close. Agreed with the user: <the round's aim>.

## Open items carried over

- <item, with a pointer to where it is recorded>

## Lanes

Next free IDs: M<n> (Claude), X<n> (Codex). Prior-art checks that launched no lane: <ID> (<one line>;
`swarm/<ID>/PRIOR_ART.md`). A lane's State cell holds at most about 20 words plus a pointer (`rules/ORCH.md`,
"Keeping the files clean"); when the lane ends, the usage (tokens, tool calls, duration) of the lane and of its
referee goes into it (`rules/ORCH.md`, "A lane's life" 5).

| ID | Question | Model, cores | Started | State |
|---|---|---|---|---|
