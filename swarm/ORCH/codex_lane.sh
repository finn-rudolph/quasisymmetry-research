#!/usr/bin/env bash
# Run one Codex lane of the swarm non-interactively (orchestrator only).
#
#   swarm/ORCH/codex_lane.sh <ID> <cores> [max_turns]      e.g.  swarm/ORCH/codex_lane.sh X1 16-19
#   Model and effort: defaults gpt-6.2-astra (set explicitly: the Codex config default changed to another model on
#   26 Nov and every lane ran on it for a day) and xhigh (the rule for every lane, rules/ORCH.md); CODEX_MODEL=<model>
#   or CODEX_EFFORT=ultra only with the user's agreement. After the first turn the log names the model the session
#   really used (from ~/.codex/sessions).
#   No time limit (the user, 11-23): the lane stops when its question is answered, every variant is dead or its
#   context is used up (rules/LANE.md item 7).
#
# Prior-art check (rules/ORCH.md, A lane's life, 2): when swarm/<ID>/MISSION.md is absent and swarm/<ID>/QUESTION.md
# (the few-line question agreed with the user) exists, the agent is the lane's prior-art check: it writes
# swarm/<ID>/PRIOR_ART.md and swarm/<ID>/MISSION.md and reports in its final message (swarm/.state/<ID>.check.last.md).
# Its state files are named <ID>.check (codex_<ID>.check.log, ...). CODEX_MODE=check|lane overrides the detection.
#
# The lane's brief must already be in swarm/<ID>/MISSION.md. The first turn starts a Codex session; further turns
# (only if max_turns > 1, default 1) resume it with "continue" until one of these holds:
#   - swarm/<ID>/result.md exists (the lane says it is finished),
#   - swarm/.state/<ID>.stop exists (pause: touch it; delete it and rerun this script with the thread id to go on),
#   - max_turns turns have run,
#   - two turns in a row ended within 2 minutes (error, usage limit),
#   - the lane paused for cluster answers (its last message starts with PAUSED; rules/LANE.md, Cluster requests):
#     resume it with CODEX_THREAD and CODEX_RESUME_MSG (below) when the answers are in.
# If the last turn ended without result.md (no stop file, no pause), one short final turn asks the lane to write it.
# Logs: swarm/.state/codex_<ID>.jsonl (events), swarm/.state/codex_<ID>.log (one line per turn),
#       swarm/.state/<ID>.thread (session id), swarm/.state/<ID>.last.md (last message of the last turn).
# To continue an existing session after its referee (rename result.md to result_<n>.md first):
#   CODEX_THREAD=<id> CODEX_RESUME_MSG=<file with the focused message> swarm/ORCH/codex_lane.sh ...
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT" || exit 1
id=${1:?usage: codex_lane.sh <ID> <cores> [max_turns]}
cores=${2:?usage: codex_lane.sh <ID> <cores> [max_turns]}
max=${3:-1}
[[ "$id" =~ ^X[1-9][0-9]{0,2}$ ]] || { echo "codex lanes are X1..X999" >&2; exit 2; }
mode=${CODEX_MODE:-}
if [ -z "$mode" ]; then
  if [ -f "swarm/$id/MISSION.md" ]; then mode=lane
  elif [ -f "swarm/$id/QUESTION.md" ]; then mode=check
  else echo "no swarm/$id/MISSION.md (lane) or swarm/$id/QUESTION.md (prior-art check)" >&2; exit 2; fi
