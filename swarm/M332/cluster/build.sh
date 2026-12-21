#!/usr/bin/env bash
# M332: Lake's per-module times before and after the cleanup of 26C, 23F, 23H and 19π, and the axioms after.
# A private copy of ORCH's int-end build; the int-end project is only read. From the cluster checkout root:
#   bash swarm/M332/cluster/build.sh <rev>   M332's revision, archived as ../in/ORCH-M332-<rev>.tar
#   bash swarm/M332/cluster/build.sh --dry   workstation rehearsal of the file handling (lake replaced by echo)
#   bash swarm/M332/cluster/build.sh --axioms <rev>|--dry   only the after tree and the axioms, on the cached builds
# Before: int-end's tree (../in/ORCH-int-end-<base>.tar, the lean-pressure tree of M332's base 4f6e39f), with
# the traces of the modules that M332 changes, retires or rebuilds removed, so Lake rebuilds exactly these.
# After: M332's tree on the same cache. One Lean thread: Lake builds one module at a time.
set -euo pipefail
base=fb9f5b2126563aafe04d87ccfaaea5bb6daecbe7
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
# The 37 modules that change or import a changed module (swarm/M332/tools/affected.py on M332's tree).
mapfile -t AFTER <"$here/after_targets.txt"
RETIRED=(QS.Data.ConicFifthSlotsFull QS.Data.ConicFifthSlotsHalf QS.Proofs.ConicFifthSlotsEval)
BEFORE=("${AFTER[@]}" "${RETIRED[@]}")
ROOTS=(QS.ThirdSpeedExclusion.proof QS.FullSpeedTest.proof QS.HalfSpeedTest.proof QS.ConicFifthSlots.proof
       QS.FullSpeedTest_of QS.HalfSpeedTest_of QS.Conic.p5Rows QS.Conic.eval_unitPoint
       QS.ThirdSpeed.checks4 QS.ThirdSpeed.rawR_check QS.ThirdSpeed.rawS_check
       QS.HalfSpeed.checks2 QS.HalfSpeed.checks3 QS.HalfSpeed.checks4 QS.HalfSpeed.rawQ_check
       QS.HalfSpeed.rawM_check QS.HalfSpeed.rawP_check QS.HalfSpeed.Breg_check)
mode=full
if [[ $1 == --axioms ]]; then mode=axioms; shift; fi
if [[ $1 == --dry ]]; then
    rev=$(git rev-parse HEAD)
    out=$(mktemp -d)
    trap 'rm -rf "$out"' EXIT  # two archives and a tree, about 0.8 GB
    git archive --format=tar "$rev" lean-pressure >"$out/new.tar"
    git archive --format=tar 4f6e39f lean-pressure >"$out/old.tar"
    new=$out/new.tar old=$out/old.tar donor=$PWD/lean-pressure
    mkdir -p "$out/bin" "$out/project/lean-pressure/.lake/build"
    printf '#!/bin/sh\necho lake "$@"\n' >"$out/bin/lake"
    chmod +x "$out/bin/lake"
    export PATH="$out/bin:$PATH"
else
    rev=$1
    [[ $rev =~ ^[0-9a-f]{40}$ ]]
    new=$PWD/../in/ORCH-M332-$rev.tar
    old=$PWD/../in/ORCH-int-end-$base.tar
    test "$(git get-tar-commit-id <"$new")" = "$rev"
    test "$(git get-tar-commit-id <"$old")" = "$base"
    donor=$HOME/orcd/pool/orch/out/ORCH/int-end/project/lean-pressure
    out=$HOME/orcd/pool/orch/out/M332/build
    export PATH="$HOME/.elan/bin:$PATH"
fi
export LEAN_NUM_THREADS=1
proj=$out/project/lean-pressure
log=$out/run-$rev-${SLURM_JOB_ID:-local}-${SLURM_RESTART_COUNT:-0}
mkdir -p "$proj/.lake" "$log" "$out/tmp"
export TMPDIR=$out/tmp
exec 9>"$out/lock"
flock -n 9 || { echo "M332 project busy"; exit 3; }
echo "M332 $mode $rev on ${SLURM_JOB_NODELIST:-$(hostname)}, ${SLURM_CPUS_PER_TASK:-?} cores"

