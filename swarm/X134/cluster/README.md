# Kernel timing requests

## series_profile

In a cluster checkout of X134 with the data cache of X118, use two cores, 256 GiB total, two hours. Build QS.Data.M152CurveIiAlt2SeriesDe and QS.Data.M152CurveIiAlt2SeriesR3H04 first. From lean/ run the following loop once for each row in parallel, with separate output per phase. The local lane also measures the small phases. Keep the output of all completed commands if one exceeds memory.

```sh
for row in De R3H04; do
  (
    for phase in import speed expected comparison chart_u chart_e structure computed; do
      bash ../swarm/X134/cluster/profile.sh "$row" "$phase" > "profile_${row}_${phase}.log" 2>&1
    done
  ) &
done
wait
```

These distinguish import, input and speed checks, proposed coefficients, the cost of comparing equal explicit polynomials, chart intermediates, residual computation forcing the window, and forcing every computed polynomial. The previous end-to-end benchmark is in X118/timeout_measure. Return the timing lines and any errors. All probes use a finite heartbeat limit.

## curve_de

Build the actual public De proof modules with the finite limit and sharing on branch X134. In lean/ run `LEAN_NUM_THREADS=1 /usr/bin/time -v lake build QS.Proofs.M152CurveIiFullSeriesDeAccept`. One core, 96 GiB, one hour, using the X118 data cache. This builds the Alt2 theorem first. The original measured De ran in 14:39 at 60.2 GB. Return both built proof modules and the timing/build logs. This gives two completed kernel proofs while the lane tests faster expansion.

## curve_rows

Build all eight public Full curve rows and Dv, which also check their Alt2 siblings, on the new shared-arithmetic route. Use 32 cores with `LEAN_NUM_THREADS=20`, 380 GiB or more, 2 h 40 m. This build has 135 parallelizable modules with at most 8 bounded decisions each, and one shared chart. The local shared chart including powers took 188 s and peaked at 2.1 GiB. Expected 3–16 GiB per polynomial module, estimated from individual kernel decisions, not measured on the hardest slices. Keep the successful artifacts (including dependencies) even if some targets fail. Return the build log and any errors promptly. In lean/:

```bash
rows=(Dv R0Xi R1W12 R2W21 R3H04 R4H13 R5H22 R6H31 R7H40)
modules=()
for r in "${rows[@]}"; do modules+=("QS.Proofs.M152CurveIiFullSeries${r}Accept"); done
LEAN_NUM_THREADS=20 /usr/bin/time -v lake build "${modules[@]}"
```

## finite_rows, sqrt_plus, sqrt_minus

X118/full_check5 found a second family of M155 timeouts. The three builds below are independent and can start together in separate X134 worktrees, using the X118 data cache. Aim for 2 h 40 m. Each build has parallel row intervals and kernel-checked prefix products shared across its charts. Use 32 cores with 380 GiB or more per build. Run `bash ../swarm/X134/cluster/finite.sh <name>` from lean/. The script sets 16 concurrent modules for each sqrt chart and 20 for the four shorter finite charts. Expected 3–24 GiB per sqrt interval and 2–16 GiB for the others; these are estimates. Return the public modules, dependencies and individual failure lines, including partial progress if interrupted. The smaller charts can use a separate node each if available. Where relevant, use the X118 final failure list to prioritize the heaviest rows. The independent M152 curve_rows job can keep its current checkout for its expensive intervals. For its eight final Replay modules, use the new commit after the interval build. An isolated test of row R0Xi needs the increased maxRecDepth when elaborating the frozen chartPolynomial; its final comparison with the native proposal passes locally.

These scripts also log the version in the running worktree. Return early failures while later intervals run.

## finite_source

For finite_rows, sqrt_plus, and sqrt_minus use **bbdc45e** (the three source trees are identical except the comment explaining maxHeartbeats has moved up one line in prefix proofs, as required by lean/check.py). If already submitted, replace only prefix-proof sources before their expensive row checks. No additional allocation requested. All 1,962 new/changed Lean source files pass the project's forbidden-construct scan at this commit. A real ten-monomial W0p1 W11 transition passed locally with exactly the three allowed axioms.

## explicit_joins

