# X310 targeted pressure checks for ORCH

Please use separate private copies of the X270/clock 33517375 attempt 2
cache and let Lake check freshness. Preserve the verified inputs and cache.
Only the pressure package at the specified pin is required. Each Bash block
starts at the repository root in the private copy and uses the same target
and root arrays as the ORCH pressure driver. Run the common final block after
each request. Use the existing driver for the timing and axiom checks.

## section

**X310/section** at `5b52491ad69c1e6d41f1ff24d560f663c055c4d4`.
Request 2 cores, 256 GiB, 03:00:00 on mit_preemptable. Same four
targets and six roots as X238/joint 33299413. Compare the time of
HorizonSectionCheck itself, recording its dependencies separately.

```bash
set -euo pipefail
cd lean-pressure
export LEAN_NUM_THREADS=1
targets=(QS.Lib.HorizonSectionCheck QS.Lib.HorizonSectionApply
         QS.Lib.IndependentClockDimensionLocus QS.Proofs.IndependentClockDimension)
roots=(QS.IndependentClock.Horizon.Fiber.{Test.verified,linear_section,quadratic_sections}
       QS.IndependentClock.Horizon.{h1_section,exclude} QS.IndependentClockDimension.proof)
```

## clock

**X310/clock** at `20d437549e99d8e48903b6e8ff9fa8c3d939e69a`.
Request 2 cores, 256 GiB, 10:00:00 on mit_preemptable. Compare the
X291/balanced divergent calculation and both X290 checks, then the
X270/clock applications. Keep the individual calculation logs separate.
The first 18 roots cover those checks and applications. The last six
inspect the two changed arguments and other uses of the same powers.

```bash
set -euo pipefail
cd lean-pressure
export LEAN_NUM_THREADS=1
lake build QS.Lib.ClockUnitPlaceChecks
lake build QS.Lib.ClockUnitPlaceLiftChecks
lake build QS.Lib.ClockOrdinaryPoleDivergentCheck
lake build QS.Proofs.ClockCurveExclusionLocal
lake build QS.Proofs.ClockCurveExclusionFilters
targets=(QS.Lib.ClockUnitPlaceChecks QS.Lib.ClockUnitPlaceLiftChecks
         QS.Lib.ClockOrdinaryPoleDivergentCheck
         QS.Proofs.ClockCurveExclusionLocal QS.Proofs.ClockCurveExclusionFilters
         QS.Proofs.ClockCurveExclusion QS.Proofs.ClockCurveExclusion_witness
         QS.Lib.ClockUnitPlaceSlow QS.Lib.ClockOrdinaryPoleProbe
         QS.Lib.ClockOrdinaryPoleIndicialCheck QS.Lib.ClockOrdinaryPoleIntegerCheck)
roots=(QS.ClockCurve.Curve.UnitPlace.{Face.checks,Lift.checks}
       QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.{frac_verified,verified}
       QS.ClockCurve.Curve.{finite_zero,first_zero,finite_unit,first_unit,ordinary_table,ordinary_partner}
       QS.ClockCurve.Curve.{Half.filter,Matched.filter,Half.exclude,Matched.exclude,Full.exclude,exclude}
       QS.ClockCurveExclusion.proof QS.ClockCurveExclusion_witness.proof
       QS.ClockCurve.Curve.UnitPlace.Sample.mid_false
       QS.ClockCurve.Curve.OrdinaryPole.Series.Probe.Has.pow
       QS.ClockCurve.Curve.OrdinaryPole.Series.{Indicial,Integral}.{fast_verified,linear_verified})
```

## Common final block

```bash
lake build "${targets[@]}"
mkdir -p scratch
{
  echo module
  printf 'import %s\n' "${targets[@]}"
  printf '#print axioms %s\n' "${roots[@]}"
} >scratch/TargetAxioms.lean
lake lean scratch/TargetAxioms.lean | tee scratch/X310-axioms.log
for root in "${roots[@]}"; do grep -Fq "'$root'" scratch/X310-axioms.log; done
if grep -Fq 'sorryAx' scratch/X310-axioms.log; then exit 1; fi
```

Return stripped build and axiom logs, per-module Lake times, elapsed and
CPU times, largest process RSS and batch MaxRSS under the usual X310 job
paths. Passing requires exit 0 and only the permitted standard axioms on
every root. A false kernel test or failed application needs diagnosis
before taking that change. A timeout or memory stop leaves it unverified.
Keep the earlier verified version available in all cases.
