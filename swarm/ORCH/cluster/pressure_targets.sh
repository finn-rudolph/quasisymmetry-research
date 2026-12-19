#!/usr/bin/env bash
# Run by pressure_merged.sh in a private copy of the pressure package.
# Each source archive contains the lane inputs from its own pinned revision.
set -euo pipefail
lane=$1
revision=$2
out=$3
build_targets() {
  local log="$out/$1.log"
  echo "Building $*"
  /usr/bin/time -f 'wall %e s, user %U s, system %S s, largest process RSS %M KiB' \
    lake build "$@" >"$log" 2>&1 || { tail -60 "$log"; return 1; }
  tail -2 "$log"
}
case "$lane:${revision:0:7}" in
  X214:1b83231)
    targets=(QS.Proofs.IndependentClockExclusionPulse)
    roots=(QS.ClockExclusion.Series.Pulse.verified) ;;
  X219:7013569)
    export LEAN_NUM_THREADS=1
    failed=0
    for suffix in SlowH Highplus Highminus QuarticCheck; do
      name=PlaceZeroSigned$suffix
      cp "../swarm/X219/cluster/$name.lean" "QS/Proofs/$name.lean"
      build_targets "QS.Proofs.$name" || failed=1
    done
    if ((failed)); then exit 3; fi
    targets=(QS.Proofs.ParticularPlaceZero)
    roots=(QS.PressurePlace.Orbit.{zero_slow,zero_one_sided}) ;;
  X224:4e7bd58)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgFastRowsModel)
    roots=(QS.ParticularAlg.Fast.Rows.Code.{model,ric}) ;;
  X224:6ea831e)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgFastRowsFirst)
    roots=(QS.ParticularAlg.Fast.Rows.Code.Low.{check_one,first}) ;;
  X225:5483043)
    export LEAN_NUM_THREADS=1
    (cd .. && sha256sum --check --quiet swarm/X225/generated.txt)
    build_targets QS.Proofs.QuarticRigidityHalfSplitOUTULData0
    targets=(QS.Proofs.QuarticRigidity)
    roots=(QS.Quartic.Ellipse.Half.{pu23_check,pv32_check,transferRemainder}) ;;
  X227:be732a7|X227:15b9395)
    build_targets QS.Proofs.TransverseEndFastGlobal QS.Proofs.TransverseEndForceLast
    targets=(QS.Proofs.TransverseInvTests)
    roots=(QS.RankTransverse.V.Path.{zero_bounds,bounded_decay,fast_test,linear_test,lift_test}) ;;
  X241:bff4d6b)
    export LEAN_NUM_THREADS=2
    targets=(QS.Proofs.ClockCurveExclusionLocal)
    roots=(QS.ClockCurve.Curve.EndPlace.{three_fifths,Y_over_k}
           QS.ClockCurve.Curve.Rates.{Coupled.Data.opposite,Band.leadingN}
           QS.ClockCurve.Curve.IntegerJet.Ready.riccati)
    # The writer identified nine open disk tests. Report their three users separately.
    partial_roots=(QS.ClockCurve.Curve.EndPlace.{bounded_parameters,divergent_rates,local_type}) ;;
  X241:98c73e7|X241:dd89b11)
    targets=(QS.Lib.ClockEndBalanceStationaryLarge)
    roots=(QS.ClockCurve.Curve.Rates.Stationary.{third_growth,third_leading}) ;;
  X241:e373088)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockEndBalanceFullLarge QS.Lib.ClockEndBalanceCoupledLarge)
    roots=(QS.ClockCurve.Curve.Full.leadingN QS.ClockCurve.Curve.Rates.Coupled.verified) ;;
  X241:951d220)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockEndBalanceInnerLarge)
    roots=(QS.ClockCurve.Curve.Rates.Band.leadingN) ;;
  X241:0ab2a7f)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockEndBalanceReverseLarge)
    roots=(QS.ClockCurve.Curve.Rates.Stationary.Reverse.verified) ;;
  X224:2af57c8)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgFastRowsFirst)
    roots=(QS.ParticularAlg.Fast.Rows.Code.Low.residual_checks) ;;
  X214:686cd7b)
    targets=(QS.Proofs.IndependentClockExclusion QS.Proofs.IndependentClockExclusionGrowing
             QS.Proofs.IndependentClockExclusionFastChecks QS.Proofs.IndependentClockExclusionPulse)
    roots=(QS.ClockExclusion.Series.{Pulse.verified,moving}
           QS.ClockExclusion.Site.{fast_jet,Ordinary.impossible}) ;;
  X224:1743ccd)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgFastRowsScalarChecks)
    roots=(QS.ParticularAlg.Fast.Rows.Code.Low.scalarChecks) ;;
  X238:2fb66ca)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.HorizonSectionCheck)
    roots=(QS.IndependentClock.Horizon.Fiber.{Test.verified,residual_zero,system}) ;;
  X224:7dd09f0)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgFastRowsFirst QS.Proofs.AlgFastRowsScalarChecks
             QS.Proofs.AlgFastRowsFinish QS.Proofs.ParticularAlgSurface
             QS.Proofs.ParticularAlgPositive QS.Proofs.ParticularAlgebraicity)
    roots=(QS.ParticularAlg.Fast.Rows.Code.Low.{residual_checks,scalarChecks}
           QS.ParticularAlg.Fast.Rows.{Bridge.projections,third,exclusion}) ;;
  X243:ead2967)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockCurveBranchTest QS.Lib.ClockCurveBranchLate QS.Lib.ClockCurveBranchShort)
    roots=(QS.ClockCurve.Curve.Branch.Check.{vq,vc,vm,vn,P,halfM,halfN,rQ,rC,midQ,midC,halfQ,halfC}) ;;
  X227:9122517)
    build_targets QS.Proofs.TransverseEndFastGlobal QS.Proofs.TransverseEndForceLast
    targets=(QS.Proofs.TransverseInvTests)
    roots=(QS.RankTransverse.V.Path.{zero_bounds,bounded_decay,fast_test,linear_test,lift_test}) ;;
  X228:4ab8ae0)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.PlaceAffineChecks QS.Proofs.ParticularPlaceTilts
             QS.Proofs.ParticularPlaces QS.Tests.ParticularInterfaces)
    roots=(QS.PressurePlace.Affine.{Double,Linear}.exclude
           QS.PressurePlace.Orbit.{double_test,linear_test}) ;;
  X256:54e6a2b)
    build_targets QS.Proofs.TransverseEndFastGlobal QS.Proofs.TransverseEndForceLast
    targets=(QS.Proofs.TransverseInvTests QS.Proofs.TransverseInvPath)
    roots=(QS.RankTransverse.V.Path.{zero_bounds,bounded_decay,fast_test,linear_test,lift_test,polar_rows}) ;;
  X220:a5d969a)
    targets=(QS.Proofs.PlaceSpinLiftSevenCheck QS.Proofs.PlaceSpinLiftDropVerify)
    roots=(QS.PressurePlace.LiftJet.Spin.{clearX_ok,Legal.seven_ok,band_degree,seven_test}
           QS.PressurePlace.LiftJet.Spin.Drop.{admissible,checked}) ;;
  X257:045294c)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.ClockDiskInput)
    roots=(QS.PressurePlace.Quartic.{c42_identity,before_full}) ;;
  X238:eb1cfa2)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.HorizonSectionCheck QS.Lib.HorizonSectionApply
             QS.Lib.IndependentClockDimensionLocus QS.Proofs.IndependentClockDimension)
    roots=(QS.IndependentClock.Horizon.Fiber.{Test.verified,linear_section,quadratic_sections}
           QS.IndependentClock.Horizon.{h1_section,exclude}) ;;
  X257:ed68689)
    # Reuse the C42 checks separately when linking both to the two applications.
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockDiskInputQ4Compare QS.Lib.ClockDiskInputSupport
             QS.Lib.ClockDiskInputQ4Curve)
    roots=(QS.PressurePlace.Quartic.{checked_q4,checked_support,q4_of_checks}
           QS.ClockCurve.Curve.q4_input_of_checks) ;;
  X229:aa240cb)
    targets=(QS.Proofs.PlaceMixtureCrossElim)
    roots=(QS.PressurePlace.LiftJet.Cross.{fifth_zero,half_zero}) ;;
  X219:6a56203)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.PlaceZeroSignedQuarticCheck)
    roots=(QS.PressurePlace.SignedZero.Quartic.exceptional_check) ;;
  X257:9e8082f)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockDiskInputFiveCompare QS.Lib.ClockDiskInputFiveCurve)
    roots=(QS.PressurePlace.Quintic.{checked_five,five_of_checks}
           QS.ClockCurve.Curve.five_input_of_checks) ;;
  X220:2f3a7d5)
    targets=(QS.Proofs.PlaceSpinLiftSeven)
    roots=(QS.PressurePlace.LiftJet.Spin.{clearX_ok,Legal.seven_ok,band_degree,seven_test}
           QS.PressurePlace.LiftJet.Spin.Drop.{admissible,checked}
           QS.PressurePlace.LiftJet.Spin.{Data.exclude,no_seven}) ;;
  X257:41c4515)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockDiskInputWeightFive)
    roots=(QS.PressurePlace.DiskWeight.{check52,check54}) ;;
  X221:70e643a)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.PlaceTiltLiftBothLast)
    roots=(QS.PressurePlace.LiftJet.Line.Both.{third_m,third_n,fourth_m,fifth_m}) ;;
  X246:48790e5)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockRationalProjectionWindowChecks)
    roots=(QS.ClockCurve.Rational.Projection.{windowQ,windowC,windowM}) ;;
  X245:e992fa0|X245:94d8a1a)
    export LEAN_NUM_THREADS=1
    case ${harmonic_check:-} in
      four)
        targets=(QS.Data.ClockHarmonic{Half,Matched}Four)
        roots=(QS.ClockCurve.Curve.Harmonic.{Half,Matched}.{checkC42,checkC43,checkQ4}) ;;
      five)
        targets=(QS.Data.ClockHarmonic{Half,Matched}Five)
        roots=(QS.ClockCurve.Curve.Harmonic.Half.checkC52
               QS.ClockCurve.Curve.Harmonic.Matched.{checkC52,checkC54}) ;;
      q5)
        targets=(QS.Data.ClockHarmonicMatchedLast)
        roots=(QS.ClockCurve.Curve.Harmonic.Matched.checkQ5) ;;
      *) exit 2 ;;
    esac ;;
  X246:b83f103)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.ClockCurveExclusionElimination)
    roots=(QS.ClockCurve.Rational.{complex_elimination,real_elimination}) ;;
  X254:96d32c2|X254:6e5a610)
    if [[ ${quartic_trial:-} == cubic && ${revision:0:7} == 6e5a610 ]]; then
      mkdir -p scratch
      (cd .. && python3 swarm/X254/gen/cubic.py)
      export LEAN_NUM_THREADS=2
      build_targets QS.Proofs.QuarticRigidityZero
      /usr/bin/time -v lake lean scratch/Cubic.lean >"$out/cubic.log" 2>&1 || { tail -50 "$out/cubic.log"; exit 1; }
      tail -30 "$out/cubic.log"
      for key in jc32 bq3 zq3; do
        grep -F "QS.Quartic.Trial.${key}_direct' depends on axioms:" "$out/cubic.log"
      done
      if grep -Fq 'sorryAx' "$out/cubic.log"; then exit 1; fi
      echo "X254 cubic direct checks passed."
      exit 0
    fi
    case ${quartic_trial:-} in
      four) trials=(zero four bound) ;;
      half|full) trials=("$quartic_trial") ;;
      *) exit 2 ;;
    esac
    for trial in "${trials[@]}"; do
      log="$out/$trial.log"
      bash ../swarm/X254/trial.sh "$trial" >"$log" 2>&1 || { tail -50 "$log"; exit 1; }
      head -5 "$log"
      tail -12 "$log"
      grep -Fxq "PASS $trial" "$log"
    done
    echo "X254 direct trials $quartic_trial passed."
    exit 0 ;;
  X245:28346e7)
    export LEAN_NUM_THREADS=1
    targets=(QS.Data.ClockHarmonicMatchedLast)
    roots=(QS.ClockCurve.Curve.Harmonic.Matched.checkQ5) ;;
  X257:c684289)
    export LEAN_NUM_THREADS=1
    mkdir -p scratch
    build_targets QS.Lib.ClockDiskInputWeightFive QS.Lib.ClockDiskInputFiveCurve
    checks=(QS.PressurePlace.DiskWeight.{check52,check54}
            QS.PressurePlace.Quintic.five_of_checks QS.ClockCurve.Curve.five_input_of_checks)
    {
      echo module
      echo 'import QS.Lib.ClockDiskInputWeightFive'
      echo 'import QS.Lib.ClockDiskInputFiveCurve'
      printf '#print axioms %s\n' "${checks[@]}"
    } > scratch/WeightAxioms.lean
    lake lean scratch/WeightAxioms.lean | tee "$out/weights.log"
    if grep -Fq 'sorryAx' "$out/weights.log"; then exit 1; fi
    for root in "${checks[@]}"; do grep -Fq "'$root'" "$out/weights.log"; done
    targets=(QS.Lib.ClockDiskInputFiveCompare)
    roots=(QS.PressurePlace.Quintic.checked_five) ;;
  X238:0604631)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.HorizonSectionCheck QS.Lib.HorizonSectionApply
             QS.Lib.IndependentClockDimensionLocus QS.Proofs.IndependentClockDimension)
    roots=(QS.IndependentClock.Horizon.Fiber.{Test.verified,linear_section,quadratic_sections}
           QS.IndependentClock.Horizon.{h1_section,exclude} QS.IndependentClockDimension.proof) ;;
  X262:7d02856)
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
    build_targets "${targets[@]}"
    {
      echo module
      printf 'import %s\n' "${targets[@]}"
      printf '#print axioms %s\n' "${roots[@]}"
    } > scratch/X262Axioms.lean
    lake lean scratch/X262Axioms.lean | tee "$out/axioms.log"
    for root in "${roots[@]}"; do grep -Fq "'$root'" "$out/axioms.log"; done
    if grep -q sorryAx "$out/axioms.log"; then exit 1; fi
    export LEAN_NUM_THREADS=1
    for f in cert/M213/*.lean cert/M220/*.lean; do
      echo "Replay $f"
      /usr/bin/time -f 'wall %e s, user %U s, system %S s, largest process RSS %M KiB' lake env lean "$f"
    done
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X229:237de8c)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.PlaceMixtureJCheck)
    roots=(QS.PressurePlace.LiftJet.Spin.Pull.Branch.{qSlow,qMain,qExc,detMain,detExc}) ;;
  X261:2e3e3c4)
    export LEAN_NUM_THREADS=8
    targets=(QS.Data.TransverseInvN)
    roots=(QS.RankTransverse.V.Flow.{val_R43,identity_N}) ;;
  X229:b8fffbf)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.PlaceMixtureHalfCheck)
    roots=(QS.PressurePlace.Pole.HalfSeries.Partner.{fast_ok,left_ok,right_ok}) ;;
  X229:ea5c99e)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.PlaceMixtureLineCheck)
    roots=(QS.PressurePlace.LiftJet.Line.Mix.Slope.{left_ok,right_ok}) ;;
  X261:47b25b0)
    export LEAN_NUM_THREADS=16
    bash ../swarm/X261/cluster/targets.sh "$out"
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X264:8061b6d)
    targets=(QS.Proofs.QuarticExampleRows)
    roots=(QS.QuarticExample.{rows,inverse}) ;;
  X228:e041098)
    cached="$HOME/orcd/scratch/orch/in/ORCH-$lane-$revision-tilt"
    printf '%s  %s\n' 7c886b22578dff4e539c44c7d76615ba1f8be9f3b94b4eb04776bbf28dd0ba5b "$cached.hashes" 5dfc22b67e770f9750a8bfa4eed843b45e54894b2289a91da394d8ac772d3073 "$cached.tgz" | sha256sum -c --quiet -
    sha256sum -c --quiet "$cached.hashes"
    tar -xzf "$cached.tgz" -C .lake/build
    targets=(QS.Proofs.PlaceTiltLiftBothLast)
    roots=(QS.PressurePlace.LiftJet.Line.Both.{third_m,third_n,fourth_m,fifth_m}) ;;
  X228:ecb1c70)
    targets=(QS.Proofs.ParticularPlaceZero QS.Proofs.PlaceTiltLiftBothLast
             QS.Proofs.ParticularPlaceOptions)
    roots=(QS.PressurePlace.Orbit.{zero_slow,zero_one_sided,linear_coeff,tilt_both}
           QS.PressurePlace.LiftJet.Line.Both.{third_m,third_n,fourth_m,fifth_m}) ;;
  X257:e8579f3)
    targets=(QS.Lib.ClockDiskInputWeightFour QS.Lib.ClockDiskInputWeightFive)
    roots=(QS.PressurePlace.DiskWeight.{check42,check43,checkQ4,check52,check54}) ;;
  X266:d306801)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockDivergentCheck)
    roots=(QS.ClockCurve.Curve.Divergent.tests) ;;
  X220:9db3ddc)
    targets=(QS.Proofs.PlaceSpinLiftSeven QS.Proofs.ParticularPlaceFast)
    roots=(QS.PressurePlace.LiftJet.Spin.{Drop.checked,Data.exclude,no_seven}
           QS.PressurePlace.Orbit.{fast_coeff,spin_fine,speed_pole,fast_lift,spin_pole}) ;;
  X229:5c68d40)
    targets=(QS.Proofs.ParticularPlacePole QS.Proofs.PlaceMixtureJEnd QS.Proofs.ParticularPlaces)
    roots=(QS.PressurePlace.Orbit.{spin_lift,spin_test,half_residual,finite_mixture,finite_data}
           QS.PressurePlace.LiftJet.Spin.{at_end,Pull.final_test}
           QS.ParticularPlaces.proof) ;;
  X263:3aab0e3)
    export LEAN_NUM_THREADS=4
    targets=(QS.Data.RankMixedQuartic)
    roots=(QS.RankMixed.Four.{eqR42,eqR43}) ;;
  X273:1ab9c7a)
    export LEAN_NUM_THREADS=1
    build_targets QS.Lib.ClockProfileApplication
    targets=(QS.Proofs.ClockProfileDirect)
    roots=(QS.ClockProfile.Kind.{fast_checked,linear_checked,fast_exclusion,linear_exclusion}) ;;
  X261:3187573)
    export LEAN_NUM_THREADS=16
    bash ../swarm/X261/cluster/targets.sh "$out"
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X274:8fa270f)
    export LEAN_NUM_THREADS=1
    build_targets QS.Lib.ClockSylvesterChecks
    targets=(QS.Data.ClockSylvesterTests)
    roots=(QS.ClockProfile.Witness.fastTests QS.ClockProfile.Witness.linearTests) ;;
  X272:4644005)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.TransverseCenterOrders)
    roots=(QS.RankTransverse.V.Fast.Angle.Chart.Trace.Circle.eighth) ;;
  X254:af7e725)
    set -o pipefail
    bash ../swarm/X254/cluster.sh 2>&1 | tee "$out/X254-prod.log" | tail -65
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X271:d5f10ec)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgStarDirect)
    roots=(QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Compute.direct) ;;
  X273:ab47aa8)
    export LEAN_NUM_THREADS=1
    build_targets QS.Lib.ClockProfileApplication
    targets=(QS.Proofs.ClockProfileDirect)
    roots=(QS.ClockProfile.Kind.{fast_checked,linear_checked,fast_exclusion,linear_exclusion}) ;;
  X272:ffdba08)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.TransverseCenterRightDirect)
    roots=(QS.RankTransverse.V.Fast.Angle.Right.Compute.direct) ;;
  X229:fbab67f)
    targets=(QS.Proofs.ParticularPlacePole QS.Proofs.PlaceMixtureJEnd QS.Proofs.ParticularPlaces)
    roots=(QS.PressurePlace.Orbit.{spin_lift,spin_test,half_residual,finite_mixture,finite_data}
           QS.PressurePlace.LiftJet.Spin.{at_end,Pull.final_test}
           QS.ParticularPlaces.proof) ;;
  X245:4035d0c)
    export LEAN_NUM_THREADS=1
    targets=(QS.Data.ClockHarmonicMatchedLast)
    roots=(QS.ClockCurve.Curve.Harmonic.Matched.checkQ5) ;;
  X275:3cda252)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgStarMixed QS.Data.AlgStarMixed)
    roots=(QS.ParticularAlg.Fast.Branch.Signed.StarSeries.{Mixed.zeroV_check,Mixed.withPole_check,Mixed.gives,Constraints.products}) ;;
  X281:b498ae9)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AngularHOneCheck)
    roots=(QS.AngularHOne.System.direct) ;;
  X270:dd02ce8)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockBoundedCheck)
    roots=(QS.ClockCurve.Curve.Bounded.{width,tests}) ;;
  X282:b5cfcce)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockLeadingMatchCheck)
    roots=(QS.ClockCurve.Curve.LeadingMatch.verified) ;;
  X254:6a1dd4d)
    export LEAN_NUM_THREADS=2
    mkdir -p scratch
    cp ../swarm/X264/audit.lean scratch/X264.lean
    build_targets QS.Proofs.QuarticExampleLower
    build_targets QS.Proofs.QuarticRigidity_witness QS.Proofs.QuarticRigidity \
      QS.Tests.ParticularInterfaces QS.Tests.ClockInterfaces QS.Tests.IndependentClockInterfaces \
      QS.Tests.PressureP6Interfaces QS.Tests.PressureInterfaces QS.Tests.PressureInputControls \
      QS.Tests.PressureQuarticControls QS.Tests.PressureQuarticKeyControls QS.Tests.PressureRowModelControls
    lake lean scratch/X264.lean | tee "$out/axioms.log"
    if grep -Fq sorryAx "$out/axioms.log"; then exit 1; fi
    for root in QS.QuarticExample.{helical,rows,inverse,Scaled.check_ok,root,conic_Gc,activate_P5,Lower.lower,fullSpeed} QS.QuarticRigidity_witness.proof; do
      grep -Fq "'$root' depends on axioms:" "$out/axioms.log" || exit 1
    done
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X272:9f19ad1)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.TransverseCenterRightDirect)
    roots=(QS.RankTransverse.V.Fast.Angle.Right.Compute.direct) ;;
  X271:1db30a1)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgStarDirect)
    roots=(QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Compute.direct) ;;
  X282:d894257)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockLeadingMatchCheck)
    roots=(QS.ClockCurve.Curve.LeadingMatch.verified) ;;
  X274:afd6075)
    export LEAN_NUM_THREADS=1
    build_targets QS.Lib.ClockProfileShared QS.Lib.ClockSylvesterSound
    build_targets QS.Lib.ClockSylvesterApplication
    lake env lean --stdin < ../swarm/X274/direct.in | tee "$out/axioms.log"
    lake env lean --stdin < ../swarm/X274/application.in | tee -a "$out/axioms.log"
    if grep -Fq sorryAx "$out/axioms.log"; then exit 1; fi
    for root in QS.ClockProfile.Witness.{fastTests,linearTests} QS.ClockProfile.Kind.{fast_projection,linear_projection}; do
      grep -Fq "'$root' depends on axioms:" "$out/axioms.log" || exit 1
    done
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X273:47f5d04)
    export LEAN_NUM_THREADS=1
    build_targets QS.Lib.ClockProfileReuse
    build_targets QS.Proofs.ClockProfileCached
    build_targets QS.Proofs.ClockProfileIdentity
    lake env lean --stdin < ../swarm/X273/shared.in | tee "$out/axioms.log"
    if grep -Fq sorryAx "$out/axioms.log"; then exit 1; fi
    for root in QS.ClockProfile.Kind.{fast_agrees,linear_agrees,fast_cached,linear_cached} fast_join linear_join; do
      grep -Fq "'$root' depends on axioms:" "$out/axioms.log" || exit 1
    done
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X286:7181fbe)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgSecondaryDirect)
    roots=(QS.RankTransverse.V.Fast.Angle.Right.Compute.extra_checked) ;;
  X272:2d499bb)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.TransverseCenterOrders)
    roots=(QS.RankTransverse.V.Fast.Angle.Chart.Trace.Circle.eighth) ;;
  X292:a05f818)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgIsotropicCheck)
    roots=(QS.Isotropic.Check.direct) ;;
  X290:21ace4b)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockUnitPlaceChecks)
    roots=(QS.ClockCurve.Curve.UnitPlace.Face.checks) ;;
  X291:ec40c7a)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockOrdinaryPoleLinearCheck)
    roots=(QS.ClockCurve.Curve.OrdinaryPole.Linear.verified) ;;
  X290:326bbdd)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockUnitPlaceLiftChecks)
    roots=(QS.ClockCurve.Curve.UnitPlace.Lift.checks) ;;
  X291:c5a4959)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockOrdinaryPoleComboCheck)
    roots=(QS.ClockCurve.Curve.OrdinaryPole.Signed.Combo.verified) ;;
  X290:a2e27d4)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockUnitPlaceLiftChecks)
    roots=(QS.ClockCurve.Curve.UnitPlace.Lift.checks) ;;
  X291:f97370e)
    export LEAN_NUM_THREADS=2
    targets=(QS.Lib.ClockOrdinaryPoleIndicialRoots QS.Lib.ClockOrdinaryPoleIndicialCheck QS.Lib.ClockOrdinaryPoleTerms)
    roots=(QS.ClockCurve.Curve.OrdinaryPole.Series.Indicial.{fast_verified,linear_verified}) ;;
  X261:0e78989)
    export LEAN_NUM_THREADS=2
    targets=(QS.Data.TransverseInvPole)
    roots=(QS.RankTransverse.V.{map_poleMd,map_poleN}) ;;
  X257:36ff150)
    export LEAN_NUM_THREADS=1
    mkdir -p scratch
    check_step() {
      local target=$1
      shift
      build_targets "$target"
      {
        echo module
        echo "import $target"
        printf '#print axioms %s\n' "$@"
      } >scratch/Step.lean
      lake lean scratch/Step.lean | tee "$out/$target.axioms.log"
      if grep -Fq 'sorryAx' "$out/$target.axioms.log"; then return 1; fi
      for root in "$@"; do grep -Fq "'$root'" "$out/$target.axioms.log"; done
    }
    check_step QS.Lib.ClockDiskInputBaseFive \
      QS.PressurePlace.Quintic.Corrections.{rep_increments,column_of_check} \
      QS.PressurePlace.Quintic.five_of_checks QS.ClockCurve.Curve.{five_input_of_checks,base_five_combinations}
    check_step QS.Lib.ClockDiskInputFiveShape \
      QS.PressurePlace.Quintic.{checked_pivot4,checked_euler5,checked_long5,checked_jac5}
    check_step QS.Lib.ClockDiskInputFiveCompare QS.PressurePlace.Quintic.checked_five
    targets=(QS.Proofs.ClockDiskInputFive)
    roots=(QS.PressurePlace.Quintic.five_identity QS.ClockCurve.Curve.five_input) ;;
  X290:2af08d3)
    export LEAN_NUM_THREADS=2
    targets=(QS.Proofs.ClockCurveExclusionLocal)
    roots=(QS.ClockCurve.Curve.{finite_unit,first_unit}) ;;
  X286:6480b3f)
    export LEAN_NUM_THREADS=2
    # Reuse the two proofs from the matching secondary and transverse calculations.
    extra="$out/../../../X286/extra/run-33360212-0/project/lean-pressure"
    printf '%s  %s\n' 7901313887ba787790df085aaeabffe05d4e6be1f72bc63ae2d9b850a51aba8a \
      "$extra/.lake/cached-build.tar" | sha256sum --check --quiet
    for f in QS/Proofs/AlgSecondary{Extra,Direct}.lean; do cmp "$extra/$f" "$f"; done
    tar -xf "$extra/.lake/cached-build.tar" -C .lake --wildcards \
      'build/lib/lean/QS/Proofs/AlgSecondaryExtra.*' 'build/lib/lean/QS/Proofs/AlgSecondaryDirect.*' \
      'build/ir/QS/Proofs/AlgSecondaryExtra.*' 'build/ir/QS/Proofs/AlgSecondaryDirect.*'
    targets=(QS.Proofs.{AlgFastBranchSecondary,AlgFastBranchSelection,AlgSecondaryEliminate,AlgSecondaryDirect,TransverseCenterRightDirect})
    roots=(QS.ParticularAlg.Fast.Branch.Signed.Path.{angular_section,side_pole,middle_impossible,middle_series,right_cubic,right_transport,right_of_checks,right_coefficients,second}
           QS.RankTransverse.V.Fast.Angle.Right.Compute.{relations,Relations.impossible,direct,extra_checked}) ;;
  X291:e9f2289)
    export LEAN_NUM_THREADS=2
    # Keep both the steep and linear comparisons. Lake checks freshness.
    early="$out/../../../X291/linear"
    grep -Fq 'Target checks X291 ec40c7a' "$early/slurm-33370357.out"
    early="$early/run-33370357-0/project/lean-pressure"
    file=QS/Lib/ClockOrdinaryPoleLinearCheck
    cmp "$early/$file.lean" "$file.lean"
    for folder in lib/lean ir; do
      cp -a "$early/.lake/build/$folder/$file".* ".lake/build/$folder/QS/Lib/"
    done
    mkdir -p scratch
    build_targets QS.Lib.ClockOrdinaryPoleIndicialRoots QS.Lib.ClockOrdinaryPoleIndicialCheck \
      QS.Lib.ClockOrdinaryPoleTerms QS.Proofs.ClockCurveExclusionLocal
    # Both application roots still depend on four finite estimates in this draft.
    {
      echo module
      echo 'import QS.Proofs.ClockCurveExclusionLocal'
      printf '#print axioms %s\n' QS.ClockCurve.Curve.{ordinary_table,ordinary_partner}
    } >scratch/Open.lean
    lake lean scratch/Open.lean | tee "$out/open.log"
    targets=(QS.Lib.ClockOrdinaryPoleIndicialCheck)
    roots=(QS.ClockCurve.Curve.OrdinaryPole.Series.Indicial.{fast_verified,linear_verified}) ;;
  X273:a49849e)
    export LEAN_NUM_THREADS=1
    grid="$out/../../../X274/shared/run-33358497-0/project/lean-pressure"
    printf '%s  %s\n' ed4f6f22462f5085cfed5ef1b59efb8c66929a7e1c89786e51c3659344de9331 \
      "$grid/.lake/cached-build.tar" | sha256sum --check --quiet
    for f in QS/Lib/ClockSylvester*.lean QS/Data/ClockSylvesterTests.lean; do cmp "$grid/$f" "$f"; done
    tar -xf "$grid/.lake/cached-build.tar" -C .lake --wildcards \
      'build/lib/lean/QS/Lib/ClockSylvester*' 'build/lib/lean/QS/Data/ClockSylvesterTests.*' \
      'build/ir/QS/Lib/ClockSylvester*' 'build/ir/QS/Data/ClockSylvesterTests.*'
    for m in QS.Lib.ClockProfileStages QS.Data.ClockProfileSteps QS.Proofs.ClockProfileSteps \
        QS.Proofs.ClockProfileIdentity QS.Proofs.ClockProfileCached QS.Proofs.ClockProfileDirect \
        QS.Lib.ClockSylvesterApplication QS.Lib.ClockMixedPoleProjection; do
      build_targets "$m"
    done
    lake env lean --stdin < ../swarm/X273/stages.in | tee "$out/axioms.log"
    test "$(grep -c 'depends on axioms:' "$out/axioms.log")" = 29
    if grep -Fq 'sorryAx' "$out/axioms.log"; then exit 1; fi
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X289:e026d4c)
    export LEAN_NUM_THREADS=2
    targets=(QS.Lib.ClockZeroPlaceJets)
    roots=(QS.ClockCurve.Curve.ZeroPlace.{rise_jet,iter_scaled,Frame.slots,center,signed_frame,raw_frame}) ;;
  X289:8b4437e)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockZeroPlaceInitialChecks)
    roots=(QS.ClockCurve.Curve.ZeroPlace.Code.{initial,losses}) ;;
  X295:1a8f0bc)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.TransverseSmallConicRank)
    roots=(QS.RankTransverse.V.Fast.Projective.SmallConic.System.{chart,free,vanish}) ;;
  X291:4570e53)
    export LEAN_NUM_THREADS=2
    targets=(QS.Lib.ClockOrdinaryPoleIntegerRows QS.Lib.ClockOrdinaryPoleIntegerCheck
             QS.Lib.ClockOrdinaryPoleIndicialRoots QS.Lib.ClockOrdinaryPoleDivergentRoots
             QS.Lib.ClockOrdinaryPoleEliminate QS.Proofs.ClockCurveExclusionLocal)
    roots=(QS.ClockCurve.Curve.OrdinaryPole.Series.Integral.{fast_verified,linear_verified}
           QS.ClockCurve.Curve.OrdinaryPole.{fast_second,fast_third,linear_first}) ;;
  X289:c87260f)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockZeroPlaceSteepChecks)
    roots=(QS.ClockCurve.Curve.ZeroPlace.Code.Fast.{checks,second}) ;;
  X295:c17546c)
    export LEAN_NUM_THREADS=1
    build_targets QS.Proofs.TransverseSmallConic
    lake lean ../swarm/X295/Axioms.lean | tee "$out/axioms.log"
    if grep -q 'sorryAx' "$out/axioms.log"; then exit 1; fi
    for root in QS.RankTransverse.V.{Fast.Projective.SmallConic.pressure_row,Fast.Projective.SmallConic.System.vanish,Correct.small_conic,Path.small_conic}; do
      grep -Fq "'$root'" "$out/axioms.log"
    done
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X289:bf36b04)
    export LEAN_NUM_THREADS=3
    targets=(QS.Lib.ClockZeroPlaceResidue QS.Lib.ClockZeroPlaceFastAlgebra)
    roots=(QS.ClockCurve.Curve.ZeroPlace.{rise_jet,iter_scaled,Frame.slots,center,signed_frame,raw_frame}
           QS.ClockCurve.Curve.ZeroPlace.{first_ordinary,second_cut,second_bound,second_impossible}
           QS.ClockCurve.Curve.ZeroPlace.Code.Fast.{obstruction,quadratic}) ;;
  X273:8aa214f)
    export LEAN_NUM_THREADS=1
    grid="$out/../../../X274/shared/run-33358497-0/project/lean-pressure"
    printf '%s  %s\n' ed4f6f22462f5085cfed5ef1b59efb8c66929a7e1c89786e51c3659344de9331 \
      "$grid/.lake/cached-build.tar" | sha256sum --check --quiet
    for f in QS/Lib/ClockSylvester*.lean QS/Data/ClockSylvesterTests.lean; do cmp "$grid/$f" "$f"; done
    tar -xf "$grid/.lake/cached-build.tar" -C .lake --wildcards \
      'build/lib/lean/QS/Lib/ClockSylvester*' 'build/lib/lean/QS/Data/ClockSylvesterTests.*' \
      'build/ir/QS/Lib/ClockSylvester*' 'build/ir/QS/Data/ClockSylvesterTests.*'
    for m in QS.Lib.ClockProfileStages QS.Data.ClockProfileSteps QS.Proofs.ClockProfileSteps \
        QS.Proofs.ClockProfileIdentity QS.Proofs.ClockProfileCached QS.Proofs.ClockProfileDirect \
        QS.Lib.ClockSylvesterApplication QS.Lib.ClockMixedPoleProjection; do
      build_targets "$m"
    done
    lake env lean --stdin < ../swarm/X273/stages.in | tee "$out/axioms.log"
    test "$(grep -c 'depends on axioms:' "$out/axioms.log")" = 29
    if grep -Fq 'sorryAx' "$out/axioms.log"; then exit 1; fi
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X261:fbed7e3)
    export LEAN_NUM_THREADS=8
    targets=(QS.Data.TransverseInvRawNormal QS.Data.TransverseInvRawArea
             QS.Data.TransverseInvRawR43 QS.Data.TransverseInvN)
    roots=(QS.RankTransverse.V.Flow.{val_N31,val_N22,val_N13,val_N04,val_L22,val_R43,identity_N}) ;;
  X289:6f9e7e7)
    export LEAN_NUM_THREADS=1
    row="$out/../../../X257/c42/run-33285112-0/project/lean-pressure"
    cmp "$row/QS/Data/ClockDiskInputRow42.lean" QS/Data/ClockDiskInputRow42.lean
    for part in lib/lean ir; do
      d="$row/.lake/build/$part/QS/Data"
      if compgen -G "$d/ClockDiskInputRow42.*" >/dev/null; then
        mkdir -p ".lake/build/$part/QS/Data"
        cp -a "$d"/ClockDiskInputRow42.* ".lake/build/$part/QS/Data/"
      fi
    done
    targets=(QS.Lib.ClockZeroPlaceSmallChecks)
    roots=(QS.ClockCurve.Curve.ZeroPlace.Code.Small.{verified,quartic}) ;;
  X289:f9ddde5)
    export LEAN_NUM_THREADS=4
    row="$out/../../../X257/c42/run-33285112-0/project/lean-pressure"
    cmp "$row/QS/Data/ClockDiskInputRow42.lean" QS/Data/ClockDiskInputRow42.lean
    for part in lib/lean ir; do
      d="$row/.lake/build/$part/QS/Data"
      if compgen -G "$d/ClockDiskInputRow42.*" >/dev/null; then
        mkdir -p ".lake/build/$part/QS/Data"
        cp -a "$d"/ClockDiskInputRow42.* ".lake/build/$part/QS/Data/"
      fi
    done
    targets=(QS.Lib.ClockZeroPlace{InitialChecks,SteepChecks,SmallChecks,SlowChecks,Band,Residue,SmallOrder})
    roots=(QS.ClockCurve.Curve.ZeroPlace.Code.{initial,losses,Fast.checks,Fast.second,Small.verified,Small.quartic,Slow.verified}
           QS.ClockCurve.Curve.ZeroPlace.{Local.normal,first_ordinary,second_cut,second_bound,second_impossible}) ;;
  X293:40ec621)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.AlgLargeTiltChart)
    roots=(QS.LargeTilt.{chart,Ready,Classification}) ;;
  X294:1de1056)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.AlgFixedVerticalOrder)
    roots=(QS.FixedVertical.component_order) ;;
  X293:3924057)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.AlgLargeTiltChart QS.Lib.AlgLargeTiltLog)
    roots=(QS.LargeTilt.{chart,Ready,Classification} QS.ParticularAlg.Fast.Branch.Fixed.Image.logs_finite) ;;
  X289:cde1051)
    export LEAN_NUM_THREADS=4
    targets=(QS.Lib.ClockZeroPlace{InitialChecks,SteepChecks,SmallChecks,SlowChecks,Signed})
    roots=(QS.ClockCurve.Curve.ZeroPlace.Code.{initial,losses,Fast.checks,Fast.second,Small.verified,Small.quartic,Slow.verified}
           QS.ClockCurve.Curve.ZeroPlace.all_rows) ;;
  X291:0f788ea)
    export LEAN_NUM_THREADS=2
    targets=(QS.Lib.ClockOrdinaryPoleDivergentCheck)
    roots=(QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.{frac_verified,verified}) ;;
  X289:b332986)
    export LEAN_NUM_THREADS=4
    targets=(QS.Lib.ClockZeroPlaceConclusion)
    roots=(QS.ClockCurve.Curve.ZeroPlace.{all_rows,classify}) ;;
  X273:abcd6dc)
    export LEAN_NUM_THREADS=1
    grid="$out/../../../X274/shared/run-33358497-0/project/lean-pressure"
    printf '%s  %s\n' ed4f6f22462f5085cfed5ef1b59efb8c66929a7e1c89786e51c3659344de9331 \
      "$grid/.lake/cached-build.tar" | sha256sum --check --quiet
    for f in QS/Lib/ClockSylvester*.lean QS/Data/ClockSylvesterTests.lean; do cmp "$grid/$f" "$f"; done
    tar -xf "$grid/.lake/cached-build.tar" -C .lake --wildcards \
      'build/lib/lean/QS/Lib/ClockSylvester*' 'build/lib/lean/QS/Data/ClockSylvesterTests.*' \
      'build/ir/QS/Lib/ClockSylvester*' 'build/ir/QS/Data/ClockSylvesterTests.*'
    for m in QS.Lib.ClockProfileStages QS.Data.ClockProfileSteps QS.Proofs.ClockProfileSteps \
        QS.Proofs.ClockProfileIdentity QS.Proofs.ClockProfileCached QS.Proofs.ClockProfileDirect \
        QS.Lib.ClockSylvesterApplication QS.Lib.ClockMixedPoleProjection; do
      build_targets "$m"
    done
    lake env lean --stdin < ../swarm/X273/stages.in | tee "$out/axioms.log"
    test "$(grep -c 'depends on axioms:' "$out/axioms.log")" = 29
    if grep -Fq 'sorryAx' "$out/axioms.log"; then exit 1; fi
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X304:4688d68)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgLargeTiltRowsCheck)
    roots=(QS.ParticularAlg.Fast.Branch.TiltRows.verified) ;;
  X305:768625e)
    export LEAN_NUM_THREADS=1
    targets=(QS.Data.LargeTiltSeries)
    roots=(QS.LargeTilt.Series.Data.{tests,flow,pressure,verified}) ;;
  X306:cd78af9)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.LargeTiltEndpointCheck)
    roots=(QS.LargeTilt.Endpoint.Rows.{first_checked,last_checked}) ;;
  X296:72ba49a)
    export LEAN_NUM_THREADS=1
    build_targets QS.Proofs.ClockQuadraticExampleChecks
    mkdir -p scratch
    cp ../swarm/X296/checks.lean scratch/X296checks.lean
    lake lean scratch/X296checks.lean | tee "$out/axioms.log"
    if grep -Fq 'sorryAx' "$out/axioms.log"; then exit 1; fi
    for root in QS.ClockQuadraticExample.{rows,inverse}; do
      grep -Fq "'$root' depends on axioms:" "$out/axioms.log"
    done
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X304:1188c4f)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgLargeTiltRows)
    roots=(QS.ParticularAlg.Fast.Branch.{TiltRows.verified,largeTiltReady}) ;;
  X291:1f4912d)
    export LEAN_NUM_THREADS=2
    targets=(QS.Lib.ClockOrdinaryPoleDivergentCheck)
    roots=(QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.{frac_verified,verified}) ;;
  X289:d5be35b)
    export LEAN_NUM_THREADS=4
    targets=(QS.Lib.ClockZeroPlaceConclusion)
    roots=(QS.ClockCurve.Curve.ZeroPlace.{all_rows,classify}) ;;
  X300:58c7a77)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.HalfSpeedExampleRows)
    roots=(QS.HalfSpeedExample.rows) ;;
  X299:40597a5)
    export LEAN_NUM_THREADS=2
    targets=(QS.Proofs.CubicExampleRows)
    roots=(QS.CubicExample.{rows,inverse}) ;;
  X301:b72b442)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.ConstantTiltExampleCheck)
    roots=(QS.ConstantTiltExample.rows) ;;
  X297:df4893c)
    export LEAN_NUM_THREADS=1
    build_targets QS.Proofs.ClockLinearExampleChecks
    mkdir -p scratch
    cp ../swarm/X297/checks.lean scratch/X297checks.lean
    lake lean scratch/X297checks.lean | tee "$out/axioms.log"
    if grep -Fq 'sorryAx' "$out/axioms.log"; then exit 1; fi
    for root in QS.ClockLinearExample.{lower_rows,upper_rows}; do
      grep -Fq "'$root' depends on axioms:" "$out/axioms.log"
    done
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X301:8219824)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.ConstantTiltExampleCheck)
    roots=(QS.ConstantTiltExample.rows) ;;
  X289:477267b)
    export LEAN_NUM_THREADS=4
    targets=(QS.Lib.ClockZeroPlaceConclusion)
    roots=(QS.ClockCurve.Curve.ZeroPlace.{all_rows,classify}) ;;
  X271:0cce738)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgStarDirect)
    roots=(QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Compute.direct) ;;
  X262:0607579)
    # Rebuild just the common inputs of the expensive signed calculations.
    inputs=$out/../../inputs
    grep -Fq 'Target checks X262 7d02856' "$inputs/slurm-33300010.out"
    python3 "$out/../../../../mhd/swarm/ORCH/cluster/pressure_cache.py" \
      "$inputs/run-33300010-0/project/lean-pressure" \
      '*/PressureQuartic*' '*/RowLift*' '*/PressureInput*' '*/PlaceProjection*' '*/PressureRowModel*'
    build_targets QS.Proofs.AlgStarField QS.Lib.AlgStarJet
    test -s .lake/build/lib/lean/QS/Proofs/AlgIsotropicCheck.olean
    rc=0
    lake build --no-build QS.Proofs.AlgIsotropicCheck >"$out/freshness.log" 2>&1 || rc=$?
    tail -10 "$out/freshness.log"
    echo "Lake freshness probe exit $rc (no compilation of AlgIsotropicCheck)"
    exit "$rc" ;;
  X271:a37c6df)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgStarDirect)
    roots=(QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Compute.direct) ;;
  X292:0607579)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgIsotropicCheck)
    roots=(QS.Isotropic.Check.direct) ;;
  X272:c357c55)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.TransverseCenterRightDirect)
    roots=(QS.RankTransverse.V.Fast.Angle.Right.Compute.direct) ;;
  X291:1b6575d)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ClockOrdinaryPoleDivergentCheck)
    roots=(QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.{frac_verified,verified}) ;;
  X271:03c97a8)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgStarDirect)
    roots=(QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Compute.direct) ;;
  X257:36d025c)
    export LEAN_NUM_THREADS=1
    mkdir -p scratch
    check_step() {
      local target=$1
      shift
      build_targets "$target"
      {
        echo module
        echo "import $target"
        printf '#print axioms %s\n' "$@"
      } >scratch/Step.lean
      lake lean scratch/Step.lean | tee "$out/$target.axioms.log"
      if grep -Fq 'sorryAx' "$out/$target.axioms.log"; then return 1; fi
      for root in "$@"; do grep -Fq "'$root'" "$out/$target.axioms.log"; done
    }
    check_step QS.Lib.ClockDiskInputBaseFive \
      QS.PressurePlace.Quintic.Corrections.{rep_increments,column_of_check} \
      QS.PressurePlace.Quintic.five_of_checks QS.ClockCurve.Curve.{five_input_of_checks,base_five_combinations}
    check_step QS.Lib.ClockDiskInputFiveShape \
      QS.PressurePlace.Quintic.{checked_pivot4,checked_euler5,checked_long5,checked_jac5}
    check_step QS.Lib.ClockDiskInputFiveCompare QS.PressurePlace.Quintic.checked_five
    targets=(QS.Proofs.ClockDiskInputFive)
    roots=(QS.PressurePlace.Quintic.five_identity QS.ClockCurve.Curve.five_input) ;;
  X245:36d025c)
    export LEAN_NUM_THREADS=1
    targets=(QS.Data.ClockHarmonicMatchedLast)
    roots=(QS.ClockCurve.Curve.Harmonic.Matched.checkQ5) ;;
  X309:2a6e901)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.AlgIsotropicCheck)
    roots=(QS.Isotropic.Check.direct) ;;
  X273:d94bb28)
    export LEAN_NUM_THREADS=1
    rebuilt="$out/../../../X262/impact"
    grep -Fq 'Lake freshness probe exit 3' "$rebuilt/slurm-33417896.out"
    python3 "$out/../../../../mhd/swarm/ORCH/cluster/pressure_cache.py" \
      "$rebuilt/run-33417896-0/project/lean-pressure" \
      '*/PressureQuartic*' '*/RowLift*' '*/PressureInput*' '*/PlaceProjection*' '*/PressureRowModel*'
    grid="$out/../../../X274/shared/run-33358497-0/project/lean-pressure"
    printf '%s  %s\n' ed4f6f22462f5085cfed5ef1b59efb8c66929a7e1c89786e51c3659344de9331 \
      "$grid/.lake/cached-build.tar" | sha256sum --check --quiet
    for f in QS/Lib/ClockSylvester*.lean QS/Data/ClockSylvesterTests.lean; do cmp "$grid/$f" "$f"; done
    tar -xf "$grid/.lake/cached-build.tar" -C .lake --wildcards \
      'build/lib/lean/QS/Lib/ClockSylvester*' 'build/lib/lean/QS/Data/ClockSylvesterTests.*' \
      'build/ir/QS/Lib/ClockSylvester*' 'build/ir/QS/Data/ClockSylvesterTests.*'
    for m in QS.Lib.ClockProfileStages QS.Data.ClockProfileSteps QS.Proofs.ClockProfileSteps \
        QS.Lib.ClockProfileTail QS.Data.ClockProfileTail QS.Proofs.ClockProfileTail \
        QS.Proofs.ClockProfileIdentity QS.Proofs.ClockProfileCached QS.Proofs.ClockProfileDirect \
        QS.Lib.ClockSylvesterApplication QS.Lib.ClockMixedPoleProjection; do
      build_targets "$m"
    done
    lake env lean --stdin < ../swarm/X273/stages.in | tee "$out/axioms.log"
    test "$(grep -c 'depends on axioms:' "$out/axioms.log")" = 29
    if grep -Fq 'sorryAx' "$out/axioms.log"; then exit 1; fi
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X308:4fccae1)
    export LEAN_NUM_THREADS=1
    prior="$out/../../../X229/det/run-33342476-0/project/lean-pressure"
    printf '%s  %s\n' 1d4488d7f7eebf5e00979e1065540af1e35253aeaab221bbf18d6402e95c9c0d \
      "$prior/.lake/cached-build.tar" | sha256sum --check --quiet
    mkdir -p "$out/previous/.lake"
    tar -xf "$prior/.lake/cached-build.tar" -C "$out/previous/.lake" --wildcards \
      'build/lib/lean/QS/*/PlaceMixture*' 'build/ir/QS/*/PlaceMixture*'
    for f in lean-toolchain lakefile.toml lake-manifest.json QS; do ln -s "$prior/$f" "$out/previous/$f"; done
    python3 "$out/../../../../mhd/swarm/ORCH/cluster/pressure_cache.py" "$out/previous" '*/PlaceMixture*'
    build_targets QS.Proofs.PlaceMixtureSum
    build_targets QS.Proofs.PlaceMixtureJCheck
    targets=(QS.Proofs.ParticularPlacePole QS.Proofs.PlaceMixtureJEnd QS.Proofs.ParticularPlaces)
    roots=(QS.PressurePlace.LiftJet.Spin.Pull.Branch.{cleaned_eval,qSlow,qMain,qExc,detMain,detExc}
           QS.PressurePlace.LiftJet.Spin.Pull.{generic_det,exceptional_det}
           QS.PressurePlace.Orbit.{spin_lift,spin_test,half_residual,finite_mixture,finite_data}
           QS.PressurePlace.LiftJet.Spin.{at_end,Pull.final_test}
           QS.ParticularPlaces.proof) ;;
  X272:4cf858b)
    export LEAN_NUM_THREADS=1
    targets=(QS.Proofs.TransverseCenterRightDirect)
    roots=(QS.RankTransverse.V.Fast.Angle.Right.Compute.direct) ;;
  X299:a5e4a00)
    export LEAN_NUM_THREADS=2
    build_targets QS.Proofs.CubicExampleRows
    targets=(QS.Proofs.CubicExample QS.Proofs.CubicExampleRoot QS.Proofs.CubicExampleRows
             QS.Proofs.ParticularAlgebraicity_witness QS.Proofs.CubicFirstExclusion_witness)
    roots=(QS.QuarticExample.Lower.half QS.CubicExample.{analytic,root,Arithmetic.check_ok,Arithmetic.subst_ok,inverse,rows,target,force_P5,lower_P4,late_P4,halfSpeed}
           QS.ParticularAlgebraicity_witness.proof QS.CubicFirstExclusion_witness.proof) ;;
  X273:400897f)
    export LEAN_NUM_THREADS=1
    for m in QS.Lib.ClockProfileStages QS.Data.ClockProfileSteps QS.Proofs.ClockProfileSteps \
        QS.Proofs.ClockProfileIdentity QS.Proofs.ClockProfileCached QS.Proofs.ClockProfileDirect \
        QS.Lib.ClockSylvesterApplication QS.Lib.ClockMixedPoleProjection; do
      build_targets "$m"
    done
    lake env lean --stdin < ../swarm/X273/stages.in | tee "$out/axioms.log"
    test "$(grep -c 'depends on axioms:' "$out/axioms.log")" = 29
    if grep -Fq 'sorryAx' "$out/axioms.log"; then exit 1; fi
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X270:0b6cd0c)
    export LEAN_NUM_THREADS=1
    mkdir -p scratch
    check_step() {
      local target=$1
      shift
      build_targets "$target"
      {
        echo module
        echo "import $target"
        printf '#print axioms %s\n' "$@"
      } >scratch/Step.lean
      lake lean scratch/Step.lean | tee "$out/$target.axioms.log"
      if grep -Fq 'sorryAx' "$out/$target.axioms.log"; then return 1; fi
      for root in "$@"; do grep -Fq "'$root'" "$out/$target.axioms.log"; done
    }
    check_step QS.Lib.ClockDiskInputBaseFive \
      QS.PressurePlace.Quintic.Corrections.{rep_increments,column_of_check} \
      QS.PressurePlace.Quintic.five_of_checks QS.ClockCurve.Curve.{five_input_of_checks,base_five_combinations}
    check_step QS.Lib.ClockDiskInputFiveShape \
      QS.PressurePlace.Quintic.{checked_pivot4,checked_euler5,checked_long5,checked_jac5}
    check_step QS.Lib.ClockDiskInputFiveCompare QS.PressurePlace.Quintic.checked_five
    check_step QS.Proofs.ClockDiskInputFive QS.PressurePlace.Quintic.five_identity QS.ClockCurve.Curve.five_input
    build_targets QS.Lib.ClockBoundedCheck
    targets=(QS.Lib.ClockEndBalanceBounded QS.Lib.ClockBoundedApply QS.Lib.ClockBoundedCheck QS.Proofs.ClockDiskInputFive)
    roots=(QS.PressurePlace.Quintic.five_identity
           QS.ClockCurve.Curve.Bounded.width
           QS.ClockCurve.Curve.Bounded.tests
           QS.ClockCurve.Curve.Bounded.Frame.rows
           QS.ClockCurve.Curve.Bounded.Frame.valid
           QS.ClockCurve.Curve.Bounded.half_four
           QS.ClockCurve.Curve.Bounded.half_two
           QS.ClockCurve.Curve.Bounded.three_quarters
           QS.ClockCurve.Curve.Bounded.full_four
           QS.ClockCurve.Curve.Rates.Stationary.half_four_raw
           QS.ClockCurve.Curve.Rates.Stationary.half_two_raw
           QS.ClockCurve.Curve.Rates.Stationary.three_quarters_raw
           QS.ClockCurve.Curve.Rates.Stationary.full_four_raw
           QS.ClockCurve.Curve.Rates.Stationary.half_quartics
           QS.ClockCurve.Curve.Rates.Stationary.full_quartic
           QS.ClockCurve.Curve.Rates.third_projection_raw
           QS.ClockCurve.Curve.Rates.Stationary.negative_half_raw
           QS.ClockCurve.Curve.Rates.Stationary.speeds
           QS.ClockCurve.Curve.Rates.Stationary.classify
           QS.ClockCurve.Curve.EndPlace.stationary_parameters) ;;
  X291:c3f6d54)
    export LEAN_NUM_THREADS=1
    build_targets QS.Lib.ClockUnitPlaceEnd QS.Lib.ClockUnitPlaceChecks QS.Lib.ClockUnitPlaceLiftChecks
    build_targets QS.Lib.ClockZeroPlaceConclusion
    build_targets QS.Lib.ClockOrdinaryPoleDivergentCheck
    targets=(QS.Lib.ClockZeroPlaceConclusion QS.Lib.ClockUnitPlaceEnd QS.Lib.ClockUnitPlaceChecks
             QS.Lib.ClockUnitPlaceLiftChecks QS.Lib.ClockOrdinaryPoleComparison)
    roots=(QS.ClockCurve.Curve.ZeroPlace.{all_rows,classify}
           QS.ClockCurve.Curve.UnitPlace.{Face.checks,Lift.checks,alternatives,bounds}
           QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.{frac_verified,verified}
           QS.ClockCurve.Curve.OrdinaryPole.{split_pole,table,partner}) ;;
  X245:95f28bb)
    export LEAN_NUM_THREADS=1
    build_targets QS.Lib.ClockHarmonicFinish
    for target in QS.Data.ClockHarmonic{HalfFour,MatchedFour,HalfFive,MatchedFive,MatchedLast}; do
      build_targets "$target"
    done
    targets=(QS.Lib.ClockHarmonicFinish QS.Data.ClockHarmonic{HalfFour,MatchedFour,HalfFive,MatchedFive,MatchedLast})
    roots=(QS.ClockCurve.Curve.Harmonic.{Half,Matched}.{checkQ2,checkC32,checkQ3,checkC42,checkC43,checkQ4,checkC52,checkunit}
           QS.ClockCurve.Curve.Harmonic.Matched.{checkC54,checkQ5}
           QS.ClockCurve.Curve.Harmonic.{half_end,matched_end}) ;;
  X254:95f28bb)
    # Rebuild the two expensive checks separately on the final common inputs.
    export LEAN_NUM_THREADS=1
    build_targets QS.Data.QuarticRigidityFullFifth
    build_targets QS.Proofs.QuarticRigidityHalfLast
    targets=(QS.Proofs.QuarticRigidityFullLast QS.Proofs.QuarticRigidityBounded
             QS.Proofs.QuarticRigidityHalfLast QS.Proofs.QuarticRigidityHalfLower
             QS.Proofs.QuarticRigidityFullLower QS.Proofs.QuarticRigidityHalfBasisC52
             QS.Proofs.QuarticRigidityHalf{PU23,PV32}
             QS.Data.QuarticRigidity{FullFifth,HalfC52,HalfPU23,HalfPV32,HalfY5,JetC32,BoundQ3,BoundQ4,BoundSum})
    roots=(QS.Quartic.Ellipse.Half.{pu23_check,pv32_check,transferRemainder,pu23_rep,pv32_rep,transferC52,y5_check,lower,last}
           QS.Quartic.Ellipse.Full.{checks5,lower,last}
           QS.Quartic.Tables.{jc32_check,bq3_check,bq4_check,bsum_check}) ;;
  X270:95f28bb)
    export LEAN_NUM_THREADS=2
    cache_job=33440778
    cache_root=$out/../../../X273/integrated
    grep -Fq "Target checks X273 400897f" "$cache_root/slurm-$cache_job.out"
    attempt=$(sed -n "s/^X273\/integrated 400897f[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
    [[ $attempt =~ ^[0-9]+$ ]]
    cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure
    python3 "$out/../../../../mhd/swarm/ORCH/cluster/pressure_cache.py" "$cache" '*/ClockProfile*' '*/ClockMixed*' '*/ClockSylvester*'
    cache_job=33458989
    cache_root=$out/../../../X291/ordinary
    grep -Fq "Target checks X291 c3f6d54" "$cache_root/slurm-$cache_job.out"
    attempt=$(sed -n "s/^X291\/ordinary c3f6d54[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
    [[ $attempt =~ ^[0-9]+$ ]]
    cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure
    python3 "$out/../../../../mhd/swarm/ORCH/cluster/pressure_cache.py" "$cache" '*/ClockOrdinary*' '*/ClockZero*' '*/ClockUnit*' '*/ClockPhase*'
    cache_job=33459018
    cache_root=$out/../../../X245/harmonic
    grep -Fq "Target checks X245 95f28bb" "$cache_root/slurm-$cache_job.out"
    attempt=$(sed -n "s/^X245\/harmonic 95f28bb[0-9a-f]*, attempt run-$cache_job-\([0-9]*\)$/\1/p" "$cache_root/slurm-$cache_job.out" | tail -1)
    [[ $attempt =~ ^[0-9]+$ ]]
    cache=$cache_root/run-$cache_job-$attempt/project/lean-pressure
    python3 "$out/../../../../mhd/swarm/ORCH/cluster/pressure_cache.py" "$cache" '*/ClockHarmonic*'
    build_targets QS.Proofs.ClockCurveExclusionLocal
    build_targets QS.Proofs.ClockCurveExclusionFilters
    targets=(QS.Proofs.ClockCurveExclusionLocal QS.Proofs.ClockCurveExclusionFilters
             QS.Proofs.ClockCurveExclusion QS.Proofs.ClockCurveExclusion_witness)
    roots=(QS.ClockCurve.Curve.{finite_zero,first_zero,finite_unit,first_unit,ordinary_table,ordinary_partner}
           QS.ClockCurve.Curve.{Half.filter,Matched.filter,Half.exclude,Matched.exclude,Full.exclude,exclude}
           QS.ClockCurveExclusion.proof QS.ClockCurveExclusion_witness.proof) ;;
  X299:b59fccc)
    export LEAN_NUM_THREADS=2
    # Reuse the completed six-row target only. The previous application used retired lemmas.
    prior="$out/../../../X299/witnesses/run-33436240-1"
    grep -Fq 'Built QS.Proofs.CubicExampleRows (' "$prior/QS.Proofs.CubicExampleRows.log"
    python3 "$out/../../../../mhd/swarm/ORCH/cluster/pressure_cache.py" "$prior/project/lean-pressure" \
      Lib/CubicExampleArithmetic Data/CubicExample Proofs/CubicExampleSubstitution Proofs/CubicExampleRows
    lake build --no-build QS.Proofs.CubicExampleRows >"$out/rows.log" 2>&1 || { tail -18 "$out/rows.log"; exit 1; }
    echo "The six-row calculation is current."
    build_targets QS.Proofs.CubicExampleLower
    build_targets QS.Proofs.CubicExample QS.Proofs.CubicExampleRoot QS.Proofs.ParticularAlgebraicity_witness QS.Proofs.CubicFirstExclusion_witness
    build_targets QS.Tests.ParticularInterfaces QS.Tests.ClockInterfaces QS.Tests.PressureP6Interfaces QS.Tests.PressureInterfaces QS.Tests.PressureInputControls QS.Tests.PressureQuarticControls QS.Tests.PressureQuarticKeyControls QS.Tests.PressureRowModelControls
    mkdir -p scratch
    cp ../swarm/X299/audit.lean scratch/X299.lean
    lake lean scratch/X299.lean |tee "$out/cubic.log"
    test "$(grep -c 'depends on axioms:' "$out/cubic.log")" = 16
    if grep -Fq 'sorryAx' "$out/cubic.log"; then exit 1; fi
    targets=(QS.Proofs.ParticularPlaces_witness QS.Proofs.ParticularConics_witness)
    roots=(QS.ParticularPlaces_witness.proof QS.ParticularConics_witness.proof) ;;
  X310:5b52491)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.HorizonSectionCheck QS.Lib.HorizonSectionApply
             QS.Lib.IndependentClockDimensionLocus QS.Proofs.IndependentClockDimension)
    roots=(QS.IndependentClock.Horizon.Fiber.{Test.verified,linear_section,quadratic_sections}
           QS.IndependentClock.Horizon.{h1_section,exclude} QS.IndependentClockDimension.proof) ;;
  X310:20d4375)
    export LEAN_NUM_THREADS=1
    build_targets QS.Lib.ClockOrdinaryPoleProbe
    build_targets QS.Lib.ClockUnitPlaceChecks
    build_targets QS.Lib.ClockUnitPlaceLiftChecks
    build_targets QS.Lib.ClockOrdinaryPoleDivergentCheck
    build_targets QS.Proofs.ClockCurveExclusionLocal
    build_targets QS.Proofs.ClockCurveExclusionFilters
    targets=(QS.Proofs.ClockCurveExclusion QS.Lib.ClockUnitPlaceChecks QS.Lib.ClockUnitPlaceLiftChecks
             QS.Lib.ClockOrdinaryPoleDivergentCheck
             QS.Proofs.ClockCurveExclusionLocal QS.Proofs.ClockCurveExclusionFilters
             QS.Proofs.ClockCurveExclusion_witness
             QS.Lib.ClockUnitPlaceSlow QS.Lib.ClockOrdinaryPoleProbe
             QS.Lib.ClockOrdinaryPoleIndicialCheck QS.Lib.ClockOrdinaryPoleIntegerCheck)
    roots=(QS.ClockCurve.Curve.UnitPlace.{Face.checks,Lift.checks}
           QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.{frac_verified,verified}
           QS.ClockCurve.Curve.{finite_zero,first_zero,finite_unit,first_unit,ordinary_table,ordinary_partner}
           QS.ClockCurve.Curve.{Half.filter,Matched.filter,Half.exclude,Matched.exclude,Full.exclude,exclude}
           QS.ClockCurveExclusion.proof QS.ClockCurveExclusion_witness.proof
           QS.ClockCurve.Curve.UnitPlace.Sample.mid_false
           QS.ClockCurve.Curve.OrdinaryPole.Series.Probe.Has.pow
           QS.ClockCurve.Curve.OrdinaryPole.Series.{Indicial,Integral}.{fast_verified,linear_verified}) ;;
  X261:fc8f27f)
    export LEAN_NUM_THREADS=16
    first="$out/../../../X261/pole"
    grep -Fq 'Target checks X261 0e78989' "$first/slurm-33394430.out"
    p=$(sed -n 's|^X261/pole 0e78989[0-9a-f]*, attempt run-33394430-\([0-9]*\)$|\1|p' "$first/slurm-33394430.out" |tail -1)
    [[ $p =~ ^[0-9]+$ ]]
    src="$first/run-33394430-$p/project/lean-pressure"
    cmp "$src/QS/Data/TransverseInvPole.lean" QS/Data/TransverseInvPole.lean
    for part in lib/lean ir; do
      d="$src/.lake/build/$part/QS/Data"
      if compgen -G "$d/TransverseInvPole.*" >/dev/null; then
        mkdir -p ".lake/build/$part/QS/Data"
        cp -a "$d"/TransverseInvPole.* ".lake/build/$part/QS/Data/"
      fi
    done
    names=(QS.Data.TransverseInv{RawNormal,RawArea,RawR43,N,Pole,Isotropic,SignedForms,Weights})
    build_targets "${names[@]}"
    mkdir -p scratch
    rt=(QS.RankTransverse.V.Flow.{val_N31,val_N22,val_L22,val_R43,identity_N}
        QS.RankTransverse.V.{map_poleMd,map_poleN,isoMd,isoN,Signed.hom_N,Signed.top_N,Jet.weightN1_eq})
    {
      echo module
      printf 'import %s\n' "${names[@]}"
      printf '#print axioms %s\n' "${rt[@]}"
    } >scratch/X261Rows.lean
    lake lean scratch/X261Rows.lean |tee "$out/X261-rows.log"
    if grep -Fq 'sorryAx' "$out/X261-rows.log"; then exit 1;fi
    for root in "${rt[@]}"; do grep -Fq "'$root'" "$out/X261-rows.log";done
    bash ../swarm/X261/cluster/targets.sh "$out"
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X261:1c07432)
    export LEAN_NUM_THREADS=16
    bash ../swarm/X261/cluster/targets.sh "$out"
    mkdir -p scratch
    rt=(QS.RankTransverse.V.Fast.Rows.{rowN,moments})
    { echo module; echo 'import QS.Proofs.TransverseAlgTableRows'; printf '#print axioms %s\n' "${rt[@]}"; } >scratch/X261Taylor.lean
    lake lean scratch/X261Taylor.lean |tee "$out/X261-taylor.log"
    for root in "${rt[@]}"; do grep -Fq "'$root'" "$out/X261-taylor.log";done
    if grep -F "'${rt[0]}'" "$out/X261-taylor.log" | grep -Fq sorryAx; then exit 1;fi
    echo "Target checks $lane $revision passed."
    exit 0 ;;
  X251:cddfb51)
    export LEAN_NUM_THREADS=1
    targets=(QS.Lib.ShellDirectionCut QS.Lib.ShellCutCheck)
    roots=(QS.IndependentClock.Shell.CutTest.{sectionJet_gives,fullRank_sound,spans,verified}
           QS.IndependentClock.Shell.Direction.cut_span) ;;
  *) echo "Unregistered target revision $lane $revision" >&2; exit 2 ;;
