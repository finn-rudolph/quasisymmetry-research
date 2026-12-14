# Independent replay of (N) in job 32790516

Opus xhigh investigated the running job on 13 December 2026. ORCH verified
the [final Slurm log](cluster_out/ORCH_comparator/final_32790516.txt) at
00:30 EST on 14 December. The investigation used the comparator log, Slurm
accounting and Lean v4.36.0's `Lake/CLI/Check.lean`, `LeanChecker.lean`
and `Lean/Replay.lean`. No proof or statement in (N) was changed.

## Verdict

**The batch job ran out of memory. None of the six kernels accepted the
export in this run. No mathematical error has been identified.** The
frozen-statement match, whitelist of axioms, earlier ordinary Lean build
and axiom audit all passed. Independent replay remains open.

Slurm recorded three memory kills in the batch step. Lean paranoid exited
with 137, consistent with SIGKILL. The comparator records only its first
failure code. It gives no separate cause for nanoda or Lean default. The
other three kernels gave explicit timeout or reduction-budget diagnostics.
The aggregate count does not establish which processes were killed.

## Stages

| Stage | Outcome | Basis |
|---|---|---|
| Sandboxed build of challenge and solution | passed: "Build completed successfully" for both. Lake replayed cached outputs, with linter warnings only | log, lines 1–5 and the line before the solution export |
| Export | challenge 91.7 MB (12:37), solution 2.06 GB (12:46, Dec 12) | temp files on scratch |
| Statement match (`compareAt`) and axiom whitelist (`checkAxioms`, only propext, Quot.sound, Classical.choice) | **passed** | `verifyMatch` runs `verifyCompare` before `runKernels` and throws on failure. The kernels ran, so it passed |
| 1. Lean paranoid (`leanchecker-paranoid --silent --from-export`) | exited 137, no kernel diagnostic | first error reported by the comparator |
| 2. lean4lean | rejected: uncaught `(kernel) deterministic timeout` at `QS.NineRowsGenericFibreProof.packed_supp._proof_1_9` (private) | log |
| 3. nanoda | rejected, **nothing printed** | log |
| 4. con-leche (`--verified`) | rejected: "internal error: fuel exhausted: whnf loop" at `QS.TStar.FixedCurvature.mixed_raw_mem`, fold position 68080, after 1606 s | log |
| 5. con-ron (`--verified`) | rejected: the same fuel exhaustion at the same declaration and position, after 207 s | log |
| 6. Lean default (`leanchecker --silent --from-export`) | failed without a separate diagnostic | log |
| Exit status | comparator 1, Slurm `OUT_OF_MEMORY`, batch exit `0:125` | [summary](cluster_out/ORCH_comparator/final_32790516.txt) |

### Timeline

- After one preemption, the job restarted on node2437 at 12:34:58 on 12 December.
- The paranoid kernel started at about 12:56. In the first, preempted run, compare and axiom took about 9 minutes.
- The paranoid kernel was still running at 20:25 (R21 record).
- By 09:10 on Dec 13 the log showed lean4lean (R22 record). So paranoid took between 7.5 and about 20 hours.
- nanoda ended at about 09:28: con-leche and con-ron used about 30 minutes before the default kernel started at 09:59.
- Correction to the earlier records: "lean4lean seen 10:06, still running at 13:34" was in fact the Lean default kernel.
  The earlier readers saw lean4lean lines in the tail of the log.
- The last replay ended at about 00:25 on 14 December, after approximately 14 h 26 min. The batch step ended at 00:25:17, after 35 h 50 min 19 s.

lean4lean logged 1,115 slow declarations ("took N", presumably ms). They total about 4.8 M (about 80 min if ms).
The maximum was about 87 s, in M155 replay certificates.

## Resources for the batch step

Slurm provided 8 CPUs and 300 GiB. These samples are from 13 December.

| Time | Summed RSS of the step | CPU time |
|---|---|---|
| about 23:25 | 282.6 GB | 1-13:20:59 |
| 23:30:55 | 289.4 GB | 1-13:25:30 |
| 23:31:25 | 290.0 GB | 1-13:26:00 |
| 23:34:44 | 294.3 GB | 1-13:29:26 |
| 23:35:39 | 295.2 GB | 1-13:30:11 |

- Final Slurm batch MaxRSS was 314,573,388 KiB, approximately 300 GiB.
  The top-level `/usr/bin/time` value of 2,882,332 KiB misses the peaks
  of the sandboxed checks. Use Slurm for this batch.
- The samples showed increasing CPU time and memory during the final
  replay. Neither those samples nor the final step peak supplies per-kernel
  peak memory.
- For scale: one kernel check in X138's cluster build of these modules (`NineRowsGenericFibreDividedG123`) took
  46 GB and 1.75 to more than 3 hours on its own (R20 JOBS, 32663958).

## Comparator facts that matter here

1. **`--silent` hides the Lean kernels' reasons.** In `LeanChecker.checkExport`, `--silent` suppresses the line that
   states the reason ("rejects the solution: {e}"). Both Lean kernels are called with `--silent`, so any kernel
   exception gives exit 1 with no text.
2. **Only the first error survives.** `runKernels` keeps the first failure
   (`result <|> …`). The message naming Lean paranoid appears beside the
   final replay. Its 137 belongs to Lean paranoid.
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
   survived when the comparator deleted its own temp files at exit. The comparator accepts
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
The silent failures require their own diagnostics. Estimates of memory cost from a whole batch step cannot
establish the cause for one checker.

## Preserved exports

At 00:30 on 14 December ORCH retained the two identical first-run exports
by hard link in `~/orcd/scratch/orch/out/ORCH/final/export-32790516/`.
The directory contains both files and `SHA256SUMS`.

| Export | Bytes | SHA-256 |
|---|---:|---|
| challenge.export | 91,699,346 | `b4d1f564a406c0e9252c749b97a7aabe28e5051116a3f893be9bf6ed81c96c62` |
| solution.export | 2,062,209,058 | `766a9b2fd719ff859ccfad779b7962d4e5da225b9066bc068519bc3a2acaa646` |

## Suggested tests

1. **One job per kernel on the saved export**, outside the comparator, under `/usr/bin/time -v`.
   - Lean default, and `leanchecker-paranoid --from-export` **without `--silent`**: each on a node with at least 1 TB
     (mit_preemptable), for 48 h. Collect a diagnostic and a measured peak for each process.
   - nanoda: on its own with the same configuration (from the temp config shown above), to get its exit code and
     message.
2. **lean4lean and con-\* on a small export.** Export only the closure of `QS.TStar.FixedCurvature.mixed_raw_mem`
   and `QS.NineRowsGenericFibreProof.packed_supp`, and run lean4lean and con-* on it. Before that, check
   `lean4lean --help` for a fuel or heartbeat flag and rerun with a raised budget. The test answers "budget or
   rejection" in minutes rather than a day.
3. **A separate default-kernel verdict.** Afterwards, if wanted, run `lake comparator --challenge-from-export …
   --solution-from-export …` without `--paranoid`: statement match, axiom check and Lean default only, on a large
   node.

## Recommended fixes (the (N) proof stays as it is)

- Measure individual kernels separately with diagnostics enabled. A default-kernel
  success would give a narrower result than the original six-kernel target.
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
