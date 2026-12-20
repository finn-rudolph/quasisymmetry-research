#!/usr/bin/env bash
# Start a committed pressure lane. The brief identifies statements or proofs.
# Usage: pressure_lane.sh X187. Claude lanes (Opus, Fable 5.2) require PRESSURE_ALLOW_CLAUDE=1.
# Effort: xhigh, or persistent for Astra (row `worktree, Astra persistent, ...`).
set -euo pipefail
umask 077
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
fail() { echo "$*" >&2; exit 1; }
id=${1:?usage: pressure_lane.sh XNNN or MNNN}
[[ $id =~ ^[XM][1-9][0-9]*$ && $(git branch --show-current) == swarm ]] || fail 'check branch and ID'
s=swarm/.state
reg=rounds/$(cat rounds/CURRENT)/LANES.md
brief=swarm/$id/BRIEF.md
wt=$HOME/Code/mhd_wt/$id
exec 8>"$s/launch_research.lock"
flock -n 8 || fail 'another launch in progress'
for f in "$reg" "$brief"; do
  git cat-file -e "HEAD:$f" && git diff --quiet HEAD -- "$f" || fail "check committed $f"
done
row=$(grep "^| $id |" "$reg")
pattern="worktree, (Astra|Opus|Fable 5[.]2) (xhigh|persistent), ([0-9]+-[0-9]+), ([1-9]) GB [|] [^|]+, ([1-5]) h [|] RUNNING[.]"
[[ $row =~ $pattern ]] || fail 'check launch row'
model=${BASH_REMATCH[1]}
effort=${BASH_REMATCH[2]}
cores=${BASH_REMATCH[3]}
mem=${BASH_REMATCH[4]}
hours=${BASH_REMATCH[5]}
[[ $effort == xhigh || $model == Astra ]] || fail 'persistent is an Astra effort'
[[ $id == X* && $model == Astra || $id == M* && $model != Astra ]] || fail 'check model'
case "$(head -n 1 "$brief")" in
  "# Lean proof lane $id"[:\ ]*) rules=rules/lean/PROOF_LANE.md ;;
  "# Lean statement lane $id"[:\ ]*) rules=rules/lean/STATEMENT_LANE.md ;;
  *) fail "check proof or statement heading for $id" ;;
esac
if [[ $model != Astra ]]; then
  [[ ${PRESSURE_ALLOW_CLAUDE:-0} == 1 ]] || fail 'set PRESSURE_ALLOW_CLAUDE=1 for a Claude lane'
  [[ $model == Opus && $rules == rules/lean/PROOF_LANE.md || $model == Fable* ]] ||
    fail 'Opus only for proof lanes'
fi
[[ ! -e $wt && ! -e $s/$id.pid && ! -e $s/$id.worktree && ! -e $s/$id.stop ]] || fail 'use resume for an existing lane'
swarm/ORCH/check_lane_slot.sh "$id" "$cores"
# The reviewer and Opus run with no read access to the user's home directory.
# Resolve the pinned version before starting and copy only that toolchain.
lake=$(cd lean-pressure && "$HOME/.elan/bin/elan" which lake)
[[ $lake == */bin/lake && -x $lake && -x ${lake%/lake}/lean ]] || fail 'missing Lean toolchain'
git diff --quiet HEAD -- lean-pressure/lean-toolchain || fail 'uncommitted toolchain change'
sha=$(git rev-parse HEAD)
git worktree add -q -b "$id" "$wt" "$sha"
echo "$sha" > "$s/$id.startsha"
echo "$wt" > "$s/$id.worktree"
echo "$cores" > "$s/$id.cores"
mkdir -p "$wt/lean-pressure/.lake" "$wt/swarm/.state"
cp "$s/$id.cores" "$wt/swarm/.state/$id.cores"
# Share only empty lock files. Each worktree keeps private build outputs.
for lock in pressure-check.lock pressure-slot-{audit,queue,1,2,3}.lock; do
  touch "$s/$lock"
  ln "$s/$lock" "$wt/swarm/.state/$lock"
done
cp -a --reflink=always "${lake%/bin/lake}" "$wt/lean-pressure/.lake/toolchain"
# Preserve the project Python environment inside the worktree. The main
# checkout's venv/lib link points outside the worker's readable directory.
if [[ -x $s/claude-python/venv/bin/python ]]; then
  dest="$wt/swarm/.state/claude-python"
  mkdir -p "$dest/venv"
  cp -a --reflink=always "$s/claude-python/runtime" "$dest/"
  cp -a --reflink=always "$s/claude-python/venv/bin" "$dest/venv/"
  cp -a --reflink=always "$(realpath "$s/claude-python/venv/lib")" "$dest/venv/lib"
  sed "s|^home = .*|home = $dest/runtime/bin|" "$s/claude-python/venv/pyvenv.cfg" > "$dest/venv/pyvenv.cfg"
fi
cp -a --reflink=always lean-pressure/.lake/packages "$wt/lean-pressure/.lake/"
if [[ -d lean-pressure/.lake/build ]]; then
  cp -a --reflink=always lean-pressure/.lake/build "$wt/lean-pressure/.lake/"
fi
date +%s > "$s/$id.last"
export SW_MEM_GB=$mem SW_CORES=$cores
unset CLAUDE_THREAD CLAUDE_RESUME_MSG CODEX_THREAD CODEX_RESUME_MSG
if [[ $model == Astra ]]; then
  export CODEX_MEM_GB=$mem CODEX_HOURS=$hours CODEX_MODEL=gpt-6.3-astra CODEX_EFFORT=$effort
  export CODEX_RULES="$rules" CODEX_WORKTREE="$wt"
  setsid nohup bash -c '
    set -eu
    id=$1
    swarm/ORCH/codex_lane.sh "$id" "$2" 3
    test ! -e "swarm/.state/$id.stop"
    test -s "$CODEX_WORKTREE/swarm/$id/result.md"
    if [[ $CODEX_RULES == rules/lean/STATEMENT_LANE.md && ${PRESSURE_ALLOW_CLAUDE:-0} == 1 ]]; then
      exec swarm/ORCH/pressure_review.sh "$id"
    fi
  ' pressure "$id" "$cores" 8>&- </dev/null >"$s/$id.launcher.log" 2>&1 &
  pid=$!
  echo "$pid" > "$s/$id.pid"
  log=$s/codex_$id.log
else
  claude_model=claude-opus-5-5
  [[ $model == Opus ]] || claude_model=claude-fable-5-2
  export CLAUDE_MEM_GB=$mem CLAUDE_HOURS=$hours CLAUDE_MODEL=$claude_model CLAUDE_EFFORT=xhigh
  export CLAUDE_RULES="$rules" CLAUDE_WORKTREE="$wt"
  setsid nohup swarm/ORCH/claude_lane.sh "$id" "$cores" 3 8>&- </dev/null >"$s/$id.launcher.log" 2>&1 &
  pid=$!
  log=$s/claude_$id.log
fi
for i in {1..20}; do
  [[ -s $log ]] && break
  kill -0 "$pid" 2>/dev/null || break
  sleep 1
done
[[ -s $log ]] || fail "check $s/$id.launcher.log"
tail -1 "$log"
