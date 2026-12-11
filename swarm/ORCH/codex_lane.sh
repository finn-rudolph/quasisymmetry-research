#!/usr/bin/env bash
# Run one Codex lane of the swarm in the repository, non-interactively (orchestrator only).
#
#   swarm/ORCH/codex_lane.sh <ID> <cores> [max_turns]      e.g.  swarm/ORCH/codex_lane.sh X1 16-19
#   Model and effort: defaults gpt-6.2-astra (set explicitly: the Codex config default changed to another model on
#   26 Nov and every lane ran on it for a day) and xhigh (the rule for every lane, rules/ORCH.md); CODEX_MODEL=<model>
#   or CODEX_EFFORT=ultra only with the user's agreement. After the first turn the log names the model the session
#   really used (from ~/.codex/sessions).
#   Time limit (optional): CODEX_HOURS=<hours> (decimals allowed, or <n>m for minutes), counted from this launch. The
#   lane is told it; at the limit plus CODEX_GRACE_MIN minutes (default 15) the running turn is stopped, no further
#   turn starts, and the final turn below writes result.md. Without CODEX_HOURS the lane keeps to the limit its brief
#   gives, and nothing stops it.
#
# The lane's brief must already be in swarm/<ID>/BRIEF.md (swarm/<ID>/MISSION.md for lanes started before 28 Nov).
# The first turn starts a Codex session; further turns (only if max_turns > 1, default 1) resume it with "continue"
# until one of these holds:
#   - swarm/<ID>/result.md exists (the lane says it is finished),
#   - swarm/.state/<ID>.stop exists (pause: touch it; delete it and rerun this script with the thread id to go on),
#   - max_turns turns have run, or the time limit is reached,
#   - two turns in a row ended within 2 minutes (error, usage limit),
#   - the lane paused for cluster answers (its last message starts with PAUSED; rules/LANE.md, Cluster):
#     resume it with CODEX_THREAD and CODEX_RESUME_MSG (below) when the answers are in.
# If the last turn ended without result.md (no stop file, no pause), one short final turn asks the lane to write it
# (with a time limit: at most CODEX_FINAL_MIN minutes, default 15).
# Logs: swarm/.state/codex_<ID>.jsonl (events), swarm/.state/codex_<ID>.log (one line per turn),
#       swarm/.state/<ID>.thread (session id), swarm/.state/<ID>.last.md (last message of the last turn).
# To continue a session (after its referee: rename result.md, REVIEW.md to result_<n>.md, REVIEW_<n>.md first):
#   CODEX_THREAD=<id> CODEX_RESUME_MSG=<file with the focused message> swarm/ORCH/codex_lane.sh ...
# Lean lanes (8 Dec): CODEX_RULES=rules/lean/STATEMENT_LANE.md (or PROOF_LANE.md) names the lane's rules in place of
#   rules/LANE.md (and drops the cluster pause); CODEX_WORKTREE=<path> runs the lane in that git worktree (its brief,
#   result.md and files there; the logs and the cores file stay in this checkout's swarm/.state); CODEX_MEM_GB=<n>
#   runs every turn in a capped scope of swarm.slice (MemoryMax, no swap, OOMPolicy=continue), inside which
#   `swarm/sw lean` runs Lean in Codex's sandbox (HOWTO.md, Lean).
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT" || exit 1
id=${1:?usage: codex_lane.sh <ID> <cores> [max_turns]}
cores=${2:?usage: codex_lane.sh <ID> <cores> [max_turns]}
max=${3:-1}
[[ "$id" =~ ^X[1-9][0-9]{0,2}$ ]] || { echo "codex lanes are X1..X999" >&2; exit 2; }
WT=${CODEX_WORKTREE:-$ROOT}
[ -d "$WT/swarm" ] || { echo "CODEX_WORKTREE: no checkout at $WT" >&2; exit 2; }
WT=$(cd "$WT" && pwd)
RULES=${CODEX_RULES:-rules/LANE.md}
[ -f "$WT/$RULES" ] || { echo "CODEX_RULES: no $RULES in $WT" >&2; exit 2; }
CAP=()
if [ -n "${CODEX_MEM_GB:-}" ]; then
  [[ "$CODEX_MEM_GB" =~ ^[1-9][0-9]*$ ]] || { echo "CODEX_MEM_GB: whole GB" >&2; exit 2; }
  CAP=(systemd-run --user --scope --quiet --slice=swarm.slice -p "MemoryMax=${CODEX_MEM_GB}G" -p MemorySwapMax=0
       -p OOMPolicy=continue)
