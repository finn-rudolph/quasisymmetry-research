#!/usr/bin/env bash
# X334, cached build and axiom checks. Use the same private build in both stages.
set -euo pipefail
stage=${2:-A}
[[ $stage == A || $stage == B || $stage == P5 ]]
targets=(QS.Lib.ClockCurveExclusionFrameEnd QS.Lib.ClockCurveExclusionUnit QS.Lib.ClockDiskInputIncrements)
roots=(QS.ClockCurve.reduce_at QS.ClockCurve.Curve.{ZeroFrame.regular_modes,EndPlace.not_unit,base_five_columns})
if [[ $1 == --small ]]; then
    out=$PWD/lean-pressure/scratch
    mkdir -p "$out"
    export SW_MEM_GB=4 LEAN_NUM_THREADS=1
    run=(swarm/sw lean-pressure X334)
else
    rev=$1
    [[ $rev =~ ^[0-9a-f]{40}$ ]]
    archive=$PWD/../in/ORCH-X334-$rev.tar
    test "$(git get-tar-commit-id < "$archive")" = "$rev"
    donor=$HOME/orcd/pool/orch/out/ORCH/checkM282/run-33884030-0/project/lean-pressure
    grep -qx '  PASS' "$PWD/../out/ORCH/checkM282/run-33884030-0/check.log"
    # One writer. Lake validates the cached results even on a restart or a follow-up revision.
    out=$HOME/orcd/pool/orch/out/X334/merge1
    mkdir -p "$out/project" "$out/tmp"
    export TMPDIR=$out/tmp
    exec 9>"$out/lock"
    flock -n 9 || { echo 'X334 project busy'; exit 3; }
    tar -xf "$archive" -C "$out/project"
    cd "$out/project/lean-pressure"
    for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$donor/$f" "$f"; done
    mkdir -p .lake scratch
    if [[ ! -L .lake/packages ]]; then ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages; fi
    if [[ ! -d .lake/build ]]; then
        mkdir -p .lake/incoming
        cp -a "$donor/.lake/build" .lake/incoming/
        mv .lake/incoming/build .lake/build
    fi
    export PATH="$HOME/.elan/bin:$PATH"
    export LEAN_NUM_THREADS=${SLURM_CPUS_PER_TASK:-16}
    echo "X334 $rev $stage $LEAN_NUM_THREADS threads"
    run=()
    if [[ $stage == A ]]; then
        # The maximal cheap descendants printed by imports.py at 689a874.
        targets=(
            QS.Lib.ClockCurveExclusionUnit
            QS.Lib.ClockDiskInputIncrements
            QS.Lib.ClockCurveExclusionFourth
            QS.Data.ClockHarmonicMatchedFour
            QS.Data.ClockProfileSteps
            QS.Lib.ClockBoundedApply
            QS.Lib.ClockCurveBranchExpand
            QS.Lib.ClockCurveBranchLate
            QS.Lib.ClockCurveExclusionFrameEnd
            QS.Lib.ClockCurveExclusionMissing
            QS.Lib.ClockCurveExclusionMixedRate
            QS.Lib.ClockCurveExclusionRates
            QS.Lib.ClockCurveExclusionShiftEnd
            QS.Lib.ClockCurveExclusionSlowEnd
            QS.Lib.ClockCurveExclusionTwoLines
            QS.Lib.ClockDivergentApply
            QS.Lib.ClockEndBalanceBoundedCore
            QS.Lib.ClockEndBalanceCoupledLarge
            QS.Lib.ClockEndBalanceFifth
            QS.Lib.ClockEndBalanceFullLarge
            QS.Lib.ClockEndBalanceInner
            QS.Lib.ClockEndBalanceInnerLarge
            QS.Lib.ClockEndBalanceMatchedPrecision
            QS.Lib.ClockEndBalanceMiddleRows
            QS.Lib.ClockEndBalanceOpposite
            QS.Lib.ClockEndBalanceSlowLast
            QS.Lib.ClockHarmonicFinish
            QS.Lib.ClockMixedPoleReduction
            QS.Lib.ClockOrdinaryPoleCombo
            QS.Lib.ClockOrdinaryPoleComboCheck
            QS.Lib.ClockOrdinaryPoleDivergent
            QS.Lib.ClockOrdinaryPoleIndicialCheck
            QS.Lib.ClockOrdinaryPoleIndicialRoots
            QS.Lib.ClockOrdinaryPoleIntegerRows
            QS.Lib.ClockOrdinaryPoleLinearCheck
            QS.Lib.ClockOrdinaryPoleSignedCheck
            QS.Lib.ClockOrdinaryPoleTable
            QS.Lib.ClockPhaseBranches
            QS.Lib.ClockRationalProjectionNonreal
            QS.Lib.ClockRationalProjectionReal
            QS.Lib.ClockSpinCommon
            QS.Lib.ClockSpinEstimates
            QS.Lib.ClockSylvesterSound
            QS.Lib.ClockUnitPlaceChecks
            QS.Lib.ClockUnitPlaceEnd
            QS.Lib.ClockUnitPlaceLiftChecks
            QS.Lib.ClockZeroPlaceConclusion
            QS.Lib.ClockZeroPlaceInitialChecks
            QS.Proofs.ClockDiskInputFive
            QS.Proofs.ClockProfileCached
        )
        roots+=(QS.ClockCurve.Curve.{four_rows,five_input,Harmonic.half_end,Harmonic.matched_end})
    elif [[ $stage == B ]]; then
        targets=("${targets[@]}" QS.Proofs.{QuarticRigidity,ClockCurveExclusion,CubicFirstExclusion,PressureP6Rigidity})
        roots+=(QS.{QuarticRigidity,ClockCurveExclusion,CubicFirstExclusion,PressureP6Rigidity}.proof)
    else
        targets=(QS.Proofs.{EarlyPairConic,CubicPairConic,CubicFirstConic})
        roots=(QS.{EarlyPairConic,CubicPairConic,CubicFirstConic}.proof)
    fi
