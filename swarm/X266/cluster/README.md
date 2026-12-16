# X266 / jets

Request the first direct test at `ff848ea9d8af12400ec019b16357524b4d818e28`, using cached pressure dependencies, one Lean thread, 2 cores, 192 GiB, 3h. The closure uses X257’s ClockDiskInputWeightFour from f5d2d3a and only the quartic source files through WeightFour, no C42 identification checks. Please use the exact f5d2d3a weight source for a matching cache if feasible.

From lean-pressure/

```sh
LEAN_NUM_THREADS=1 lake build QS.Lib.ClockDivergentCheck
printf '%s\n' 'module' 'import QS.Lib.ClockDivergentCheck' '#print axioms QS.ClockCurve.Curve.Divergent.tests' | lake env lean --stdin
```

Expected successful test of D1–D3 as one kernel check on existing tables. The lemma uses no imported facts with admissions. Please retain and install matching artifacts in the X266 worktree on success. Report Lean diagnostics or resource failure on an unsuccessful run. The use of all raw monomials through third order likely exceeds the workstation allocation. No new generated data.
