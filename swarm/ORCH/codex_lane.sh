#!/usr/bin/env bash
# Run one Codex lane of the swarm non-interactively (orchestrator only).
#
#   swarm/ORCH/codex_lane.sh <ID> <cores> [max_turns]      e.g.  swarm/ORCH/codex_lane.sh X1 16-19
#   Model and effort: CODEX_MODEL=gpt-6-astra CODEX_EFFORT=ultra swarm/ORCH/codex_lane.sh ...  (defaults: config, xhigh)
#   Time budget: CODEX_BUDGET_MIN (default 150): when it is reached and result.md is absent, the launcher posts a
#   checkpoint request for the lane on the bulletin (rules/LANE.md item 7; the lane writes result.md and stops).
#
# The lane's brief must already be in swarm/<ID>/MISSION.md. The first turn starts a Codex session; further turns
# (only if max_turns > 1, default 1) resume it with "continue" until one of these holds:
#   - swarm/<ID>/result.md exists (the lane says it is finished),
#   - swarm/.state/<ID>.stop exists (pause: touch it; delete it and rerun this script with the thread id to go on),
#   - max_turns turns have run,
#   - two turns in a row ended within 2 minutes (error, usage limit).
# If the last turn ended without result.md (and no stop file), one short final turn asks the lane to write it now.
# Logs: swarm/.state/codex_<ID>.jsonl (events), swarm/.state/codex_<ID>.log (one line per turn),
#       swarm/.state/<ID>.thread (session id), swarm/.state/<ID>.last.md (last message of the last turn).
# To continue an existing session after a checkpoint (rename result.md to result_cp<n>.md first):
#   CODEX_THREAD=<id> CODEX_RESUME_MSG=<file with the focused message> CODEX_BUDGET_MIN=<min> swarm/ORCH/codex_lane.sh ...
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT" || exit 1
id=${1:?usage: codex_lane.sh <ID> <cores> [max_turns]}
cores=${2:?usage: codex_lane.sh <ID> <cores> [max_turns]}
max=${3:-1}
case " X1 X2 X3 X4 X5 X6 X7 X8 X9 X10 X11 X12 X13 X14 X15 X16 X17 X18 X19 X20 X21 X22 X23 X24 X25 X26 X27 X28 X29 X30 X31 X32 X33 X34 X35 X36 X37 X38 X39 X40 X41 X42 X43 X44 X45 X46 X47 X48 X49 X50 " in *" $id "*) ;; *) echo "codex lanes are X1..X50" >&2; exit 2 ;; esac
[ -f "swarm/$id/MISSION.md" ] || { echo "no swarm/$id/MISSION.md" >&2; exit 2; }
S=swarm/.state; mkdir -p "$S"
echo "$cores" > "$S/$id.cores"
EFFORT=${CODEX_EFFORT:-xhigh}
MODEL=${CODEX_MODEL:-}        # e.g. CODEX_MODEL=gpt-6-astra CODEX_EFFORT=ultra; empty = the config default model
CFG=(-c sandbox_mode=\"workspace-write\" -c "sandbox_workspace_write.writable_roots=[\"$ROOT/.git\"]"
     -c model_reasoning_effort=\"$EFFORT\")
[ -n "$MODEL" ] && CFG+=(-c model=\"$MODEL\")
log() { printf '%s %s\n' "$(date '+%m-%d %H:%M:%S')" "$*" >> "$S/codex_$id.log"; }
BUDGET=${CODEX_BUDGET_MIN:-150}
BUDGET_LINE="Your time budget ends at $(date -d "+$BUDGET min" '+%m-%d %H:%M') ($BUDGET minutes after this launch): when it \
is reached, or the orchestrator posts a checkpoint request for you on the bulletin, finish the current step, start no new \
long runs, write swarm/$id/result.md (rules/LANE.md item 7, with 'Next steps') and stop. If your question is answered \
earlier, stop then; list new questions under Next steps instead of starting them."

FIRST="You are agent $id of a research swarm working in this repository (git branch swarm). You are a Codex agent \
running non-interactively: nobody will answer questions, so decide for yourself and record your reasoning.

Read, in this order: rules/COMMON.md and rules/LANE.md (the rules; they apply to you exactly as to the other agents, \
with your ID $id), swarm/$id/MISSION.md (your brief), PROBLEM_STATEMENT.md, the output of 'swarm/sw facts render --index' and knowledge/INDEX.md \
(rounds/CURRENT names the round directory), and the files your brief points to. Then work your lane.

Rules that matter most:
- Write only inside swarm/$id/. Never edit rules/, rounds/, reports/, qslib/, src/ or another agent's directory.
- Use swarm/sw for all git and bulletin operations (swarm/sw sync $id <TAG> \"<one line>\"). Never run git add, commit, \
checkout, reset, stash, push or pull yourself. Never install packages. Stay inside the repository; no network.
- Run Python only through swarm/sw run $id ... (it pins your cores $cores and sets thread counts). Long runs: set \
SW_TIMEOUT (at most 10800) and write their output to a file in swarm/$id/runs/; keep polling it, and do not end your \
turn while one of your runs is still going.
- Keep swarm/$id/NOTES.md current; sync at least every 10-15 minutes of work and after every notable result.
- Evidence standards are in rules/COMMON.md: a LEMMA needs a written proof in your directory, numerics are CLAIMs, report \
negative results plainly, and state hypotheses exactly.
- Regenerable outputs go into swarm/$id/scratch/ (git-ignored); commit the generator, the command and the sha256. \
Checks you or your sub-agents run on your own work are internal, never 'independent': the referee checks your work.
- A run stopped by a timeout or the local memory cap is an unfinished run, not a result: report it as unfinished, \
with what it would need (longer SW_TIMEOUT, more SW_MEM_GB, or a cluster request), never as 'no answer' or DEAD.
- $BUDGET_LINE
- When the lane is finished (its question answered, every variant dead, or the budget or a checkpoint request \
reached), write swarm/$id/result.md as rules/LANE.md item 7 says (with its section 'Next steps'), sync it, and stop."

NEXT="Continue your lane $id where you left off. First check git status -- swarm/$id and your run outputs, sync \
anything uncommitted, re-read swarm/$id/NOTES.md, skim new bulletin lines (swarm/sw read $id), then carry on. Same \
rules as before. $BUDGET_LINE If the lane is finished, write swarm/$id/result.md, sync, and stop."
WRAP="Your turn ended without swarm/$id/result.md. Write it now with what you have, as rules/LANE.md item 7 says \
(results with evidence levels and files, unfinished runs, pending cluster requests, Next steps), sync it, and stop. \
Start no new computations."

thread=${CODEX_THREAD:-}
if [ -n "${CODEX_RESUME_MSG:-}" ]; then   # first turn of a resumed session: the orchestrator's focused message
  [ -n "$thread" ] && [ -f "$CODEX_RESUME_MSG" ] || { echo "CODEX_RESUME_MSG needs CODEX_THREAD and a file" >&2; exit 2; }
  NEXT="$(cat "$CODEX_RESUME_MSG") $BUDGET_LINE"
fi
# The budget timer: at the budget, if result.md is absent, post the checkpoint request the lane reads at its next sync.
( sleep $((BUDGET * 60))
  if [ ! -f "swarm/$id/result.md" ]; then
    swarm/sw post ORCH INFO "$id: checkpoint: your time budget ($BUDGET min) is reached. Finish the current step, start no new long runs, write swarm/$id/result.md with 'Next steps' (rules/LANE.md item 7), sync, and stop." >/dev/null 2>&1
    log "budget of $BUDGET min reached: checkpoint request posted"
  fi ) &
timer=$!
trap 'pkill -P "$timer" 2>/dev/null; kill "$timer" 2>/dev/null' EXIT
quick=0; turn=0
while [ "$turn" -lt "$max" ]; do
  [ -f "swarm/$id/result.md" ] && { log "result.md present: lane finished"; break; }
  [ -f "$S/$id.stop" ] && { log "stop file present: paused"; break; }
  turn=$((turn + 1)); t0=$(date +%s)
  if [ -z "$thread" ]; then
    log "turn $turn: new session (model ${MODEL:-default}, effort $EFFORT, cores $cores)"
    codex exec -C "$ROOT" "${CFG[@]}" --json -o "$S/$id.last.md" "$FIRST" </dev/null >> "$S/codex_$id.jsonl" 2>> "$S/codex_$id.err"
    rc=$?
    thread=$(grep -m1 '"thread.started"' "$S/codex_$id.jsonl" | sed 's/.*"thread_id":"\([^"]*\)".*/\1/')
    [ -n "$thread" ] && echo "$thread" > "$S/$id.thread"
  else
    log "turn $turn: resume $thread"
    codex exec resume "$thread" "${CFG[@]}" --json -o "$S/$id.last.md" "$NEXT" </dev/null >> "$S/codex_$id.jsonl" 2>> "$S/codex_$id.err"
    rc=$?
  fi
  dt=$(( $(date +%s) - t0 ))
  log "turn $turn ended: rc $rc after $((dt / 60)) min"
  [ -z "$thread" ] && { log "no session id; giving up"; break; }
  if [ "$dt" -lt 120 ]; then quick=$((quick + 1)); else quick=0; fi
  [ "$quick" -ge 2 ] && { log "two quick turns in a row; giving up (see codex_$id.err)"; break; }
done
if [ -n "$thread" ] && [ ! -f "swarm/$id/result.md" ] && [ ! -f "$S/$id.stop" ] && [ "$quick" -lt 2 ]; then
  log "final turn: asking for result.md"
  codex exec resume "$thread" "${CFG[@]}" --json -o "$S/$id.last.md" "$WRAP" </dev/null >> "$S/codex_$id.jsonl" 2>> "$S/codex_$id.err"
  log "final turn ended: rc $?"
fi
log "launcher exits after $turn turns"