esac
build_targets "${targets[@]}"
mkdir -p scratch
# The top-level theorem may still depend on other lanes. Inspect these roots directly.
{
  echo module
  printf 'import %s\n' "${targets[@]}"
  if [[ $lane == X225 ]]; then
    echo 'import QS.Proofs.QuarticRigidityHalfPU23'
    echo 'import QS.Proofs.QuarticRigidityHalfPV32'
    echo 'import QS.Proofs.QuarticRigidityHalfBasisC52'
  fi
  printf '#print axioms %s\n' "${roots[@]}"
} >scratch/TargetAxioms.lean
lake lean scratch/TargetAxioms.lean | tee "$out/axioms.log"
if grep -q 'sorryAx' "$out/axioms.log"; then exit 1; fi
for root in "${roots[@]}"; do grep -Fq "'$root'" "$out/axioms.log"; done
if [[ "$lane:${revision:0:7}" == X241:bff4d6b ]]; then
  {
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${partial_roots[@]}"
  } >scratch/LocalOpen.lean
  lake lean scratch/LocalOpen.lean | tee "$out/open.log"
  for root in "${partial_roots[@]}"; do grep -Fq "'$root'" "$out/open.log"; done
  echo "Three additional roots reported separately, expected to depend on open disk tests."
fi
if [[ "$lane:${revision:0:7}" == X214:686cd7b ]]; then
  printf '%s\n' module 'import QS.Proofs.IndependentClockExclusion' \
    '#print axioms QS.IndependentClockExclusion.proof' >scratch/AppliedOpen.lean
  lake lean scratch/AppliedOpen.lean | tee "$out/open.log"
  grep -Fq "'QS.IndependentClockExclusion.proof'" "$out/open.log"
  echo "The top-level proof still depends on open slow projections and statement 27."