fi
tag=X334-$stage-${SLURM_JOB_ID:-small}-${SLURM_RESTART_COUNT:-0}
log=$out/$tag.log
if [[ $1 == --small ]]; then
    /usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "${run[@]}" lake build "${targets[@]}" >"$log" 2>&1
else
    if [[ $stage == B ]]; then build=(lake build); else build=(lake build "${targets[@]}"); fi
    # Sample our own Lake workers. Record maximum VmHWM, elapsed and CPU seconds,
    # including work in progress. Lake's log gives the completed modules and wall times.
    python3 - "$out/$tag.tsv" "${build[@]}" >"$log" 2>&1 <<'PY' || { tail -100 "$log"; exit 1; }
import os, re, subprocess, sys
from pathlib import Path
p = subprocess.Popen(sys.argv[2:])
hz = os.sysconf('SC_CLK_TCK')
stats = {}
with open(sys.argv[1], 'w', buffering=1) as f:
    print('pid\tmodule\twall_s\tcpu_s\tpeak_KiB', file=f)
    while p.poll() is None:
        now = float(Path('/proc/uptime').read_text().split()[0])
        for child in Path('/proc').glob('[0-9]*'):
            try:
                raw = (child/'stat').read_text().split()
                if int(raw[3]) != p.pid or raw[1] != '(lean)':
                    continue
                args = (child/'cmdline').read_bytes().split(b'\x00')
                mod = next((os.path.basename(x).decode() for x in args if x.endswith(b'.lean')), '')
                peak = re.search(r'VmHWM:\s+(\d+)', (child/'status').read_text())
                if not mod or not peak:
                    continue
                wall = now - int(raw[21])/hz
                cpu = (int(raw[13])+int(raw[14]))/hz
                pid = raw[0]
                if int(wall)//30 > stats.get(pid, -1) or wall >= 30:
                    print(pid, mod, round(wall, 1), round(cpu, 1), peak[1], sep='\t', file=f)
                    stats[pid] = int(wall)//30
            except (OSError, ValueError, IndexError):
                continue
        try:
            p.wait(timeout=2)
        except subprocess.TimeoutExpired:
            pass
sys.exit(p.returncode)
PY
fi
tail -5 "$log"
{
    echo module
    printf 'import %s\n' "${targets[@]}"
    printf '#print axioms %s\n' "${roots[@]}"
} >"$out/X334Axioms.lean"
if [[ $1 != --small ]]; then cp "$out/X334Axioms.lean" scratch/; fi
"${run[@]}" lake lean scratch/X334Axioms.lean >"$out/$tag-axioms.log" 2>&1 ||
    { tail -80 "$out/$tag-axioms.log"; exit 1; }
for t in "${roots[@]}"; do grep -F "'$t'" "$out/$tag-axioms.log"; done
if grep -q sorryAx "$out/$tag-axioms.log"; then exit 1; fi
echo "X334 $1 $stage passed"
