# X270 / bounded

**Completed** in job 33346558 at `dd02ce8`. See the [result](../result.md)
for the applications. The common C1–C4 test runs directly on six disk
tables using X257's WeightFour and WeightFive from e8579f3 and X266's
jet helpers. The check is independent of the verification of the quintic
recurrence. The original cached build recipe from `lean-pressure/` follows.

```sh
export LEAN_NUM_THREADS=1
lake build QS.Lib.ClockBoundedCheck
mkdir -p scratch
printf '%s\n' 'module' 'import QS.Lib.ClockBoundedCheck' '#print axioms QS.ClockCurve.Curve.Bounded.width' '#print axioms QS.ClockCurve.Curve.Bounded.tests' > scratch/TargetAxioms.lean
lake lean scratch/TargetAxioms.lean
```

Only standard axioms occurred. Slurm reserved 2 cores and 512 GiB for up
to 16 h. The job took 1 h 06 min 46 s, with a reported batch peak of
127 GB. The build took 3889.10 s wall, 3161.14 s user and 301.01 s system.
Its largest process reached 117446284 KiB RSS. All four comparisons
share the C₅₂ and C₅₄ projections. No table of solved Taylor coefficients
is needed.