fi
if [[ "$lane:${revision:0:7}" == X224:7dd09f0 ]]; then
  partial=(QS.ParticularAlg.{fast_branch,norm_algebraic,regular_algebraic}
           QS.ParticularAlgebraicity.proof)
  {
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${partial[@]}"
  } >scratch/FastPartial.lean
  lake lean scratch/FastPartial.lean | tee "$out/open.log"
  for root in "${partial[@]}"; do grep -Fq "'$root'" "$out/open.log"; done
  echo "Four downstream roots reported separately due to inherited dependencies."
fi
if [[ "$lane:${revision:0:7}" == X228:4ab8ae0 ]]; then
  partial=(QS.PressurePlace.Orbit.no_linear QS.ParticularPlaces.proof)
  {
    echo module
    printf 'import %s\n' QS.Proofs.{ParticularPlaceTilts,ParticularPlaces,PlaceAffineChecks}
    printf '#print axioms %s\n' "${partial[@]}"
  } >scratch/AffinePartial.lean
  lake lean scratch/AffinePartial.lean | tee "$out/open.log"
  for root in "${partial[@]}"; do grep -Fq "'$root'" "$out/open.log"; done
  echo "Two downstream roots reported separately due to inherited dependencies."
fi
if [[ "$lane:${revision:0:7}" == X238:eb1cfa2 ]]; then
  printf '%s\n' module 'import QS.Proofs.IndependentClockDimension' \
    '#print axioms QS.IndependentClockDimension.proof' >scratch/LinkOpen.lean
  lake lean scratch/LinkOpen.lean | tee "$out/open.log"
  grep -Fq "'QS.IndependentClockDimension.proof'" "$out/open.log"
  echo "The top-level proof uses an earlier version of cut_span on this branch."
fi
echo "Target checks $lane $revision passed."
