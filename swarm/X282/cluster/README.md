# X282 cluster request

## direct

At b5cfcce run the direct joint check of the two spin charts.
Use the cached pressure build, 2 cores, one Lean thread, 128 GiB, 2 hours.
This uses the merged X257 row42 and the existing pilot rows, entirely in
Lean. Neither the full disk identifications nor the local proofs are
required by the check. The code and comparison modules built locally.
The kernel check uses all 7811 terms and ten differential multipliers.
X266's related full jet comparison used about 52 GB.

From the repository root

```sh
cd lean-pressure
export LEAN_NUM_THREADS=1
lake build QS.Lib.ClockLeadingMatchCheck
mkdir -p scratch
printf '%s\n' 'module' 'import QS.Lib.ClockLeadingMatchCheck' '#print axioms QS.ClockCurve.Curve.LeadingMatch.verified' > scratch/TargetAxioms.lean
lake lean scratch/TargetAxioms.lean
```

Return logs and all three ClockLeadingMatch modules' cache files to
the worktree. Expected build success and standard axioms only.
If the check is false I will diagnose the guard or coefficient.
A resource stop is inconclusive.
