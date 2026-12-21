#!/usr/bin/env bash
# Referee replay of X324 in a shadow copy (git archive of HEAD), against the FROZEN statement modules.
# Differences from the lane's replay_all.sh: the lane's ConicFifthValues.lean and the bundled
# scratch/FifthDraft.lean are replaced by shims that import QS.Defs.ConicFifthValues and
# QS.Statements.{ConicFifthSlots,FullSpeedTest,HalfSpeedTest} as compiled from lean-pressure.
# Third part: what does not depend on FifthStage14 (killed at the 3 GB cap). Continue on failure.
set -uo pipefail
ROOT=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
T=/tmp/claude-1000/s/540343430912/scratchpad/tree
L=$T/swarm/X324
LOG=$ROOT/swarm/X324/review/replay_shadow3.log
: > "$LOG"
mkdir -p "$L/scratch"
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
      note "FAIL lean $m (continuing)"; grep -v '^\[sw\]' "$log" | head -10 >> "$LOG"; continue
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
# Third part: the modules of the lower and source stages that do not depend on FifthStage14.
lean FifthSeed2 FifthStage2{2,3,4}
py emit_source
lean FifthSourceJet FifthAngles FifthSrc1{Raw,Profiles,Particular,Wave,Finish} \
  FifthSrc2{Raw,Profiles,Particular,Wave,Finish}
note "END third part"
