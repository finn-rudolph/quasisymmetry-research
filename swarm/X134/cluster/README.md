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
