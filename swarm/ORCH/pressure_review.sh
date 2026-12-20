#!/usr/bin/env bash
# Fresh careful review (Opus by default) after a statement writer exits. Run from the main checkout.
set -euo pipefail
umask 077
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
id=${1:?usage: pressure_review.sh XNNN}
[[ $id =~ ^X[1-9][0-9]*$ ]]
s=$PWD/swarm/.state
base=$s/claude_referee_$id
exec 8>"$base.lock"
flock -n 8 || exit 2
log() { printf '%s %s\n' "$(date '+%m-%d %H:%M:%S')" "$*" >> "$base.log"; }
fail() { log "$*"; exit 1; }
[[ ! -s "$base.jsonl" ]] || fail "previous review, handle manually"
trap 'log "launcher exits after statement review (rc $?)"' EXIT
wt=$(cat "$s/$id.worktree")
cores=$(cat "$s/$id.cores")
start=$(cat "$s/$id.startsha")
mem=${SW_MEM_GB:-3}
[[ $mem =~ ^[1-9][0-9]*$ && $cores =~ ^[0-9]+-[0-9]+$ ]]
cd "$wt"
lane=swarm/$id
[[ $(git branch --show-current) == "$id" && -s $lane/result.md && ! -e $lane/REVIEW.md ]] || fail 'check branch and result'
[[ -z $(git status --porcelain -- lean-pressure lean) ]] || fail 'uncommitted Lean changes'
git diff --quiet "$start" HEAD -- lean || fail 'changes to vacuum project'
sha=$(git rev-parse HEAD)
mapfile -t targets < <(git diff --name-only --diff-filter=AM "$start" HEAD -- lean-pressure/QS/Statements | sed -n 's,^lean-pressure/\(.*\.lean\)$,\1,p')
(( ${#targets[@]} )) || fail 'no statement files in this revision'
packet=$lane/review/blind
translation=$lane/review/back_translation.md
[[ ! -e $packet && ! -e $translation ]] || fail 'previous review files'
export SW_MEM_GB="$mem" SW_CORES="$cores"
# Opus by default (the user, 20 Dec: referees run on Opus); REVIEW_MODEL=claude-fable-5-2 for the older Fable review.
model=${REVIEW_MODEL:-claude-opus-5-5}
[[ $model == claude-opus-5-5 || $model == claude-fable-5-2 ]] || fail "unknown REVIEW_MODEL"
log "blind review $sha, $model xhigh, cores $cores, ${mem}G"
swarm/sw lean-pressure "$id" check.sh blind "${targets[@]}" -o "$packet" >>"$base.log" 2>&1
for name in ${!CLAUDE@}; do unset "$name"; done
uuidgen >"$base.thread"
session=$(cat "$base.thread")
cfg='{"sandbox":{"enabled":true,"failIfUnavailable":true,"autoAllowBashIfSandboxed":true,"allowUnsandboxedCommands":false},"permissions":{"blockReadsOutsideWorkingDirectories":true}}'
stop=$((SECONDS + 4 * 3600))
run_phase() {
  local mode=$1 prompt=$2 tools=$3 allow=$4
  (( SECONDS < stop )) || fail "out of review time"
  systemd-run --user --scope --quiet --slice=swarm.slice -p "MemoryMax=${mem}G" -p MemorySwapMax=0 -p OOMPolicy=continue \
    taskset -c "$cores" timeout -k 60 "$((stop - SECONDS))" claude -p "$prompt" --safe-mode \
    --model "$model" --effort xhigh "$mode" "$session" --output-format stream-json --verbose \
    --strict-mcp-config --settings "$cfg" --permission-mode dontAsk --tools "$tools" --allowedTools "$allow" \
    8>&- </dev/null >>"$base.jsonl" 2>>"$base.err"
  tail -1 "$base.jsonl" | jq -e '.type=="result" and .is_error==false' >/dev/null
  tail -1 "$base.jsonl" | jq -c '{num_turns,duration_ms,total_cost_usd}' >>"$base.log"
}
run_phase --session-id "You are the independent careful statement referee for $id. This turn is ONLY the blind phase of rules/lean/STATEMENT_REFEREE_CAREFUL.md. Read that rule, the packet $packet/FILES.txt and the files inside that packet, and Mathlib source at lean-pressure/.lake/packages/mathlib/ as needed. Read nothing else yet. Targets: ${targets[*]}. Write your complete back-translation to $translation (time $(date '+%F %T %Z')), unfolding project definitions to mathematics, checking junk values, quantifiers, consistency and nonvacuity. Do not commit. Stop after saving the translation. A second turn will supply the comparison task." \
  'Read,Write,Edit,Glob,Grep' "Read Glob Grep Write(./$translation) Edit(./$translation)"
[[ -s $translation ]] || fail 'missing blind reconstruction'
digest=$(sha256sum "$translation")
log "blind translation finished $digest"
run_phase --resume "Now complete the comparison and mechanical phases in rules/lean/STATEMENT_REFEREE_CAREFUL.md for $id at $sha. Read rules/COMMON.md, lean/README.md for conventions, lean-pressure/README.md, the brief, reports, English, full originals and sources now. All pressure paths are under lean-pressure/ and your command is swarm/sw lean-pressure $id check.sh. Cores $cores, ${mem}GB. Leave the blind reconstruction unchanged. Give a verdict per statement and definitions in $lane/REVIEW.md with exact fixes if needed. No commit or Lean edits." \
  'Bash,Read,Write,Edit,Glob,Grep' "Bash Read Glob Grep Write(./$lane/REVIEW.md) Edit(./$lane/REVIEW.md)"
[[ -s $lane/REVIEW.md && "$(sha256sum "$translation")" == "$digest" && $(git rev-parse HEAD) == "$sha" ]]
[[ -z $(git status --porcelain -- lean-pressure lean) ]] || fail 'changed Lean project in review'
log "review ready at $sha"
