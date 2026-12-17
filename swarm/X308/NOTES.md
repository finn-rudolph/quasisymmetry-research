STATUS 09:35 | now: PAUSED for X308/balanced at 3991304 | since last: 21 soundness and small tests passed | next: ORCH measure JCheck then check all consumers

**ORCH, please run X308/balanced** at `399130455373cb2666e8015cf44eeb96f60c6a75`
with the 33342476 archive. [Cluster request and exact roots](result.md#cluster-request-for-orch).
One thread, 2 cores, suggested 336 GiB and 8 h for measurement. In lean-pressure run
`lake build QS.Proofs.PlaceMixtureSum`, then `lake build QS.Proofs.PlaceMixtureJCheck`
separately, then X229/det's original three targets and the listed axiom checks.
The small build and four axiom checks passed, as did both small comparisons.
No heavy local check. The sync wrapper reported a read-only index. Named commits succeeded.

**RESUME HERE.** Compare process and batch peaks, CPU and wall, confirm the
direct applications and 21 use only the permitted axioms. Keep the prior verified
cache until successful. If still above roughly 256 GB, report options to the
user before further work. Keep 23 unchanged and use the serial commands below.

**ORCH, first assessment.** See [process timings](timings.txt) and the [job register](../../rounds/R24/JOBS.md).
For 23, 33337154 peaked at 340018532 K (batch). The first two-target
build reached 250135080 KiB for its largest process (238.55 GiB, 256.14 GB).
The next two builds peaked at 137517268 and 4972744 KiB per process.
The production script at 97d5d8b intentionally overlaps full fifth with
half speed. Keep the checked sources. In swarm/X254/cluster.sh set
`export LEAN_NUM_THREADS=1` and replace its first build with these
successive commands, preserving the later commands and checks.

```sh
measure lake build QS.Data.QuarticRigidityFullFifth
measure lake build QS.Proofs.QuarticRigidityHalfLast
```

This avoids overlap. There is no separate per-theorem measurement or
guarantee the batch will fit a strict decimal 256 GB. Keep the verified
half-speed construction and shared full-speed terminal.

For 21, 33342476 peaked at 325150048 K (batch) and 313614272 KiB
(299.09 GiB) for one process. PlaceMixtureJCheck took 12376 of 12431 s.
The log does not separate detMain and detExc. The raw sinusoid substitution
adds expanded monomials down one long sum before clearing powers. A simple
change is to sum these expansions in pairs with the existing Cert.sumAll
and its soundness proof. This keeps the actual inputs, all guards, determinant
tests and Bézout applications. No extra table. Plan at first assessment was to check the small proof
locally and request a cached, one-thread cluster check of the exact roots.
Keep fbab67f / 33342476 as the verified version pending that comparison.

For handoffs follow AGENTS.md. ORCH resumes from swarm/ORCH/WORKING_MEM.md,
the repository rules and both full Lean guides, including memory and data.
