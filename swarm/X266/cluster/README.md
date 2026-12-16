# X266 / jets

ORCH submitted 33313899 at `d30680118734ad7ed9b15bf454e24e55380d91ae`, using cached pressure dependencies, one Lean thread, 2 cores, 192 GiB, 3h. This updates the original request at ff848ea with the heartbeat comment in X257’s ClockDiskInputWeightFour from e8579f3. The closure uses the quartic source files through WeightFour and does not require the C42 identification checks.

From lean-pressure/

```sh
LEAN_NUM_THREADS=1 lake build QS.Lib.ClockDivergentCheck
printf '%s\n' 'module' 'import QS.Lib.ClockDivergentCheck' '#print axioms QS.ClockCurve.Curve.Divergent.tests' | lake env lean --stdin
```

Expected successful test of D1–D3 as one kernel check on existing tables. The lemma uses no imported facts with admissions. Please retain and install matching artifacts in the X266 worktree on success. Report Lean diagnostics or resource failure on an unsuccessful run. The use of all raw monomials through third order likely exceeds the workstation allocation. No new generated data.
