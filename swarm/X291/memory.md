# Ordinary divergent check on the cluster

**Keep the verified balanced sum at `1b6575d7d7570ab0f2ddd3140982515ca86a40c3`.** Both kernel proofs in `QS.Lib.ClockOrdinaryPoleDivergentCheck` and both [applications](result.md#targeted-checks) passed. There is no further optimization request.

Both attempts below used project cache 33403263, two allocated CPUs and a 256 GiB reservation. The target, four packed inputs and orders were the same. The initial wrapper printed two threads for both jobs. The lane cases in `swarm/ORCH/cluster/pressure_targets.sh` set `LEAN_NUM_THREADS=2` at wrapper revision `3ffdcc075` and `LEAN_NUM_THREADS=1` at `d52d0f635` for the successful run. Thus the comparison does not isolate the effect of the summation change. Slurm's batch measurement and the largest process measurement cover different scopes. Neither isolates a single theorem.

| Job | Pin | Outcome | Slurm batch MaxRSS | Largest process RSS |
|---|---|---|---:|---:|
| 33408938 | `1f4912d` | Cancelled after 1 h 31 min 47 s of job time, with paging and an OOM event | 268,435,788 KiB | unavailable |
| 33423701 | `1b6575d` | Passed on restart 1 in 2 h 34 min 53 s of job time | 172,028,952 KiB | 163,299,540 KiB |

For the successful attempt the build took 9,120.16 s elapsed, 8,889.31 s user and 85.34 s system CPU. The earlier attempt had no final build timing or verdict. The [ORCH handoff](INBOX.md) records both outcomes.

The original code builds a right-associated sum over packed input terms. A merge repeatedly traverses a growing polynomial. Even the scalar coefficient of a monomial is multiplied via a full convolution with a constant series. The calculation combines all orders, the substitutions and the elimination in one kernel proof. These row expansions are a plausible source of large retained intermediates. We have no per-stage memory profile.

The balanced version uses the following identity. For a constant a and shift k, coefficient j of the product is zero below k and a times coefficient j−k of the monomial otherwise. `scalar_val` proves that only summand zero in the old convolution survives. `collect_row` proves that the existing balanced `Packed.collect` evaluates to the old row value. Adding that polynomial to itself drops zero terms before the repeated substitutions. `row_root` applies closure of vanishing under addition. All four inputs, guards, order limits, projections and the direct final elimination are preserved. No new dependency or table.

The original N row has 2,392 input terms. A balanced merge places each summand in at most 12 merge rounds. The old sum can merge a tail term through 2,391 other summands. This bounds merge depth only. The kernel still checks the entire identity including all the substitutions and carry conditions.
