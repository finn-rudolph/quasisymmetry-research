#!/usr/bin/env bash
# One fresh referee after a main-checkout research lane finishes.
#   setsid nohup swarm/ORCH/codex_referee.sh X140 </dev/null >/dev/null 2>&1 &
# The PID file belongs to the lane launcher. Never share a lane's cores with its referee.
set -eu
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
id=${1:?usage: codex_referee.sh XNNN or MNNN}
[[ $id =~ ^[XM][1-9][0-9]{0,2}$ ]] || exit 2
mem=${CODEX_MEM_GB:-3}
[[ $mem =~ ^[1-9][0-9]*$ ]] || exit 2
export SW_MEM_GB=$mem
s=swarm/.state
dir=swarm/$id
base=$s/codex_referee_$id
lane_log=$s/codex_$id.log
[[ $id == M* ]] && lane_log=$s/claude_$id.log
exec 9>"$base.lock"
flock -n 9 || { echo "Already watching or reviewing $id" >&2; exit 1; }
log() { printf '%s %s\n' "$(date '+%m-%d %H:%M:%S')" "$*" >> "$base.log"; }
fail() { log "$*"; exit 1; }
[[ -s $dir/BRIEF.md && -s $s/$id.pid && -s $s/$id.cores && -s $lane_log ]] ||
  fail "missing lane brief, PID, cores or log"
[[ ! -e $dir/REVIEW.md && ! -s $base.jsonl ]] || fail "review or previous referee run exists"
echo "$$" > "$base.pid"
log "waiting for $id to finish"

# The lane can write result.md mid-turn. The launcher also exits on a cluster pause
# or a stop request. In that case wait for a resume, including its final wrap-up.
wait_h=${REFEREE_WAIT_H:-6}
[[ $wait_h =~ ^[1-9][0-9]?$ ]] || fail "invalid REFEREE_WAIT_H"
until_time=$((SECONDS + wait_h * 3600))
while :; do
  (( SECONDS < until_time )) || fail "wait expired, check $id manually"
  [[ ! -e $dir/REVIEW.md ]] || fail "review already exists"
  pid=$(cat "$s/$id.pid")
  [[ $pid =~ ^[1-9][0-9]*$ ]] || fail "invalid launcher PID"
  if ! kill -0 "$pid" 2>/dev/null && [[ ! -e $s/$id.stop ]] &&
     [[ $(tail -1 "$lane_log") == *"launcher exits after "* ]] &&
     ! grep -m1 '[^[:space:]]' "$s/$id.last.md" 2>/dev/null | grep -qiE '^[^[:alnum:]]*PAUSED'; then
    if [[ $id == M* && $(tail -1 "$lane_log") != *"(rc 0)" ]]; then fail "Claude exited with an error, check $lane_log"; fi
    [[ -s $dir/result.md ]] || fail "launcher exited without a result, check for an unfinished lane"
    break
  fi
  sleep 10
done

cores=$(cat "$s/$id.cores")
[[ $cores =~ ^[0-9]+(-[0-9]+)?$ ]] || fail "invalid core assignment"
peers=$(swarm/sw status --tsv | awk -v id="$id" '$1!=id && $3=="running" {print $1}' | paste -sd ' ' -)
prompt="You are the referee of lane $id. Read rules/REFEREE.md. Cores $cores, $mem GB. Running beside you: ${peers:-none}."
log "starting fresh referee for $id (gpt-6.3-astra xhigh, cores $cores, $mem GB)"
rc=0
systemd-run --user --scope --quiet --slice=swarm.slice -p "MemoryMax=${mem}G" -p MemorySwapMax=0 \
  -p OOMPolicy=continue taskset -c "$cores" codex --search exec -C "$PWD" --sandbox workspace-write \
  --model gpt-6.3-astra -c 'model_reasoning_effort="xhigh"' --json -o "$base.last.md" "$prompt" \
  </dev/null > "$base.jsonl" 2> "$base.err" || rc=$?
if (( rc == 0 )) && [[ -s $dir/REVIEW.md ]]; then
  log "referee finished, see $dir/REVIEW.md"
else
  log "referee needs attention (exit $rc), check $base.err and $base.jsonl"
  rc=1
fi
# Use the existing watch_cluster_local.sh completion signal.
log "launcher exits after referee turn"
exit "$rc"
