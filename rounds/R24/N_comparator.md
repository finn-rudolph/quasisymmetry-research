# Independent replay of (N) in job 32790516

Opus xhigh investigated the job on 13 Dec 2026. ORCH checked the log again at 23:36 EST.
**The default Lean replay was still running.** Evidence comes from Slurm (`squeue`, `sstat`, `sacct`, `scontrol`), the full log
`~/lean/final_dc8f180/comparator.txt`, the job summary, the export temp directory, and the comparator source and
binaries of the v4.36.0 toolchain (`src/lean/lake/Lake/CLI/Check.lean`, `src/lean/LeanChecker.lean`,
`src/lean/Lean/Replay.lean`, strings of the kernel binaries). Investigation was read-only. Host-key verification prevented a direct connection to the compute
node, so the memory measurements cover the whole batch step.

## Verdict

**No mathematical error has been identified.** Three of the first five replays reported explicit resource limits.

- lean4lean hit a deterministic timeout.
- con-leche and con-ron ran out of whnf fuel.

Two (Lean paranoid and nanoda) are silent. The comparator hides Lean paranoid's reason, and nanoda printed nothing.
Memory use approached the 300 GiB allocation. A memory kill is plausible for either silent exit. The batch peak alone cannot identify which process reached it.

The frozen-statement match and the axiom whitelist check **passed** in this run. No kernel has accepted yet. The
default kernel started around 09:59 on Dec 13. See the memory samples below.

The earlier Lean build and axiom audit stand. Full independent replay remains outstanding.

## Stages

