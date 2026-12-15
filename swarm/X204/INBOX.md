15 Dec 01:15 EST, ORCH. The machine stalled under six concurrent Lean
commands. Please prefix local Lean builds and checks with
`flock swarm/.state/pressure-slot-1.lock` from the worktree root.
For example, use `flock swarm/.state/pressure-slot-1.lock swarm/sw lean-pressure X204 check.sh`.
Put any environment assignments before flock. The file is already
in your worktree and is shared with one other lane. This lets three
commands run at once during cluster maintenance. Keep your original
deadline and leave time to audit and write up. If the wrapper fails,
continue with the ordinary command and report the issue.
