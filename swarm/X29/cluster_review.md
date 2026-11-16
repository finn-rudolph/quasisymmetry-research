# Independent cluster-wrapper review

Reviewer: X29 reduction helper. This is a source review only; no compiler,
solver, network, scheduler or other computation was invoked for it.
Reviewed `cluster/msolve_memfd.c`, `cluster/run_msolve.sh`, and the
supporting README/input-preparation paths as present at review time.

## Findings to address before the smoke test

1. **Launcher cancellation does not currently reach the solver.** The C
   wrapper forwards TERM/INT to its solver child, and GNU timeout supplies
   a process-group TERM/KILL cutoff for elapsed time. But the outer shell
   has no signal trap. A TERM sent specifically to `run_msolve.sh` can
   terminate that shell while leaving timeout and msolve running until
   their original deadline. Run the timeout driver in the background,
   retain its PID, trap TERM/INT in the shell, forward cancellation to
   that driver and wait/reap it before the shell exits. Preserve bounded
   termination and ensure the wrapper does not report completion while
   its solver remains active.

2. **Setup failures do not save an invocation status.** `set -e` applies
   to checksum validation and compilation, while `wrapper_exit.txt` is
   written only after the solver command. Use an EXIT trap after the
   output destination is validated/created so checksum/compile errors
   also leave their exact exit code. An unavoidable SIGKILL or node loss
   may still prevent any final artifact; the README already says so.

3. **Reusing an output prefix leaves stale parts.** `dump_chunks` truncates
   files that the current run emits, but does not remove a previous run's
   higher-numbered parts. An early failure may also leave its previous
   status. The saved part counts permit careful reconstruction, but
   wildcard consumers could combine runs. Prefer refusing a prefix if
   any matching result artifact already exists, requiring a fresh
   output tag. This needs no destructive cleanup.

4. **Local core override is not enforced.** The shell imposes the local
   4 GB limit unless explicit external-allocation mode is selected, but
   accepts an arbitrary `X29_CLUSTER_CORES` in local mode. Enforce local
   cores `0-5`; retain the override only for the externally authorized
   allocation mode described by the README.

5. **Compiler temporary writes need an owned directory.** `cc` can use
   its default `/tmp` for intermediate files despite its final `-o`
   destination being in X29. Under this lane's strict write-only-in-X29
   rule, create and export `TMPDIR=swarm/X29/cluster/tmp` (prefer an
   absolute path after verifying repository-root execution) before
   compilation and solver launch. No package installation is needed.

These findings were reported to the root; this helper has not modified
the runner or C source. Fixes inspected subsequently are recorded below.

## Parts that are sound on source inspection

* `memfd_create(...,0)` deliberately leaves input/answer descriptors open
  across exec. The generated `/proc/self/fd/<n>` arguments refer to those
  inherited descriptors in msolve. stdout and stderr both duplicate the
  log descriptor. Parent descriptors remain usable after the child exits.
* Input chunks are concatenated in manifest order, then rewound. The
  `.parts.list` itself is among the SHA256-checked files. The shell uses
  arrays and quoted arguments instead of command-string evaluation.
* The C parent waits for the solver, handling EINTR, before reading its
  anonymous outputs. Solver exits and terminating signals are translated
  to a stored `tool_returncode`; the shell additionally captures timeout's
  return code, which must be interpreted separately.
* The final log and answer artifacts are each written in chunks at most
  1,400,000 bytes. Each solver output memfd has a requested 64 MiB file-size
  limit; stdout and stderr share one log object. Anonymous input storage
  can exceed the repository's per-artifact limit without creating an
  oversized disk artifact. Exceeding the output cap is inconclusive.
* Explicit output prefixes are restricted to
  `swarm/X29/cluster/results/`, and the shell accepts only simple tags.
  Under the expected clean checkout (no path-replacing symlinks), all
  persistent outputs are in X29. No network or submission command exists.
* After the child has exited, any output-copy failure cannot strand a
  live solver. Before fork, input failures likewise create no child.

## Optional hardening

Check the return values of `setrlimit` in the C child so the status cannot
claim an output limit that failed to install. A checked lower inherited
limit could also be reported rather than silently replacing metadata.
This is separate from the five launcher issues above.

After fixes, root should run the prepared tiny unit-ideal smoke test in
the lane's sole heavy slot, then a deliberately short timeout/cancellation
check if needed to validate the new signal path. None of these tests
would provide a research exclusion; they validate job transport only.

## Follow-up source review: launcher fixes inspected

The root updated `cluster/run_msolve.sh`; this helper reread it in full.
All five material findings above are now addressed on source inspection:

* The driver runs asynchronously, its PID is retained, TERM/INT cause
  the EXIT cleanup to forward TERM and wait for that driver.
* An EXIT trap records the captured invocation status on setup and
  solver failures after a fresh output destination is accepted.
* Existing result prefixes are rejected before installing that trap,
  preserving prior result artifacts without truncating or mixing them.
* Local mode rejects any core range other than `0-5`.
* `TMPDIR` points to the created `swarm/X29/cluster/tmp` directory using
  an absolute path rooted at the invocation's repository working directory.

The expected ordinary timeout/TERM cleanup and setup-status paths are
sound. An additional minor robustness recommendation was sent to root:
ignore TERM/INT inside `finish()` itself while it waits for the driver's
bounded cleanup, so repeated soft signals do not interrupt that wait.
SIGKILL remains inherently unable to guarantee final artifacts.

This addendum is still source review, not an executed smoke or signal
test. No compiler or solver was run by the reviewer.
