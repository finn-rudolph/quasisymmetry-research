STATUS 15:22 | now: DONE, 21 passed at 4fccae1 | since last: verified 33424971 and all 16 axiom lists, confirmed serial schedule for 23 | next: ORCH retain 3991304 and the attempt 1 cache

[Final report](result.md) supersedes the [provisional assessment](result_1.md).
The two proof files at `3991304` match their copies on the X262 tree
at `4fccae1`. I matched the delivered scratch log byte for byte to the
record on `swarm` at `555821a`. Preserve the cluster cache from
`X308/balanced/run-33424971-1` and the main JOBS register.

For 21, the determinant build peaked at 160424496 KiB in one process
versus 313614272 KiB for the earlier combined build. The new dependency
build peaked at 189346948 KiB. Slurm batch MaxRSS was 195877436 KiB.
PlaceMixtureJCheck took 11146 s versus 12376 s on the previous tree.
Inputs and nodes differed. No open obligation for 21 or further lane work.

For 23, ORCH adopted the two separate one-thread commands in `89d96ea`.
Job 33459110 at `95f28bb` belongs to X254. The original parallel batch
peak is not an individual identity measurement. See the report for the
commands, timings and scope of the comparison.

No new local checks. The sync wrapper previously reported a read-only
Git index lock. Named commits succeeded. For handoff, ORCH follows AGENTS.md
and swarm/ORCH/WORKING_MEM.md at startup and after compaction, including
current decisions, repository rules and both full Lean guides with their
memory and generated data instructions.
