# X270 / bounded

At `dd02ce8` please build the common C1–C4 test directly on the six disk
tables, then report both axiom lines and return the artifacts. This requires
the verified X257 WeightFour and WeightFive rows from e8579f3 and the X266
jet helpers. It is independent of X257/fiveClean. Use the existing cached
pressure build with those modules, then from lean-pressure/

```sh
export LEAN_NUM_THREADS=1
lake build QS.Lib.ClockBoundedCheck
mkdir -p scratch
printf '%s\n' 'module' 'import QS.Lib.ClockBoundedCheck' '#print axioms QS.ClockCurve.Curve.Bounded.width' '#print axioms QS.ClockCurve.Curve.Bounded.tests' > scratch/TargetAxioms.lean
lake lean scratch/TargetAxioms.lean
```

Expect only the three standard axioms. Request 2 cores, 512 GiB, 16 h.
X266/jets (33313899) took 52 GB for a smaller set of rows at one higher
order. Here C₅₂ and C₅₄ have about 118k terms combined. All comparisons
share these projections. No tables of solved Taylor coefficients are needed.