fi
if [ -f "$WT/swarm/$id/BRIEF.md" ]; then brief=swarm/$id/BRIEF.md
elif [ -f "$WT/swarm/$id/MISSION.md" ]; then brief=swarm/$id/MISSION.md   # lanes started before 28 Nov
else echo "no swarm/$id/BRIEF.md in $WT" >&2; exit 2; fi
S="$ROOT/swarm/.state"; mkdir -p "$S"
echo "$cores" > "$S/$id.cores"
EFFORT=${CODEX_EFFORT:-xhigh}
MODEL=${CODEX_MODEL:-gpt-6.2-astra}
GITDIR=$(git rev-parse --path-format=absolute --git-common-dir)   # $ROOT/.git; in a git worktree the main one's
CFG=(-c sandbox_mode=\"workspace-write\" -c "sandbox_workspace_write.writable_roots=[\"$GITDIR\"]"
     -c model_reasoning_effort=\"$EFFORT\")
[ -n "$MODEL" ] && CFG+=(-c model=\"$MODEL\")
paused() { [ -f "$S/$id.last.md" ] && grep -m1 -v '^[[:space:]]*$' "$S/$id.last.md" | grep -qiE '^[^[:alnum:]]*PAUSED'; }
log() { printf '%s %s\n' "$(date '+%m-%d %H:%M:%S')" "$*" >> "$S/codex_$id.log"; }
finished() { [ -f "$WT/swarm/$id/result.md" ]; }

# the time limit: hard = the end of the limit plus the grace period (0: none)
start=$(date +%s); hard=0; LIMIT_LINE=""
if [ -n "${CODEX_HOURS:-}" ]; then
  [[ "$CODEX_HOURS" =~ ^[0-9]+(\.[0-9]+)?m?$ ]] || { echo "CODEX_HOURS: hours (e.g. 4 or 1.5) or minutes (90m)" >&2; exit 2; }
  case $CODEX_HOURS in *m) secs=$(awk -v m="${CODEX_HOURS%m}" 'BEGIN { printf "%d", m * 60 }') ;;
                       *) secs=$(awk -v h="$CODEX_HOURS" 'BEGIN { printf "%d", h * 3600 }') ;; esac
  deadline=$((start + secs)); hard=$((deadline + ${CODEX_GRACE_MIN:-15} * 60))
  LIMIT_LINE="Your time limit ends at $(date -d "@$deadline" '+%Y-%m-%d %H:%M') (workstation time; started \
$(date -d "@$start" '+%H:%M')); $(( (hard - deadline) / 60 )) minutes after it your turn is stopped."
fi
left() { echo $(( hard - $(date +%s) )); }

# The prompts. A research lane (rules/LANE.md) is told only what its rules do not say: rules/LANE.md and
# rules/COMMON.md already give the brief, the cores, NOTES.md and INBOX.md, sync, the cluster pause (PAUSED), when to
# stop and what result.md holds. Lean lanes keep the longer prompts below.
if [ "$RULES" = rules/LANE.md ]; then
  STOP_LINE="Do not move on to new questions. $LIMIT_LINE"
  FIRST="You are agent $id of a research swarm working in this repository (git branch swarm). You are a Codex agent \
running non-interactively: nobody will answer questions, so decide for yourself and record your reasoning.

Read rules/LANE.md (your rules; they apply to you exactly as to the other agents, with your ID $id) and work your \
lane as it says.

How your turns work (Codex only):
- A turn ends when you send a final message. Do not end it while one of your runs is still going: poll its output \
file.
- $STOP_LINE"
  NEXT="Continue your lane $id where you left off, as rules/LANE.md says. First check swarm/sw changed $id and your \
run outputs. $STOP_LINE"
  WRAP="Your turn ended without swarm/$id/result.md. Write it now with what you have, as rules/LANE.md says (End), \
and stop. Start no new computations."
else
  STOP_LINE="Stop when your problem is solved, every route you see is dead, your time limit is near, or the \
orchestrator asks you to stop (swarm/$id/INBOX.md); then write swarm/$id/result.md \
($RULES). Do not move on to new questions: list them in result.md as ideas you did not pursue. $LIMIT_LINE"
  FIRST="You are agent $id of a research swarm working in this repository (git branch swarm). You are a Codex agent \
running non-interactively: nobody will answer questions, so decide for yourself and record your reasoning.

Read rules/COMMON.md and $RULES (the rules; they apply to you exactly as to the other agents, with your ID \
$id), then $brief (your brief) and what it names. Then work your lane.

How your turns work (Codex only; everything else is in the rules):
- Your cores are $cores; swarm/sw run $id ... pins them and sets the thread counts.
- A turn ends when you send a final message. Do not end it while one of your runs is still going: poll its output \
file.
- $STOP_LINE"
  NEXT="Continue your lane $id where you left off. First check swarm/sw changed $id and your run outputs, sync \
anything uncommitted, re-read swarm/$id/NOTES.md and swarm/$id/INBOX.md, then carry on. Same rules as before. \
$STOP_LINE If the lane is finished, write swarm/$id/result.md, sync, and stop."
  WRAP="Your turn ended without swarm/$id/result.md. Write it now with what you have, as $RULES says (End), commit, \
sync it, and stop. Start no new runs."
fi
FINAL=$(( ${CODEX_FINAL_MIN:-15} * 60 ))
[ "$hard" -gt 0 ] && WRAP="$WRAP You have $((FINAL / 60)) minutes."

thread=${CODEX_THREAD:-}
if [ -n "${CODEX_RESUME_MSG:-}" ]; then   # first turn of a resumed session: the orchestrator's focused message
  [ -n "$thread" ] && [ -f "$CODEX_RESUME_MSG" ] || { echo "CODEX_RESUME_MSG needs CODEX_THREAD and a file" >&2; exit 2; }
  NEXT="$(cat "$CODEX_RESUME_MSG") $STOP_LINE"
fi
# run a turn: codex exec ..., under the time limit when there is one, in the lane's checkout (`exec resume` has no -C)
turn_cmd() { ( cd "$WT" || exit 2
               if [ "$hard" -gt 0 ]; then timeout -k 60 "$(left)" ${CAP[@]+"${CAP[@]}"} codex exec "$@"
               else ${CAP[@]+"${CAP[@]}"} codex exec "$@"; fi ); }
quick=0; turn=0; timed_out=0
while [ "$turn" -lt "$max" ]; do
  finished && { log "lane finished (result.md present)"; break; }
  [ -f "$S/$id.stop" ] && { log "stop file present: paused"; break; }
  if [ "$hard" -gt 0 ] && [ "$turn" -gt 0 ] && [ "$(left)" -le 60 ]; then log "time limit reached: no further turn"; timed_out=1; break; fi
  turn=$((turn + 1)); t0=$(date +%s)
  if [ -z "$thread" ]; then
    log "turn $turn: new session (model ${MODEL:-default}, effort $EFFORT, cores $cores${CODEX_HOURS:+, limit $CODEX_HOURS}, rules $RULES, in $WT${CODEX_MEM_GB:+, cap ${CODEX_MEM_GB}G})"
    turn_cmd -C "$WT" "${CFG[@]}" --json -o "$S/$id.last.md" "$FIRST" </dev/null >> "$S/codex_$id.jsonl" 2>> "$S/codex_$id.err"
    rc=$?
    thread=$(grep '"thread.started"' "$S/codex_$id.jsonl" | tail -1 | sed 's/.*"thread_id":"\([^"]*\)".*/\1/')
    [ -n "$thread" ] && echo "$thread" > "$S/$id.thread"
    [ -n "$thread" ] && log "session model: $(grep -oh '"model":"[^"]*"' "$HOME"/.codex/sessions/*/*/*/*"$thread"*.jsonl 2>/dev/null | sort -u | tr '\n' ' ')"
  else
    log "turn $turn: resume $thread"
    turn_cmd resume "$thread" "${CFG[@]}" --json -o "$S/$id.last.md" "$NEXT" </dev/null >> "$S/codex_$id.jsonl" 2>> "$S/codex_$id.err"
    rc=$?
  fi
  dt=$(( $(date +%s) - t0 ))
  log "turn $turn ended: rc $rc after $((dt / 60)) min"
  [ -z "$thread" ] && { log "no session id; giving up"; break; }
  if [ "$rc" = 124 ]; then log "time limit plus grace reached: turn stopped"; timed_out=1; break; fi
  if paused; then log "turn $turn: the lane paused (PAUSED); resume: CODEX_THREAD=$thread CODEX_RESUME_MSG=<file>"; break; fi
  if [ "$dt" -lt 120 ]; then quick=$((quick + 1)); else quick=0; fi
  [ "$quick" -ge 2 ] && { log "two quick turns in a row; giving up (see codex_$id.err)"; break; }
done
if [ -n "$thread" ] && ! finished && [ ! -f "$S/$id.stop" ] && { [ "$timed_out" = 1 ] || { [ "$quick" -lt 2 ] && ! paused; }; }; then
  log "final turn: asking for result.md"
  [ "$timed_out" = 1 ] && WRAP="Your time limit is over and your turn was stopped. $WRAP"
  [ "$hard" -gt 0 ] && hard=$(( $(date +%s) + FINAL ))   # the final turn of a time-limited lane: at most FINAL
  turn_cmd resume "$thread" "${CFG[@]}" --json -o "$S/$id.last.md" "$WRAP" </dev/null >> "$S/codex_$id.jsonl" 2>> "$S/codex_$id.err"
  log "final turn ended: rc $?"
fi
log "launcher exits after $turn turns"
