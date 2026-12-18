# X262 targeted checks

## inputs

Pin `7d028565e76e58167e1f817fc90fe2a994ab2f05` on X262. Use the usual private
pressure cache, eight threads, 128 GiB, two hours preemptible. A cache with
X218's PlaceProjection dependencies is useful. Let Lake check freshness.
All eleven PressureQuarticKey sources checked by the cluster driver, the
toolchain, manifest and Lake configuration match `4adc7b5`. The old data files
are still available for comparison on the testing pin. No target imports them.

Run from the root of the prepared private checkout. The build and axiom checks
fit the standard pressure targets driver. Include the replays after the build.

```bash
set -euo pipefail
cd lean-pressure
export LEAN_NUM_THREADS=8
targets=(QS.Lib.PressureInputIdentification QS.Proofs.PlaceProjectionQuartic
         QS.Lib.ClockCurveExclusionFourth QS.Lib.IndependentClockExclusionRows
         QS.Tests.PressureInputControls QS.Tests.PressureQuarticControls
         QS.Tests.PressureQuarticKeyControls QS.Tests.PressureRowModelControls
         QS.Tests.RowLiftControls QS.Tests.RowLiftLaurentControls)
roots=(QS.PressureQuartic.c43_of_keys QS.PressureQuartic.c43_identified_keys
       QS.PressureInput.c43_input QS.PressureInput.inputIdentification
       QS.PressureInput.physical_reduced_identified QS.PressurePlace.Quartic.c43_identity
       QS.RowLift.row_C_model QS.RowLift.row_M_model QS.RowLift.row_N_model
       QS.ClockCurve.Curve.four_rows QS.ClockExclusion.Data.four_rows)
mkdir -p scratch
/usr/bin/time -v lake build "${targets[@]}"
{
  echo module
  printf 'import %s\n' "${targets[@]}"
  printf '#print axioms %s\n' "${roots[@]}"
} > scratch/X262Axioms.lean
lake lean scratch/X262Axioms.lean | tee scratch/X262Axioms.log
for root in "${roots[@]}"; do grep -Fq "'$root'" scratch/X262Axioms.log; done
if grep -q sorryAx scratch/X262Axioms.log; then exit 1; fi
export LEAN_NUM_THREADS=1
for f in cert/M213/*.lean cert/M220/*.lean; do
  echo "Replay $f"
  /usr/bin/time -v lake env lean "$f"
done
```

Return stripped build and replay results, axiom lists, elapsed time, total CPU
and peak RSS. Expect every exit zero, and only propext, Classical.choice and
Quot.sound or subsets. A failed replay would block removal of the old inputs.
Return the complete first error and retain the cache for a targeted correction
if needed. No whole-project audit or comparator.

Small local checks passed for `lake lean cert/M220/Axioms.lean` before the change,
the new A and B files and the two definitional concatenations on a small import,
and the separately generated guarded N block experiment for length 1024.
