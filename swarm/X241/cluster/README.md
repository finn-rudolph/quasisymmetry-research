# Pressure lane X241

## third

Use X241 commit `98c73e7`, in a pressure Lean checkout with the pinned
toolchain and Mathlib cache. Please run this incremental build from
the repository root. The targets are independent of later edits.

```bash
mkdir -p ../out/X241/third
cd lean-pressure
LEAN_NUM_THREADS=2 lake build QS.Lib.ClockEndBalanceStationaryLarge > ../../out/X241/third/build.log 2>&1
```

Request two cores, 32 GiB and 60 minutes, preemptible. The only needed
output is the stripped build log including the exit status and peak
memory. Success verifies two kernel reductions on the packed N row.
A false check needs a change to the algebra. A resource failure needs
a larger run or a different proof. The general estimates and smaller
rows are being checked on the workstation. An earlier serial check
including the growth identity took 36 minutes in a workstation stall,
and an overlapping build was killed. I have kept the large checks
separate as the brief asks.