For the M152 and M155 row builds the final block composition must specify the start, both lengths, and the intermediate windows. Otherwise the elaborator unfolds the raw arithmetic to infer the arguments, then can hit its default whnf limit. Both groups of W0p1 W11 passed all individual kernel decisions but failed only on this composition. The new version changes the composition lines of the group and final proof files, leaving every individual reduction, every chart/power proof and all data files intact. Use the new sources for all four row builds, preferably in their existing allocations using their caches. If a build is already making progress, retain that cache. The update only affects generated Proofs/*Replay[0-9].lean and final row Replay files, not prefix proofs. The final lake build should use the new checkout at the exact stated revision. No extra allocation is needed for this update.

## baseline_cache

When X118/full_check5 finishes, please return the exact list of public failures and the unchanged X118 successes with their dependencies. The final X134 whole-project check needs the union of the X118 build, curve_de, and the four X134 row builds. Use missing artifacts or an atomic replacement for local copies; the lane is still running Lean. Prefer a canonical cluster X134 worktree with the merged caches for lean/check.sh. No new computation requested here. If X118 still has significant time to go, the interim module names for the reported deep-recursion failures let the lane work on them now.

## remaining_public

Prepare a canonical X134 cluster checkout using the latest available X118/full_check5 cache and the passing curve_de cache. Build the public targets outside the four active X134 row jobs with `bash ../swarm/X134/cluster/remaining.sh` from lean/. The script omits 59 polynomial targets that are already assigned to those jobs and includes the other public modules, among them M155Alt3, C1 derivatives, tree/closing checks, clearing, FieldU and both M164s. Use 16 cores, 320 GB, 1 h 50, eight Lake workers. Capture early failure names and return successful artifacts. If full_check5 has already passed an unchanged proof, keep that cache. This checkout should receive the four other X134 caches for the final `lean/check.sh`. The local run also covers M164, so that family can be transferred from the workstation if necessary. Please report partial progress and any failures from the four running jobs before their allocation ends.

## whole_project

Run the canonical `lean/check.sh` on **6fcce17** using the union of X118/full_check5, curve_de, curve_rows, finite_rows, sqrt_plus, sqrt_minus and remaining_public artifacts. The new sources after 233ac60 address only the five C1 public derivatives and their isolated dependencies. If remaining_public is still pending, use 6fcce17 directly. If the four earlier jobs have already finished, start the whole check as soon as the available artifacts are in place, retain its complete log and report actual errors while it runs. The full local M164 grids, ten medium/large-modulus resultant grids, five M155 clearings, Dv, FieldU, both De, 18 W0± and C1 row 2 all pass. The four other C1s are also being checked locally. Use the existing canonical allocation if available or 32 cores/360 GB, `LEAN_NUM_THREADS=8 ./check.sh` from lean/. Allow 1 h 40 m. The workstation deadline is 04:53. A successful complete check at this hash remains valid for a final reporting-only commit. If later proof corrections are necessary, preserve caches and run again at the corrected hash. Please return the full cluster failure list and cache of the remaining public rows as soon as available.

## check_source

For `whole_project` use **1c4ff1b**. It removes one redundant direct Batteries import, caught by the project's source scanner; the remaining QS imports already expose List.toChunks. This is the only Lean difference from 6fcce17. All 2,787 changed Lean files now pass the forbidden-source scan. No additional allocation is requested.

## alt3_rows

At **0840ed7**, `LEAN_NUM_THREADS=10 lake build QS.Proofs.M155Alt3FiniteSeries{W11,R0Xi,R1W12,R2W21,R3H04,R4H13,R5H22,R6H31,R7H40}Accept` from lean/ on 12 cores, 96 GB, 1 h. The original Alt3 R3H04 exhausted the workstation's 6 GiB in 37 s. The same prefix replay on two larger charts takes about 15 minutes each on the cluster at 3.4 GB maximum process size. The only Lean changes after 1c4ff1b are this new chart; the four established series jobs and C1 sources are independent. The whole-project job should use **0840ed7** and the resulting cache; building these in its canonical worktree is equally good if it can start now. Please return the logs of the two other finished series allocations (32608365, 32608379) and the X118 interim failures as soon as available.

## last_trees

The 03:17 X118 report identified the remaining R43 R0Xi series and the R43 and Alt3 whole-tree timeouts. At **826f692**, please start a separate build of `QS.Proofs.M155Alt1R43SqrtFiniteTreeAccept QS.Proofs.M155Alt3FiniteTreeAccept` with two workers, 320 GB, 1 h 25 m, using the unchanged X118 tree data cache. The finite budget is scoped to these two proofs. R43 has 166 nodes; Alt3 has 671. Resource use above the original threshold is unmeasured. Return each proof as soon as checked. I am also preparing an independently checkpointed tree route. Avoid cancelling job 32612371; its checked Alt3 stages and other public results are valuable. The final canonical run at **826f692** also adds only the missing R43 R0Xi row on its existing certified prefix table, and fixes a recursion limit while emitting the two large C1 witness tables. If the canonical job encounters those errors, update the same cache to this hash, retain all successful modules, and run ./check.sh again. No rebuild of the four completed series families is needed.

## cache_closure

The 34 curve_rows/finite_rows target closures have 1,243 distinct QS modules. `git diff c054dc4 826f692 --` on **all** those source paths is empty (including both jet Proofs and R1 Data/ReplayInputs). The local stale RJets proof has a 01:47 trace; Lake's `.trace.nobuild` shows mismatches in imported RJets, A, E and Inputs artifacts. This is a mix of caches from different builds. If the original cluster worktrees still exist, copy complete source-verified closures, including inherited old files: `python3 swarm/X134/cluster/cache_manifest.py curve_rows` (or `finite_rows`) supplies `rsync -a --checksum --files-from=<list>` paths relative to `lean/.lake/build/`. Verify the targets up-to-date in the source cache, and prefer an idle destination before replacing files. Rebuilding in the canonical job is also correct. No need to resubmit those successful jobs. The script is available at the following lane commit.

## tree_states

A second route checks each frozen tree transition at an explicit state. The R43 root and all 166 tree joins typecheck separately, as do a real pivot and division. In a separate cluster worktree (e.g. the finished finite_rows checkout with the X118 frozen tree-data cache), use the lane commit carrying `swarm/X134/cluster/tree/tree_replay.py`. From the checkout root run `python3 swarm/X134/cluster/tree/tree_replay.py`, then from lean/ run `LEAN_NUM_THREADS=12 /usr/bin/time -v lake build QS.Proofs.M155Alt1R43SqrtFiniteTreeReplay QS.Proofs.M155Alt3FiniteTreeReplay`. Each target proves the complete frozen `Branch.check Data.<tree>.cert = true` proposition, including every cofactor, state transition and guard. The generated data and proof files are disposable until we promote the faster successful route. A separate 16-core/128 GB allocation for up to one hour is requested if either direct tree job is pending, running, or has failed. If both direct trees already passed, skip this allocation. Keep the canonical checkout and original direct-tree job intact. Return any failing node/module as it appears.

If whole_project is *still queued*, switch its idle checkout to 826f692 before it starts; that lets the same allocation check the known fixes on first pass. The current workstation already has both large M164 grid proofs and C1 rows 2/4/7/8, so those checked caches are available for an idle canonical checkout too. The 671-node tree trial is separate from the Alt3 series already in the canonical build.

## alt3_finish

Use **b79eada** for the canonical retry. It includes the corrected C1 data and increases the elaborator recursion depth for Alt3 accumulator data after the first 160 source terms. The 15 reported errors in job 32612371 are covered. Both direct public trees have passed, so skip `tree_states`. All five local C1 public proofs (3,337 Lake jobs) and R43 R0Xi also pass.

With the 04:53 deadline approaching, please start the nine Alt3 public roots at this hash now, using the existing Alt3 stages from the canonical checkout as available. If the canonical first pass is nearly done, the corrected full `./check.sh` there is sufficient. If that pass will still be running for some time, use an idle separate checkout, e.g. the completed tree worktree, 16 cores/160 GB, 1 h, without modifying the running canonical checkout. From lean/, `LEAN_NUM_THREADS=12 /usr/bin/time -v lake build QS.Proofs.M155Alt3FiniteSeries{W11,R0Xi,R1W12,R2W21,R3H04,R4H13,R5H22,R6H31,R7H40}Accept`. These nine are the only original failed public rows still awaiting final kernel verification; all others were verified by the row jobs or locally. Return intermediate replay failures promptly, merge successful artifacts into the canonical cache, and run the final checker at the corrected revision.

## canonical_now

The 03:56 status shows 3,202 old Lake jobs unfinished at 0840ed7, after 653 more in the preceding eight minutes. It already has 18 failures. Waiting for the old first pass before starting the corrected final pass could exceed 04:53. Please start **b79eada**'s whole-project check as soon as a worker is available. It is now fine to stop the outdated failing allocation, preserve all completed Lake files, then switch its idle checkout to b79eada and re-run `LEAN_NUM_THREADS=12 ./check.sh` (32 cores, 360 GB, 1 h). A separate corrected checkout cloned from the current canonical build also works. The nine Alt3 roots have their own job 32615043. Both direct trees passed; all five C1 rows and R43 R0Xi are verified locally. The four corrected Alt3 tables each passed locally in 7.6–8.0 s. If practical, copy the workstation's successful `{Data,Proofs}/NZeroC1Deriv*`, `Proofs/NZeroC1Row{2,4,5,7,8}Accept`, `{Data,Proofs}/M155Alt1R43SqrtFiniteSeriesR0XiReplay*` and its public wrapper into the idle corrected cache, including accompanying traces and IR. The other successfully compiled public grids (M164 RA/RB and M152/M155 Elim) are available there too. If the old pass is about to finish, the same corrected rerun immediately afterward suffices.

## final_snapshot

No allocation requested. The workstation deadline is **04:53**. Please return the current state of 32616742 and the precise list of Alt3 public proofs already built by about **04:48–04:50**, even if the full checker still has work. Nine independent `lake build --no-build QS.Proofs.M155Alt3FiniteSeries${r}Accept` invocations in the canonical checkout, for `r` in `W11 R0Xi R1W12 R2W21 R3H04 R4H13 R5H22 R6H31 R7H40`, or the successful/failed public module lines from its build log, allow an accurate per-statement result. The full checker and its eventual axiom report remain the completion criterion. Please retain the canonical job and its cache through completion if it extends beyond the lane clock. All nine final comparisons pass locally, and the exact Alt3 W11 proposition also now has an independently structured local kernel proof.
