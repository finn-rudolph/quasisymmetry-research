# X266 / jets

ORCH job 33313899 verified D1–D3 together at
`d30680118734ad7ed9b15bf454e24e55380d91ae`. This includes the documented
`ClockDiskInputWeightFour` from X257 at e8579f3. The submitted target has
no dependence on the quartic identification proofs. The application uses
them in `ClockDivergentRows`.

The target driver at 27814b68f used the cached pressure build from 33302522.
Slurm allocated 2 cores and 192 GiB for 3 hours. The X266 case in
`swarm/ORCH/cluster/pressure_targets.sh` selects one Lean thread. From
`lean-pressure/`, the commands are

```sh
export LEAN_NUM_THREADS=1
lake build QS.Lib.ClockDivergentCheck
mkdir -p scratch
printf '%s\n' 'module' 'import QS.Lib.ClockDivergentCheck' '#print axioms QS.ClockCurve.Curve.Divergent.tests' > scratch/TargetAxioms.lean
lake lean scratch/TargetAxioms.lean
```

[Selected output](../verification.txt) records the successful build, time,
peak process RSS and axiom query. Slurm recorded 52,008,700 KiB for the
batch step. ORCH returned all five modules to the worktree and Lake checked
the cache. Keep the main branch’s R24 JOBS register and cluster log at
integration.
