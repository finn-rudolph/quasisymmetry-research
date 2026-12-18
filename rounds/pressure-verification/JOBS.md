# Pressure verification between rounds

Jobs after [R24](../R24/RESULTS.md). The [earlier register](../R24/JOBS.md)
holds the original request, submission and cache history. See the
[work still awaiting verification](LANES.md).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 12-18 16:08 | X261/combined | NOTE | 33577967 | Carried from R24 at fc8f27f. Await the eight transverse inputs, twelve local roots, six path lemmas, interface tests and the check of five inherited dependencies. The other staged lanes supply those five proofs. |
| 12-18 17:27 | X261/combined | SUB | 33631594 | fc8f27f, the same targeted cached build as 33577967 with a 12:00:00 limit for earlier backfill, 16 cores and 256 GiB on mit_preemptable. Attempt 2 of 33577967 reached 7026 of 7031 modules in 2 h 42 min at 67 GB peak. The four normal modules replay from cache. TransverseInvPole took 13182 s alone. Expected 5 to 8 h. At start it exits if 33577967 is running and otherwise cancels 33577967. |
