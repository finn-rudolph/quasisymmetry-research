#!/usr/bin/env bash
# Astra review of a finished pressure proof with open lemmas or a reported gap.
# From the main checkout: setsid nohup swarm/ORCH/pressure_proof_review.sh M196 </dev/null >... 2>&1 &
set -euo pipefail
umask 077
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
id=${1:?usage: pressure_proof_review.sh XNNN or MNNN}
[[ $id =~ ^[XM][1-9][0-9]*$ ]] || exit 2
s=$PWD/swarm/.state
base=$s/codex_referee_$id
exec 9>"$base.lock"
flock -n 9 || exit 2
log() { printf '%s %s\n' "$(date '+%m-%d %H:%M:%S')" "$*" >> "$base.log"; }
fail() { log "$*"; exit 1; }
[[ ! -s "$base.jsonl" && ! -e "$s/$id.stop" ]] || fail "check earlier review or stop file"
pid=$(cat "$s/$id.pid")
[[ $pid =~ ^[1-9][0-9]*$ ]] || fail "invalid lane PID"
if kill -0 "$pid" 2>/dev/null; then fail "worker still running"; fi
if [[ $id == X* ]]; then
  worker="$s/codex_$id.log"
  grep -q 'rules rules/lean/PROOF_LANE.md' "$worker" || fail "expected an Astra proof writer"
  [[ $(tail -1 "$worker") == *'launcher exits after '*' turns' ]] || fail "check Astra worker exit"
else
  [[ $(tail -1 "$s/claude_$id.log") == *'launcher exits after '*'(rc 0)' ]] || fail "check Opus worker exit"
fi
wt=$(cat "$s/$id.worktree")
cores=$(cat "$s/$id.cores")
mem=${SW_MEM_GB:-4}
[[ $mem =~ ^[1-9][0-9]*$ && $cores =~ ^[0-9]+-[0-9]+$ ]]
peers=$(swarm/sw status --tsv | awk -v id="$id" '$1!=id && $3!="ended" {print $1}' | paste -sd ' ' -)
swarm/ORCH/check_lane_slot.sh "$id" "$cores"
cd "$wt"
lane=swarm/$id
[[ $(git branch --show-current) == "$id" && -s "$lane/result.md" && ! -e "$lane/REVIEW.md" ]] || fail "check branch and result"
[[ -z $(git status --porcelain -- lean-pressure lean) ]] || fail "uncommitted Lean changes"
sha=$(git rev-parse HEAD)
export SW_CORES="$cores" SW_MEM_GB="$mem"
echo "$$" >"$base.pid"
trap 'log "launcher exits after referee turn (rc $?)"' EXIT
log "starting fresh pressure proof referee $id at $sha (gpt-6.3-astra xhigh, cores $cores, ${mem}G)"
prompt="You are the proof referee of $id at $sha. Read rules/lean/PROOF_REFEREE.md and lean-pressure/README.md. Leave lean/ alone. The user's pressure workflow supersedes the generic full check and status table. Review the affected proofs, reported obligations, gaps and any new certificate method against the writer's evidence. If needed, use targeted cached builds via swarm/sw lean-pressure $id lake build <modules> and inspect the affected axioms. List what you checked and what remains open. No package audit or comparator in this lane. ORCH checks the combined revision before merge. Write $lane/REVIEW.md and do not commit. Cores $cores, ${mem} GB, up to 4 hours. Running beside you: ${peers:-none}."
if [[ -n ${PRESSURE_REVIEW_FOCUS:-} ]]; then
  prompt+=" $PRESSURE_REVIEW_FOCUS"
fi
systemd-run --user --scope --quiet --slice=swarm.slice -p "MemoryMax=${mem}G" -p MemorySwapMax=0 \
  -p OOMPolicy=continue taskset -c "$cores" timeout -k 60 4h codex --search exec -C "$PWD" --sandbox workspace-write \
  --model gpt-6.3-astra -c 'model_reasoning_effort="xhigh"' --json -o "$base.last.md" "$prompt" \
  </dev/null >"$base.jsonl" 2>"$base.err" || fail "check referee log"
[[ -s "$lane/REVIEW.md" && $(git rev-parse HEAD) == "$sha" ]] || fail "check review and commit"
log "referee finished, see $lane/REVIEW.md"