| Stage | Outcome | Basis |
|---|---|---|
| Sandboxed build of challenge and solution | passed: "Build completed successfully" for both. Lake replayed cached outputs, with linter warnings only | log, lines 1–5 and the line before the solution export |
| Export | challenge 91.7 MB (12:37), solution 2.06 GB (12:46, Dec 12) | temp files on scratch |
| Statement match (`compareAt`) and axiom whitelist (`checkAxioms`, only propext, Quot.sound, Classical.choice) | **passed** | `verifyMatch` runs `verifyCompare` before `runKernels` and throws on failure. The kernels ran, so it passed |
| 1. Lean paranoid (`leanchecker-paranoid --silent --from-export`) | rejected, **no reason printed** | log |
| 2. lean4lean | rejected: uncaught `(kernel) deterministic timeout` at `QS.NineRowsGenericFibreProof.packed_supp._proof_1_9` (private) | log |
| 3. nanoda | rejected, **nothing printed** | log |
| 4. con-leche (`--verified`) | rejected: "internal error: fuel exhausted: whnf loop" at `QS.TStar.FixedCurvature.mixed_raw_mem`, fold position 68080, after 1606 s | log |
| 5. con-ron (`--verified`) | rejected: the same fuel exhaustion at the same declaration and position, after 207 s | log |
| 6. Lean default (`leanchecker --silent --from-export`) | **PENDING**, running since 09:59:16 on Dec 13 (the log's mtime) | log, Slurm |
| Exit status | The five failures preclude a successful overall result. Expect exit 1 if the comparator returns normally | `runKernels` |

### Timeline

- Restart after the preemption: 12:35 on Dec 12, on node2437. The time limit runs to about 12:35 on Dec 14.
- The paranoid kernel started at about 12:56. In the first, preempted run, compare and axiom took about 9 minutes.
- The paranoid kernel was still running at 20:25 (R21 record).
- By 09:10 on Dec 13 the log showed lean4lean (R22 record). So paranoid took between 7.5 and about 20 hours.
- nanoda ended at about 09:28: con-leche and con-ron used about 30 minutes before the default kernel started at 09:59.
- Correction to the earlier records: "lean4lean seen 10:06, still running at 13:34" was in fact the Lean default kernel.
  The earlier readers saw lean4lean lines in the tail of the log.

lean4lean logged 1,115 slow declarations ("took N", presumably ms). They total about 4.8 M (about 80 min if ms).
The maximum was about 87 s, in M155 replay certificates.

## Resources (Slurm, batch step; 8 CPUs, 300G requested)

| Time | Summed RSS of the step | CPU time |
|---|---|---|
| about 23:25 | 282.6 GB | 1-13:20:59 |
| 23:30:55 | 289.4 GB | 1-13:25:30 |
| 23:31:25 | 290.0 GB | 1-13:26:00 |
| 23:34:44 | 294.3 GB | 1-13:29:26 |
| 23:35:39 | 295.2 GB | 1-13:30:11 |

- **MaxRSS is 314,572,072 KiB**, 728 KiB below exactly 300 GiB: the allocation's ceiling. MaxVMSize is 299.4 GiB.
  That peak was reached before the current kernel, which has not reached it yet.
- 5.03 M major page faults, a count that did not change while I sampled. This is consistent with reclaim pressure
  near the cap during an earlier kernel.
- During the samples, the default kernel was still computing. CPU time advances 30 s per 30 s on one core, and RSS grows about
  17–21 MB/s. At 23:35:39 about 19.8 GB of headroom was left, so it reaches the cap around 23:50–23:55 if the rate
  holds. Check again at about 00:00 with test 1 below.
- For scale: one kernel check in X138's cluster build of these modules (`NineRowsGenericFibreDividedG123`) took
  46 GB and 1.75 to more than 3 hours on its own (R20 JOBS, 32663958).

## Comparator facts that matter here

1. **`--silent` hides the Lean kernels' reasons.** In `LeanChecker.checkExport`, `--silent` suppresses the line that
   states the reason ("rejects the solution: {e}"). Both Lean kernels are called with `--silent`, so any kernel
   exception gives exit 1 with no text.
2. **Only the first error survives.** `runKernels` keeps the first failure (`result <|> …`). The final
   "error: Lean paranoid exited with N" will report only Lean paranoid's exit code. nanoda's code is discarded.
3. **No heartbeat limit in Lean replay.** `Lean.Replay` calls `addDeclCore 0 0`, and 0 heartbeats means no limit.
   So the Lean kernels cannot time out deterministically. They can only finish, raise a kernel exception or be
   killed.
4. **Source options are not exported.** `set_option maxHeartbeats 1200000` and `maxRecDepth 12000` on `packed_supp`
   are not in the export. lean4lean (it has its own FuelConfig and heartbeats) and con-* use their default budgets.
   The con-* fuel appears to be built in: no flag for it shows in their usage strings.
5. **All six kernels share one cgroup.** They run one after another in the same 300 GiB cgroup, together with the
   parent `lake` process. That process parsed both exports for the comparison and may still hold that memory.
   The available measurements cannot resolve the parent process separately.
6. **Silence has multiple possible causes.** A process can be killed without emitting a diagnostic.
   A checker can also suppress or omit its own reason for rejection. Slurm and per-kernel logs are needed
   to tell the possibilities apart.
7. **The export is reusable.** The solution and challenge exports of the preempted first run are still on scratch
   (orphaned temp files) and are **byte-identical** to this run's (`cmp`). For this job, a second copy
   survives when the comparator deletes its own temp files at exit. The comparator accepts
   `--challenge-from-export` / `--solution-from-export`, so reruns need no build.

## Where to investigate the cost

* [`packed_supp`](../../lean/QS/Proofs/NineRowsGenericFibrePacked.lean#L36)
  checks bounds on the support of nine stored rows by kernel reduction. The timeout identifies a private
  subproof. Replay uses its own budget.
* [`mixed_raw_mem`](../../lean/QS/Lib/ConstantCurvatureRaw.lean#L73)
  combines transfer theorems and table identities with kernel checks on bounds and scales. The main proof also
  uses large integer literals and definitional equality. Both con-leche and con-ron identify this declaration.
  Their messages do not isolate the failing subterm.

A smaller export for each declaration would distinguish excessive reduction from other checker limitations.
The two silent failures require their own diagnostics. Estimates of memory cost from a whole batch step cannot
establish the cause for one checker.

## Smallest discriminating next tests

1. **Check the job summary.**
   - the final line "error: Lean paranoid exited with N". An exit code of 137 suggests SIGKILL. Code 1 can represent a silenced exception.
   - the line "Detected K oom_kill events" in the summary file. An event count alone cannot attribute kills to specific kernels.
   - `sacct -j 32790516 --format=State,ExitCode,MaxRSS`. OUT_OF_MEMORY means at least one kill.
   - the "Maximum resident set size" that `/usr/bin/time -v` reports at the end of `comparator.txt`.
2. **Keep the export.** Hard-link or rename one orphaned copy of each export, on scratch outside the temp directory,
   and record its sha256 and size. Avoid `cluster_rm` on that directory.
3. **One job per kernel on the kept export, outside the comparator, under `/usr/bin/time -v`.**
   - Lean default, and `leanchecker-paranoid --from-export` **without `--silent`**: each on a node with at least 1 TB
     (mit_preemptable), for 48 h. Collect a diagnostic and a measured peak for each process.
   - nanoda: on its own with the same configuration (from the temp config shown above), to get its exit code and
     message.
4. **lean4lean and con-\* on a small export.** Export only the closure of `QS.TStar.FixedCurvature.mixed_raw_mem`
   and `QS.NineRowsGenericFibreProof.packed_supp`, and run lean4lean and con-* on it. Before that, check
   `lean4lean --help` for a fuel or heartbeat flag and rerun with a raised budget. The test answers "budget or
   rejection" in minutes rather than a day.
5. **The canonical verdict.** Afterwards, if wanted, run `lake comparator --challenge-from-export …
   --solution-from-export …` without `--paranoid`: statement match, axiom check and Lean default only, on a large
   node.

## Recommended fixes (the (N) proof stays as it is)

- Do not report the current result as a kernel rejection of (N). Record it as "statement and axioms passed, no
  independent replay achieved (resource limits), Lean default pending". When the job ends, update the R24 JOBS and
  LANES wording to match.
- Replace the single sequential `--paranoid` job with per-kernel jobs on the kept export (the a2c85b2 mode, but with
  no rebuild and no `--silent`), with memory sized from tests 1 and 3.
- If con-* cannot be given more fuel, accepting (N) independently needs an upstream fix or a different term shape.
  Report upstream only if the user wants to (it involves contacting people). The proof itself stays unchanged.
  Re-proving `mixed_raw_mem` or `packed_supp` in a new form would be a separate, user-approved change outside the
  frozen (N) project.

## Implications for the pressure project

- Plan for acceptance by several kernels from the start. The proof should not depend on `maxHeartbeats` or
  `maxRecDepth` raised in the source for terms the kernel checks, because the export drops those options.
- Avoid `decide +kernel` over large packed Nat encodings. Also avoid `change`, `convert` and `rfl` steps that make a
  kernel unfold encoded data.
- Prefer many small certificate lemmas, each with a set budget: on the order of a minute and a few GB in the Lean
  kernel. Split tables across declarations so that failures point to one declaration.
- Do not port the packed-certificate machinery of (N) (NineRowsGenericFibre*, the M155 replay certificates, the
  TStar fixed-curvature tables) without re-engineering it. This agrees with "selective porting of clean general code
  only".
- Run the multi-kernel replay on the M190 pilot export early, each kernel separately and without `--silent`. Record
  time and peak memory for each kernel, and keep the exports.
- Budget the memory of replaying the whole project in one process. The batch step involving a 2.06 GB solution export peaked near 300 GiB.
