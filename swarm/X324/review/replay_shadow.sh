#!/usr/bin/env bash
# Referee replay of X324 in a shadow copy (git archive of HEAD), against the FROZEN statement modules.
# Differences from the lane's replay_all.sh: the lane's ConicFifthValues.lean and the bundled
# scratch/FifthDraft.lean are replaced by shims that import QS.Defs.ConicFifthValues and
# QS.Statements.{ConicFifthSlots,FullSpeedTest,HalfSpeedTest} as compiled from lean-pressure.
# Run from the repository root:  bash swarm/X324/review/replay_shadow.sh
set -uo pipefail
ROOT=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
T=/tmp/claude-1000/s/540343430912/scratchpad/tree
L=$T/swarm/X324
LOG=$ROOT/swarm/X324/review/replay_shadow.log
mkdir -p "$L/scratch"
: > "$LOG"
export SW_TIMEOUT=3600
note() { printf '%s %s\n' "$(date +%H:%M:%S)" "$*" | tee -a "$LOG"; }
py() {
  local s=$1 t0=$SECONDS
  if ! swarm/sw run X324 -u "$L/$s.py" > "$L/$s.txt" 2>&1; then
    note "FAIL python $s"; tail -20 "$L/$s.txt" >> "$LOG"; exit 3
  fi
  note "ok python $s $((SECONDS-t0))s | $(tail -1 "$L/$s.txt" | cut -c1-160)"
}
TOP='FifthArithmetic FifthCombined FifthProducts FifthAssembly FifthSparse FifthFromSparse FifthArc FifthHomogeneous FifthAffine FifthDisk FifthClockTerms FifthVelocity FifthBase FifthNull FifthStep FifthStart FifthFromSources FifthAngles FifthSourceJet FifthVerified ConicFifthValues FifthFree FifthLinear FifthSpace FifthColumns FifthResponse FifthPhases FifthTables FifthStencilH FifthStencilL FifthStencilB FifthTransfer'
lean() {
  local m t0 dir log
  for m in "$@"; do
    t0=$SECONDS; dir=$L/scratch
    case " $TOP " in *" $m "*) dir=$L;; esac
    case $m in ConicFifthValues|FifthDraft) dir=$L/shim;; esac
    log=$L/review_${m}.txt
    if ! bash swarm/X324/review/lean1.sh "$dir" "$dir/$m.lean" "$L/scratch/$m.olean" > "$log" 2>&1; then
      note "FAIL lean $m"; grep -v '^\[sw\]' "$log" | head -40 >> "$LOG"; exit 3
    fi
    if grep -Eq 'sorryAx|declaration uses .sorry.|error:' "$log"; then
      note "HOLE lean $m"; head -40 "$log" >> "$LOG"; exit 3
    fi
    note "ok lean $m $((SECONDS-t0))s $(grep -E 'depends on' "$log" | sed 's/depends on axioms://' | tr '\n' ' ' | cut -c1-200)"
  done
}
shims() {
  # Lean module ConicFifthValues and FifthDraft come from these shims; Python keeps reading the lane's text.
  mkdir -p "$L/shim"
  printf 'module\n\npublic import QS.Defs.ConicFifthValues\n' > "$L/shim/ConicFifthValues.lean"
  printf 'module\n\npublic import QS.Statements.ConicFifthSlots\npublic import QS.Statements.FullSpeedTest\npublic import QS.Statements.HalfSpeedTest\npublic import ConicFifthValues\n' > "$L/shim/FifthDraft.lean"
}
cd "$ROOT"
for s in emit_values chain_check adjoint valuation raw_contract factors pole direct_check jet_check; do py $s; done
# emit_values regenerates the lane's ConicFifthValues.lean: compare with HEAD before replacing it by the shim
if git show HEAD:swarm/X324/ConicFifthValues.lean | cmp -s - "$L/ConicFifthValues.lean"; then note "ok regenerated ConicFifthValues.lean equals HEAD"; else note "DIFF regenerated ConicFifthValues.lean"; fi
py prepare_draft
py emit_stencil
shims
lean ConicFifthValues FifthDraft FifthFree FifthLinear FifthSpace FifthColumns FifthResponse FifthPhases FifthTables \
  FifthStencilH FifthStencilL FifthStencilB FifthTransfer
py emit_arithmetic
lean FifthCheck FifthArithmetic FifthSlots2 FifthSumB FifthSlots1 FifthSumH FifthSumL FifthCombined
py emit_products
lean FifthProducts FifthCatalog2 FifthBlock2{C,E,G,J01,J23} FifthBank2 \
  FifthCatalog1 FifthBlock1{C0,C1,C23,E,G,J01,J2,J34} FifthBank1 FifthAssembly
py emit_sparse
lean FifthSparse FifthFromSparse FifthForms2 FifthMatch2{C,E,G,J01,J23} FifthFilters2 \
  FifthForms1 FifthMatch1{C0,C1,C23,E,G,J01,J2,J34} FifthFilters1 FifthArc
py emit_physical
lean FifthHomogeneous FifthEntries FifthActual
py emit_affine
lean FifthAffine FifthDisk FifthClockTerms FifthVelocity FifthMove1{F,W,U,V} FifthFilled1 FifthMove2{F,W,U,V} FifthFilled2 FifthBase
note "PASS shadow replay against the frozen statement"
