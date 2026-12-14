#!/usr/bin/env bash
# Start a committed pressure lane and, after a statement lane, its fresh review.
# Usage: pressure_lane.sh X171 (statements) or pressure_lane.sh M190 (proofs).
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
pattern="worktree, (Astra|Opus) xhigh, (0-3|4-7|8-11|12-15), ([1-9]) GB [|] [^|]+, ([1-5]) h [|] RUNNING[.]"
[[ $row =~ $pattern ]] || fail 'check launch row'
model=${BASH_REMATCH[1]}
cores=${BASH_REMATCH[2]}
mem=${BASH_REMATCH[3]}
hours=${BASH_REMATCH[4]}
[[ $id == X* && $model == Astra || $id == M* && $model == Opus ]] || fail 'check model'
[[ ! -e $wt && ! -e $s/$id.pid && ! -e $s/$id.worktree && ! -e $s/$id.stop ]] || fail 'use resume for an existing lane'
active=$(swarm/sw status --tsv | awk -v id="$id" '$1!=id && $3!="ended" {print $1}')
n=0
for peer in $active; do
  n=$((n+1))
  [[ $(cat "$s/$peer.cores") != "$cores" ]] || fail "cores assigned to $peer"
done
(( n < 4 )) || fail 'four lanes already active'
for lock in "$s"/{codex,claude}_referee_[XM]*.lock; do
  peer=${lock##*_}
  peer=${peer%.lock}
  if [[ -f $lock && -f $s/$peer.cores && $(cat "$s/$peer.cores") == "$cores" ]]; then
    flock -n "$lock" true || fail "active review for $peer"
  fi
done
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
mkdir -p "$wt/lean-pressure/.lake"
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
export SW_MEM_GB=$mem
unset CLAUDE_THREAD CLAUDE_RESUME_MSG CODEX_THREAD CODEX_RESUME_MSG
if [[ $model == Astra ]]; then
  export CODEX_MEM_GB=$mem CODEX_HOURS=$hours CODEX_MODEL=gpt-6.3-astra CODEX_EFFORT=xhigh
  export CODEX_RULES=rules/lean/STATEMENT_LANE.md CODEX_WORKTREE="$wt"
  setsid nohup bash -c '
    set -eu
    id=$1
    swarm/ORCH/codex_lane.sh "$id" "$2" 3
    test ! -e "swarm/.state/$id.stop"
    test -s "$CODEX_WORKTREE/swarm/$id/result.md"
    exec swarm/ORCH/pressure_review.sh "$id"
  ' pressure "$id" "$cores" 8>&- </dev/null >"$s/$id.launcher.log" 2>&1 &
  pid=$!
  echo "$pid" > "$s/$id.pid"
  log=$s/codex_$id.log
else
  export CLAUDE_MEM_GB=$mem CLAUDE_HOURS=$hours CLAUDE_MODEL=claude-opus-5-5 CLAUDE_EFFORT=xhigh
  export CLAUDE_RULES=rules/lean/PROOF_LANE.md CLAUDE_WORKTREE="$wt"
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