tree() {  # replace the sources, keep .lake and scratch
    find "$proj" -mindepth 1 -maxdepth 1 ! -name .lake ! -name scratch -exec rm -rf {} +
    tar -xf "$1" -C "$out/project"
}
if [[ $mode == full ]]; then tree "$old"; else tree "$new"; fi
for f in lean-toolchain lakefile.toml lake-manifest.json; do cmp "$donor/$f" "$proj/$f"; done
if [[ ! -d $proj/.lake/build ]]; then
    rm -rf "$proj/.lake/incoming"
    mkdir -p "$proj/.lake/incoming"
    cp -a "$donor/.lake/build" "$proj/.lake/incoming/"
    mv "$proj/.lake/incoming/build" "$proj/.lake/build"
fi
if [[ ! -L $proj/.lake/packages ]]; then ln -s "$HOME/lean/mathlib_base/.lake/packages" "$proj/.lake/packages"; fi
cd "$proj"
mkdir -p scratch

timed() {  # timed <tag> lake ...
    local tag=$1
    shift
    /usr/bin/time -f 'wall %e user %U sys %S peak KiB %M' "$@" >"$log/$tag.log" 2>&1 ||
        { tail -60 "$log/$tag.log"; return 1; }
    tail -3 "$log/$tag.log"
}
built() {  # module and Lake's seconds for every Built line
    grep -E '\] Built ' "$log/$1.log" | sed -E 's/.*\] Built ([^ ]+) \((.*)\)$/\1 \2/' >"$log/$1.times" || true
    echo "$1: $(wc -l <"$log/$1.times") modules built"
}

# Before: rebuild exactly the affected modules of int-end's tree. The retired evaluators were never
# built there (no target imports them), so they have no trace and build from scratch. A restart finds
# the traces already removed.
if [[ $mode == full ]]; then
    for m in "${BEFORE[@]}"; do
        rm -f ".lake/build/lib/lean/$(echo "$m" | tr . /).trace"
    done
    timed before lake build "${BEFORE[@]}"
    built before
    tree "$new"
fi

# After: M332's tree on the same cache (in --axioms mode Lake should only replay it).
timed after lake build "${AFTER[@]}"
built after
{
    echo module
    # Proofs import their data privately: name the modules of the auxiliary constants too.
    printf 'import %s\n' QS.Proofs.ThirdSpeedExclusion QS.Proofs.FullSpeedTest QS.Proofs.HalfSpeedTest \
        QS.Proofs.ConicFifthSlots QS.Lib.ConicSlots QS.Data.ThirdSpeedLowerJets QS.Data.ThirdSpeedPivots \
        QS.Data.HalfSpeedLowerJets QS.Data.HalfSpeedPivots
    printf '#print axioms %s\n' "${ROOTS[@]}"
} >scratch/M332Axioms.lean
timed axioms lake lean scratch/M332Axioms.lean
if [[ $1 == --dry ]]; then cat scratch/M332Axioms.lean; ls "$log"; echo "dry run passed (removed $out)"; exit 0; fi
for r in "${ROOTS[@]}"; do grep -F "'$r' depends on axioms" "$log/axioms.log"; done
if grep -q sorryAx "$log/axioms.log"; then echo "M332 $rev: sorryAx"; exit 1; fi
if [[ $mode == axioms ]]; then echo "M332 axioms $rev passed"; exit 0; fi
# Every affected module was rebuilt after, and nothing else.
diff <(cut -d' ' -f1 "$log/after.times" | sort) <(printf '%s\n' "${AFTER[@]}" | sort) || echo "NOTE: rebuilt set differs"
join -a1 -a2 -e - -o 0,1.2,2.2 <(sort "$log/before.times") <(sort "$log/after.times") >"$log/compare.txt"
echo "module before after"
cat "$log/compare.txt"
echo "M332 build $rev passed"