fi
case "$mode" in lane) sid=$id ;; check) sid=$id.check ;; *) echo "CODEX_MODE is check or lane" >&2; exit 2 ;; esac
S=swarm/.state; mkdir -p "$S"
echo "$cores" > "$S/$id.cores"
EFFORT=${CODEX_EFFORT:-xhigh}
MODEL=${CODEX_MODEL:-gpt-6.2-astra}
CFG=(-c sandbox_mode=\"workspace-write\" -c "sandbox_workspace_write.writable_roots=[\"$ROOT/.git\"]"
     -c model_reasoning_effort=\"$EFFORT\")
[ -n "$MODEL" ] && CFG+=(-c model=\"$MODEL\")
paused() { [ -f "$S/$sid.last.md" ] && grep -m1 -v '^[[:space:]]*$' "$S/$sid.last.md" | grep -qiE '^[^[:alnum:]]*PAUSED'; }
log() { printf '%s %s\n' "$(date '+%m-%d %H:%M:%S')" "$*" >> "$S/codex_$sid.log"; }
STOP_LINE="There is no time limit: stop when your question is answered, every variant is dead, your context is \
nearly used up, or the orchestrator asks you to stop on the bulletin; then write swarm/$id/result.md (rules/LANE.md \
item 7, with 'Next steps'). Do not move on to new questions: list them under Next steps instead of starting them."

FIRST="You are agent $id of a research swarm working in this repository (git branch swarm). You are a Codex agent \
running non-interactively: nobody will answer questions, so decide for yourself and record your reasoning.

Read, in this order: rules/COMMON.md and rules/LANE.md (the rules; they apply to you exactly as to the other agents, \
with your ID $id), swarm/$id/MISSION.md (your brief), PROBLEM_STATEMENT.md, the output of 'swarm/sw facts render --index' and knowledge/INDEX.md \
(rounds/CURRENT names the round directory), and the files your brief points to. Then work your lane.

How your turns work (Codex only; everything else is in the rules):
- Your cores are $cores; swarm/sw run $id ... pins them and sets the thread counts.
- A turn ends when you send a final message. Do not end it while one of your runs is still going: poll its output \
file.
- If your next step depends on a cluster answer, pause as rules/LANE.md (Cluster requests, item 4) says: your final \
message then starts with PAUSED, and the orchestrator resumes this session with the answers.
- $STOP_LINE"

NEXT="Continue your lane $id where you left off. First check swarm/sw changed $id and your run outputs, sync \
anything uncommitted, re-read swarm/$id/NOTES.md, skim new bulletin lines (swarm/sw read $id), then carry on. Same \
rules as before. $STOP_LINE If the lane is finished, write swarm/$id/result.md, sync, and stop."
WRAP="Your turn ended without swarm/$id/result.md. Write it now with what you have, as rules/LANE.md item 7 says \
(results with evidence levels and files, unfinished runs, pending cluster requests, Next steps), sync it, and stop. \
Start no new computations."

DONE_FILES="swarm/$id/result.md"
if [ "$mode" = check ]; then
  DONE_FILES="swarm/$id/PRIOR_ART.md and swarm/$id/MISSION.md"
  REPORT="End your turn with a short final message to the orchestrator: your recommendation (launch or not, the kind \
of lane) and why, what the first test measured, the odds and the price, the main risk, and what the brief changed \
against the question."
  FIRST="You are the prior-art check for lane $id of a research swarm working in this repository (git branch swarm). \
You are a Codex agent running non-interactively: nobody will answer questions, so decide for yourself and record your \
reasoning.

Read, in this order: rules/COMMON.md, rules/REFEREE.md (section 'Prior-art check and brief (before a lane is \
launched)' is your task), rules/LANE.md (the brief you write is for a lane), swarm/$id/QUESTION.md (the question the \
user and the orchestrator agreed), PROBLEM_STATEMENT.md, the output of 'swarm/sw facts render --index' and \
knowledge/INDEX.md (rounds/CURRENT names the round directory). Then do the check: search, run the cheapest decisive \
first test, and write swarm/$id/PRIOR_ART.md and swarm/$id/MISSION.md (the lane's brief); sync them with swarm/sw.

- Your cores are $cores; swarm/sw run $id ... pins them and sets the thread counts. Read long files by line range.
- Do not launch the lane and do not submit cluster jobs (specify any that are needed, weights per rules/CLUSTER.md). \
Do not edit knowledge/, rounds/*/IDEAS.md, JOBS.md or other lanes' directories; the round's LANES.md shows who runs \
beside you.
- Think boldly and independently, and be critical of the question itself.
- $REPORT"
  NEXT="Continue the prior-art check for $id where you left off: re-read your files, then carry on. When \
$DONE_FILES are written and synced, stop. $REPORT"
  WRAP="Your turn ended without $DONE_FILES. Write them now with what you have, sync them, and stop. Start no new \
computations. $REPORT"
  STOP_LINE=""
fi
finished() { if [ "$mode" = check ]; then [ -f "swarm/$id/PRIOR_ART.md" ] && [ -f "swarm/$id/MISSION.md" ]; else [ -f "swarm/$id/result.md" ]; fi; }

thread=${CODEX_THREAD:-}
if [ -n "${CODEX_RESUME_MSG:-}" ]; then   # first turn of a resumed session: the orchestrator's focused message
  [ -n "$thread" ] && [ -f "$CODEX_RESUME_MSG" ] || { echo "CODEX_RESUME_MSG needs CODEX_THREAD and a file" >&2; exit 2; }
  NEXT="$(cat "$CODEX_RESUME_MSG") $STOP_LINE"
fi
quick=0; turn=0
while [ "$turn" -lt "$max" ]; do
  finished && { log "$mode finished ($DONE_FILES present)"; break; }
  [ -f "$S/$sid.stop" ] && { log "stop file present: paused"; break; }
  turn=$((turn + 1)); t0=$(date +%s)
  if [ -z "$thread" ]; then
    log "turn $turn: new session (model ${MODEL:-default}, effort $EFFORT, cores $cores)"
    codex exec -C "$ROOT" "${CFG[@]}" --json -o "$S/$sid.last.md" "$FIRST" </dev/null >> "$S/codex_$sid.jsonl" 2>> "$S/codex_$sid.err"
    rc=$?
    thread=$(grep '"thread.started"' "$S/codex_$sid.jsonl" | tail -1 | sed 's/.*"thread_id":"\([^"]*\)".*/\1/')
    [ -n "$thread" ] && echo "$thread" > "$S/$sid.thread"
    [ -n "$thread" ] && log "session model: $(grep -oh '"model":"[^"]*"' "$HOME"/.codex/sessions/*/*/*/*"$thread"*.jsonl 2>/dev/null | sort -u | tr '\n' ' ')"
  else
    log "turn $turn: resume $thread"
    codex exec resume "$thread" "${CFG[@]}" --json -o "$S/$sid.last.md" "$NEXT" </dev/null >> "$S/codex_$sid.jsonl" 2>> "$S/codex_$sid.err"
    rc=$?
  fi
  dt=$(( $(date +%s) - t0 ))
  log "turn $turn ended: rc $rc after $((dt / 60)) min"
  [ -z "$thread" ] && { log "no session id; giving up"; break; }
  if paused; then log "turn $turn: the lane paused (PAUSED); resume: CODEX_THREAD=$thread CODEX_RESUME_MSG=<file>"; break; fi
  if [ "$dt" -lt 120 ]; then quick=$((quick + 1)); else quick=0; fi
  [ "$quick" -ge 2 ] && { log "two quick turns in a row; giving up (see codex_$id.err)"; break; }
done
if [ -n "$thread" ] && ! finished && [ ! -f "$S/$sid.stop" ] && [ "$quick" -lt 2 ] && ! paused; then
  log "final turn: asking for $DONE_FILES"
  codex exec resume "$thread" "${CFG[@]}" --json -o "$S/$sid.last.md" "$WRAP" </dev/null >> "$S/codex_$sid.jsonl" 2>> "$S/codex_$sid.err"
  log "final turn ended: rc $?"
fi
log "launcher exits after $turn turns"
