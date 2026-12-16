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

## waves

Use X241 commit `e373088` or a descendant. The same Lean setup as
`third` applies. This request covers two further reductions on the same
N polynomial. All inputs come from existing data under QS/Data.
There are no new data generators. From the repository root run

```bash
mkdir -p ../out/X241/waves
cd lean-pressure
LEAN_NUM_THREADS=1 lake build QS.Lib.ClockEndBalanceFullLarge QS.Lib.ClockEndBalanceCoupledLarge > ../../out/X241/waves/build.log 2>&1
```

Request two cores, 100 GiB and 90 minutes, preemptible. Return the
stripped build log, exit status and peak memory. The small analogues
ClockEndBalanceFullTest and ClockEndBalanceCoupledCode passed on the
workstation. Full.leadingN checks that the only term remaining at the
half-power in N is 216 times the degree-three index-three cosine.
Rates.Coupled.verified checks the two weights of the N remainder and
the specialization of N minus the M multiple after the Q profile
pivot. Success verifies these equalities. A false test needs inspection
of the packed reduction and a resource failure needs a larger run.
Both applications already compile with the two Boolean hypotheses.

## even

Use X241 commit `951d220` or a descendant. This is one additional
kernel reduction on the same packed N data as `waves`. Its two smaller
analogues in ClockEndBalanceInnerTest passed locally. Run from the
repository root using the same Lean setup as the earlier requests.

```bash
mkdir -p ../out/X241/even
cd lean-pressure
LEAN_NUM_THREADS=1 lake build QS.Lib.ClockEndBalanceInnerLarge > ../../out/X241/even/build.log 2>&1
```

Request two cores, 100 GiB and 90 minutes, preemptible. Return the
stripped log, exit status and peak memory. The expected result is that
Rates.Band.leadingN verifies the coefficient 78 i n³ times the spin
square after the first variations of the two smaller rows were imposed.
A false check needs inspection of the signed packed identity. A resource
failure calls for a larger run.

## reverse

Use X241 commit `0ab2a7f` or a descendant with the same environment.
One last check using the existing packed N row avoids a whole new Q4
input. ClockEndBalanceReverse and its application have built locally.

```bash
mkdir -p ../out/X241/reverse
cd lean-pressure
LEAN_NUM_THREADS=1 lake build QS.Lib.ClockEndBalanceReverseLarge > ../../out/X241/reverse/build.log 2>&1
```

Request two cores, 100 GiB and 90 minutes, preemptible. Return the
stripped log, exit status and peak memory. Success verifies the
negative-tilt combination N+12in M. The expected equation, in units
of i n³, is −96(2r+1)(r+1)² + 444a − 72l + 216m = 0. If the
check is false inspect the packed reduction. Resource failure needs
a larger run.

## third2

Targeted rerun of third, X241 revision `dd89b11`. Failed job 33138838
had a packing issue at Stationary.third_leading. It missed i² = −1 on
the right. The exact residual was 497664 n³ c₂₁ (1+i²). The new test
normalizes both sides. No mathematical change. No effect on waves,
reverse or even. Same setup and stripped log as third.

```bash
mkdir -p ../out/X241/third2
cd lean-pressure
LEAN_NUM_THREADS=2 lake build QS.Lib.ClockEndBalanceStationaryLarge > ../../out/X241/third2/build.log 2>&1
```

Request two cores, 32 GiB and 60 minutes, preemptible. Return exit
status, peak memory and stripped log. Success verifies third_growth and
the revised third_leading. A failure needs inspection of the diagnostic.

## local

Final combined cached check at X241 revision `bff4d6b`. Please
reuse a pressure project cache including any of third2, waves,
reverse or even if available. This check necessarily imports all
five Large modules. Use four cores, 120 GiB and 90 minutes,
preemptible. The workstation cannot handle a reduction of the
packed N. If even has failed with a mathematical error, hold this
request and alert X241 instead.

```bash
set -e
mkdir -p ../out/X241/local
cd lean-pressure
export LEAN_NUM_THREADS=2
lake build QS.Proofs.ClockCurveExclusionLocal > ../../out/X241/local/build.log 2>&1
cat > ../../out/X241/local/check.lean <<'LEAN'
import QS.Proofs.ClockCurveExclusionLocal
open QS.ClockCurve.Curve
#print axioms EndPlace.three_fifths
#print axioms EndPlace.bounded_parameters
#print axioms EndPlace.divergent_rates
#print axioms EndPlace.local_type
#print axioms EndPlace.Y_over_k
#print axioms Rates.Coupled.Data.opposite
#print axioms Rates.Band.leadingN
#print axioms IntegerJet.Ready.riccati
LEAN
lake env lean ../../out/X241/local/check.lean > ../../out/X241/local/axioms.log 2>&1
```

Expected sorryAx in bounded_parameters, divergent_rates and local_type
only, from the nine named raw disk tests listed in certificates.md.
Expect only propext, Classical.choice and Quot.sound in the other five.
Please return stripped logs, status and accounting. A failure needs
diagnosis and a targeted rerun. No check.sh or comparator.
