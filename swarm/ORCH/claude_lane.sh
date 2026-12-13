#!/usr/bin/env bash
# Run a Claude Code lane in this checkout or a worktree (orchestrator only).
#   CLAUDE_HOURS=4 CLAUDE_MEM_GB=3 swarm/ORCH/claude_lane.sh M178 4-7 3
#   CLAUDE_THREAD=$(cat swarm/.state/M178.thread) CLAUDE_RESUME_MSG=<file> ...same command...
# As in codex_lane.sh, max_turns counts whole agent turns, not individual tool calls.
# Defaults: opus xhigh, one turn, no external deadline. Optional CLAUDE_HOURS accepts
# decimal hours or minutes (90m). CLAUDE_GRACE_MIN and CLAUDE_FINAL_MIN default to 15.
# CLAUDE_WORKTREE and CLAUDE_RULES select another checkout and its rules (e.g. Lean).
# Logs and PID, cores, session UUID (.thread), last message and stop file are in the
# launch checkout's swarm/.state. See HOWTO.md for the paired research/referee launch.
set -euo pipefail
umask 077
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
fail() { echo "claude_lane: $*" >&2; exit 2; }
[[ $# -ge 2 && $# -le 3 ]] || fail "usage: claude_lane.sh MNNN <cores> [max_turns]"
id=$1 cores=$2 max=${3:-1}
[[ $id =~ ^M[1-9][0-9]{0,2}$ ]] || fail "Claude lanes are M1..M999"
[[ $cores =~ ^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$ ]] && taskset -c "$cores" true || fail "invalid cores"
[[ $max =~ ^[1-9][0-9]*$ ]] || fail "max_turns must be positive"

wt=$(cd "${CLAUDE_WORKTREE:-$PWD}" && pwd -P) || fail "invalid CLAUDE_WORKTREE"
rules=${CLAUDE_RULES:-rules/LANE.md}
lane=swarm/$id
[[ -f $wt/$rules ]] || fail "missing $rules in $wt"
brief=$lane/BRIEF.md
[[ -f $wt/$brief ]] || brief=$lane/MISSION.md
[[ -f $wt/$brief ]] || fail "missing $lane/BRIEF.md in $wt"
gitdir=$(git -C "$wt" rev-parse --path-format=absolute --git-common-dir) || fail "expected a Git checkout"

model=${CLAUDE_MODEL:-opus}
effort=${CLAUDE_EFFORT:-xhigh}
mem=${CLAUDE_MEM_GB:-}
hours=${CLAUDE_HOURS:-}
grace=${CLAUDE_GRACE_MIN:-15}
final=${CLAUDE_FINAL_MIN:-15}
thread=${CLAUDE_THREAD:-}
message=${CLAUDE_RESUME_MSG:-}
[[ $effort =~ ^(low|medium|high|xhigh|max)$ ]] || fail "invalid CLAUDE_EFFORT"
[[ $grace =~ ^(0|[1-9][0-9]*)$ && $final =~ ^[1-9][0-9]*$ ]] || fail "invalid grace or final minutes"
[[ -z $thread || $thread =~ ^[[:xdigit:]]{8}(-[[:xdigit:]]{4}){3}-[[:xdigit:]]{12}$ ]] || fail "invalid CLAUDE_THREAD"
[[ -z $message || ( -n $thread && -s $message ) ]] || fail "CLAUDE_RESUME_MSG needs a thread and nonempty file"
cap=()
if [[ -n $mem ]]; then
  [[ $mem =~ ^[1-9][0-9]*$ ]] || fail "CLAUDE_MEM_GB must be whole GB"
  cap=(systemd-run --user --scope --quiet --slice=swarm.slice -p "MemoryMax=${mem}G" -p MemorySwapMax=0 -p OOMPolicy=continue)
  export SW_MEM_GB=$mem
fi
hard=0 limit=""
if [[ -n $hours ]]; then
  [[ $hours =~ ^[0-9]+(\.[0-9]+)?m?$ ]] || fail "CLAUDE_HOURS takes hours (1.5) or minutes (90m)"
  seconds=$(awk -v t="$hours" 'BEGIN { printf "%d", t * (t ~ /m$/ ? 60 : 3600) }')
  (( seconds > 0 )) || fail "time limit must be at least one second"
  deadline=$(( $(date +%s) + seconds ))
  hard=$(( deadline + grace * 60 ))
  limit=" Your deadline is $(date -d "@$deadline" '+%Y-%m-%d %H:%M:%S %Z'). The turn stops $grace minutes later."
fi

# Keep the caller's session, hooks and agent tools out of the lane. The common Git
# directory may be outside the worktree. swarm/sw sync needs it for lane commits.
for name in ${!CLAUDE@}; do unset "$name"; done
export SW_CORES=$cores SW_MODEL="Claude ${model^}"
if [[ $model == claude-fable-5-2 ]]; then export SW_MODEL="Claude Fable 5.2"; fi
settings=$(jq -cn --arg git "$gitdir" '{
  sandbox: {enabled:true, failIfUnavailable:true, autoAllowBashIfSandboxed:true,
            allowUnsandboxedCommands:false, filesystem:{allowWrite:[$git]}},
  permissions:{blockReadsOutsideWorkingDirectories:true}
}')
cfg=(--model "$model" --effort "$effort" --output-format stream-json --verbose
     --safe-mode --strict-mcp-config --settings "$settings" --permission-mode dontAsk
     --tools 'Bash,Read,Edit,Write,Glob,Grep,WebSearch,WebFetch'
     --allowedTools 'Read Glob Grep Edit(./**) Write(./**) Bash WebSearch WebFetch')
next="Continue lane $id from $lane/NOTES.md and $lane/INBOX.md under $rules. Check your previous runs."
[[ -z $message ]] || message=$(cat "$message")
first="You are lane $id of the quasisymmetry swarm, running non-interactively. Before running commands, \
use the Read tool to read $rules and $brief. Then work as directed. Use cores $cores${mem:+ and $mem GB}. Decide independently \
and record your work. Finish any runs before returning."
if [[ $rules != rules/LANE.md ]]; then
  limit=" When done, at the time limit or on a stop request, write $lane/result.md as directed by $rules.$limit"
fi

s=$PWD/swarm/.state
mkdir -p "$s"
base=$s/claude_$id
exec 9>"$base.lock"
flock -n 9 || fail "$id already has a running launcher"
printf '%s\n' "$cores" > "$s/$id.cores"
echo "$$" > "$s/$id.pid"
turn=0
log() { printf '%s %s\n' "$(date '+%m-%d %H:%M:%S')" "$*" >> "$base.log"; }
trap 'log "launcher exits after $turn turns (rc $?)"' EXIT
finished() { [[ -s $wt/$lane/result.md ]]; }
paused() { grep -m1 '[^[:space:]]' "$s/$id.last.md" | grep -qiE '^[^[:alnum:]]*PAUSED([^[:alnum:]]|$)'; }

# Read just this invocation's events. A killed turn can leave a partial JSON line.
read_result() {
  python3 - "$base.jsonl" "$1" "$s/$id.last.md" <<'PY'
import json, sys
events, offset, last = sys.argv[1:]
result, model = None, "unknown"
with open(events, "rb") as stream:
    stream.seek(int(offset))
    for line in stream:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "system" and event.get("subtype") == "init":
            model = event.get("model", model)
        if event.get("type") == "result":
            result = event
if result is None:
    sys.exit(1)
with open(last, "w") as out:
    print(result.get("result") or "", file=out)
print("model %s, %s, %s turns, %s ms, %s USD" % (
    model, result.get("subtype"), result.get("num_turns"),
    result.get("duration_ms"), result.get("total_cost_usd")))
sys.exit(int(bool(result.get("is_error"))))
PY
}

run_turn() {
  local prompt=$1 seconds=$2 mode=--resume offset rc=0 usage
  local -a timer=()
  if [[ -z $thread ]]; then
    mode=--session-id
    thread=$(uuidgen) || fail "could not create a session ID"
  fi
  echo "$thread" > "$s/$id.thread"
  : > "$s/$id.last.md"
  offset=$(stat -c %s "$base.jsonl" 2>/dev/null || echo 0)
  if (( seconds > 0 )); then timer=(timeout -k 60 "$seconds"); fi
  log "turn $turn $mode ($model $effort, cores $cores${mem:+, ${mem}G}${hours:+, limit $hours}, $rules)"
  ( cd "$wt" && exec "${cap[@]}" taskset -c "$cores" "${timer[@]}" claude -p "$prompt" "${cfg[@]}" "$mode" "$thread" ) \
    9>&- </dev/null >> "$base.jsonl" 2>> "$base.err" || rc=$?
  if ! usage=$(read_result "$offset" 2>> "$base.err"); then
    if (( rc == 0 )); then rc=1; fi
  fi
  log "turn $turn ended: rc $rc, ${usage:-missing result event, check claude_$id.err}"
  return "$rc"
}

quick=0
while (( turn < max )); do
  if finished; then log "result.md present"; exit 0; fi
  if [[ -e $s/$id.stop ]]; then log "stop file present: paused"; exit 0; fi
  start=$(date +%s)
  remaining=0
  if (( hard )); then
    remaining=$((hard - start))
    if (( remaining <= 0 || (turn > 0 && remaining <= 60) )); then break; fi
  fi
  turn=$((turn + 1))
  prompt=$next
  if [[ -z $thread ]]; then prompt=$first
  elif [[ -n $message && $turn == 1 ]]; then prompt=$message
  fi
  rc=0
  run_turn "$prompt$limit" "$remaining" || rc=$?
  if (( rc == 124 && hard )); then log "time limit plus grace reached"; break; fi
  if (( rc != 0 )); then exit "$rc"; fi
  if [[ -e $s/$id.stop ]]; then log "stop file present: paused"; exit 0; fi
  if paused; then log "PAUSED: resume with CLAUDE_THREAD and CLAUDE_RESUME_MSG"; exit 0; fi
  if finished; then log "result.md present"; exit 0; fi
  if (( $(date +%s) - start < 120 )); then quick=$((quick + 1)); else quick=0; fi
  if (( quick >= 2 )); then log "two quick turns without a result"; exit 1; fi
done
if [[ -n $thread && ! -e $s/$id.stop ]] && ! finished; then
  log "final turn: asking for result.md"
  turn=$((turn + 1))
  run_turn "Wrap up lane $id now. Write $lane/result.md with the results so far under $rules. Start no new runs. You have $final minutes." "$(( final * 60 ))"
  if ! finished && ! paused; then log "missing result.md after final turn"; exit 1; fi
fi
