#!/usr/bin/env bash
# Start one new main-checkout research lane and its fresh Astra xhigh referee.
# The orchestrator checks the brief, reserves the cores and commits the launch row first.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
fail() { echo "$*" >&2; exit 1; }
[[ $# == 1 && $1 =~ ^[XM][1-9][0-9]{0,2}$ ]] || fail "usage: launch_research.sh XNNN|MNNN"
id=$1
agent=codex
[[ $id == M* ]] && agent=claude
s=swarm/.state
reg=rounds/$(cat rounds/CURRENT)/LANES.md
[[ $(git branch --show-current) == swarm ]] || fail "expected branch swarm"
exec 8>"$s/launch_research.lock"
flock -n 8 || fail "another launch in progress"
for f in "$reg" "swarm/$id/BRIEF.md" "swarm/$id/BRIEF_NOTES.md"; do
  [[ -s $f ]] && git cat-file -e "HEAD:$f" && git diff --quiet HEAD -- "$f" || fail "check committed $f"
done
for f in swarm/"$id"/{NOTES.md,result.md,REVIEW.md} "$s/$id".{stop,pid} "$s/${agent}_$id".{log,jsonl} "$s/codex_referee_$id".{log,jsonl}; do
  [[ ! -e $f ]] || fail "existing $f, check before resuming"
done
cores=$(cat "$s/$id.cores")
[[ $cores =~ ^([0-9]+-[0-9]+)$ ]] || fail "unexpected core block"
row=$(grep -F "| $id |" "$reg")
[[ $row == "| $id |"* && $row == *" | RUNNING."* ]] || fail "missing launch row"
pattern="repository, (Astra|Opus|Fable|Fable 5[.]2|Sonnet) (xhigh|persistent|max), $cores, ([1-9]) GB, cluster [|] [^|]*, ([1-9]) h [|]"
[[ $row =~ $pattern ]] || fail "check setup, cores and time limit"
model=${BASH_REMATCH[1]}
effort=${BASH_REMATCH[2]}
mem=${BASH_REMATCH[3]}
hours=${BASH_REMATCH[4]}
# Over 5 h only with the user's go for this lane, given as LAUNCH_LONG_OK=<ID>.
(( hours <= 5 )) || [[ ${LAUNCH_LONG_OK:-} == "$id" ]] || fail "over 5 h needs the user's go: LAUNCH_LONG_OK=$id"
# The referee waits for the lane: its limit plus two hours for grace, final turn and pauses, at least 6 h.
export REFEREE_WAIT_H=$(( hours + 2 > 6 ? hours + 2 : 6 ))
if [[ $agent == codex ]]; then
  [[ $model == Astra ]] || fail "X lanes require Astra"
  [[ $effort != max ]] || fail "Astra supports xhigh or persistent here"
else
  [[ $model != Astra ]] || fail "M lanes require Claude"
  [[ $effort == xhigh || $effort == max ]] || fail "M lanes require xhigh or max"
fi
swarm/ORCH/check_lane_slot.sh "$id" "$cores"
# The reviewer always uses Codex, including for a Claude lane.
export CODEX_MEM_GB=$mem SW_MEM_GB=$mem
if [[ $agent == codex ]]; then
  export CODEX_HOURS=$hours CODEX_MODEL=gpt-6.3-astra CODEX_EFFORT=$effort
  unset CODEX_WORKTREE CODEX_RULES CODEX_RESUME_MSG CODEX_THREAD
else
  export CLAUDE_MEM_GB=$mem CLAUDE_HOURS=$hours CLAUDE_MODEL=${model,,} CLAUDE_EFFORT=$effort
  if [[ $model == "Fable 5.2" ]]; then export CLAUDE_MODEL=claude-fable-5-2; fi
  unset CLAUDE_WORKTREE CLAUDE_RULES CLAUDE_RESUME_MSG CLAUDE_THREAD
fi
date +%s > "$s/$id.last"
setsid nohup "swarm/ORCH/${agent}_lane.sh" "$id" "$cores" 3 8>&- </dev/null >"$s/$id.launcher.log" 2>&1 &
pid=$!
echo "$pid" > "$s/$id.pid"
for i in {1..20}; do
  [[ -s $s/${agent}_$id.log ]] && break
  kill -0 "$pid" 2>/dev/null || break
  sleep 1
done
[[ -s $s/${agent}_$id.log ]] || fail "check $s/$id.launcher.log"
tail -1 "$s/${agent}_$id.log"
# Referees run on Opus by default (the user, 20 Dec): the orchestrator starts a fresh Opus referee when the lane
# ends. REFEREE=astra queues the older automatic Astra xhigh referee.
if [[ ${REFEREE:-opus} != astra ]]; then
  echo "referee: fresh Opus referee from the orchestrator when $id ends"
  exit 0
fi
base=$s/codex_referee_$id
setsid nohup swarm/ORCH/codex_referee.sh "$id" 8>&- </dev/null >>"$base.launch" 2>&1 &
refpid=$!
sleep 2
kill -0 "$refpid" 2>/dev/null || fail "check $base.log and $base.launch"
if flock -n "$base.lock" true; then fail "referee lock missing for $id"; fi
tail -1 "$base.log"
