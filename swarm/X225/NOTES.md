PAUSED 08:29 | now: waiting for cluster per ORCH 08:13 | since last: Lean through all wind components and OUTUN passed, OUTULData0 hit the 5 GiB cap after 80 s | next: ORCH cluster request below, then check.sh

## Cluster request for ORCH

Please resume statement 23 on branch X225. The code is at `54830432b243ebbfb0060cfe10508890216a7c57` from base `1ace35f`. The later commits here only document the work. Use the pressure project, including its existing X209 modules and cached dependencies. The toolchain and Mathlib are both v4.36.0, pinned in lean-pressure. No Python, vacuum build or scratch files are needed for Lean. Keep the two projects' Lake caches separate.

Request one cluster job with 2 CPUs, 32 GiB, 5 h and one Lean thread. This is an initial allocation for profiling, not a measured requirement. The only current lower bound is a failure in the 5 GiB workstation cgroup. Please record time and peak RSS and report a large peak before spending time reducing it. No job has been submitted. There are no live X225 commands.

In the cluster checkout, from the repository root with the pressure cache ready, run the following in the job. The first line checks sources against the lane manifest. The first build isolates the present failure and the second includes both pressure targets, the Laurent transfer and the parent theorem. Lake can reuse the preceding build.

```bash
set -eu
sha256sum --check --quiet swarm/X225/generated.txt
cd lean-pressure
export LEAN_NUM_THREADS=1
/usr/bin/time -v lake build QS.Proofs.QuarticRigidityHalfSplitOUTULData0
/usr/bin/time -v lake build QS.Proofs.QuarticRigidity
/usr/bin/time -v ./check.sh
```

Keep a record of the individual module times, the final exit codes and the line for QS.QuarticRigidity.proof in the audit. If the package audit cannot run in the cluster job, it is still pending. The ordinary workstation command for the package is `SW_MEM_GB=5 LEAN_NUM_THREADS=1 SW_TIMEOUT=3600 swarm/sw lean-pressure X225 check.sh`. Follow the latest [INBOX](INBOX.md). No clean local build or more splitting to meet the workstation limit.

## Current checkpoint

- Last workstation command was `SW_MEM_GB=5 LEAN_NUM_THREADS=1 SW_TIMEOUT=3600 swarm/sw lean-pressure X225 lake build QS.Proofs.QuarticRigidityHalfSplitOUTV` on cores 4–5. It finished at 08:28:47 EST. The wrapper returned 1, the Lean child returned 137, and cgroup oom_kill increased from 2 to 3. See [timings](timings.txt). The package audit was deferred at the explicit pause instruction.
- The five handwritten HalfSplit modules passed. So did files 1–47 of [generated.txt](generated.txt), through HalfSplitOUTUN. This proves the longitudinal pieces, both corrections, rawBf5 = bf, the carry checks, all wind components, scale recovery, row ordering and the normal contribution to the u entry. The transfer proof passed in HalfBasisC52 before the two new pressure links and changing its proof import from public to private.
- File 48, HalfSplitOUTULData0, imports HalfSplitOUTUN. It checks outULGuard and outULPart0Row23_ok and outULPart1Row23_ok. No completed olean or precise failing declaration was reported. Files 49–69 and the two original comparisons are unverified. The generator ran to completion and exact Python replay matched both original targets. No mathematical GAP found.
- The coarser generators remain available from git. Commit `f7ebdfd` has the scaled calculations before the separate cross products and wind splits. Commit `42729be` has the cross products but still combines the wind calculations. Use the current code first. Profile before comparing those alternatives in separate scratch trees, as their file layouts differ.
- Reproduction commands, input provenance and method are in [result.md](result.md). In this sandbox direct sync could not write the index and its escalation was rejected. Named Git commits followed by `GIT_INDEX_FILE` pointing to a scratch copy of the clean index allowed `swarm/sw sync X225` to record the sync.
