#!/usr/bin/env bash
# Run one Codex lane of the swarm non-interactively (orchestrator only).
#
#   swarm/ORCH/codex_lane.sh <ID> <cores> [max_turns]      e.g.  swarm/ORCH/codex_lane.sh X1 16-19 12
#   Model and effort: CODEX_MODEL=gpt-6-astra CODEX_EFFORT=ultra swarm/ORCH/codex_lane.sh ...  (defaults: config, xhigh)
#
# The lane's brief must already be in swarm/<ID>/MISSION.md. The first turn starts a Codex session; when a turn
# ends, the session is resumed with "continue" until one of these holds:
#   - swarm/<ID>/result.md exists (the lane says it is finished),
#   - swarm/.state/<ID>.stop exists (pause: touch it; delete it and rerun this script with the thread id to go on),
#   - max_turns turns have run (default 12),
#   - two turns in a row ended within 2 minutes (error, usage limit).
# Logs: swarm/.state/codex_<ID>.jsonl (events), swarm/.state/codex_<ID>.log (one line per turn),
#       swarm/.state/<ID>.thread (session id), swarm/.state/<ID>.last.md (last message of the last turn).
# To continue an existing session instead of starting a new one: CODEX_THREAD=<id> swarm/ORCH/codex_lane.sh ...
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT" || exit 1
id=${1:?usage: codex_lane.sh <ID> <cores> [max_turns]}
cores=${2:?usage: codex_lane.sh <ID> <cores> [max_turns]}
max=${3:-12}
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
- Do not stop merely because a first pass is complete or a fallback deliverable of your brief is reached: stop when the \
brief's questions are explored as far as you can take them, or its stop criterion is met.
- A run stopped by a timeout or the local memory cap is not a result: rerun it longer (SW_TIMEOUT up to 10800) or with \
SW_MEM_GB up to 6, and if it needs more, write a cluster request (rules/LANE.md, Cluster requests; the cluster is free) \
and work on while it runs. Never stop, write result.md or report 'no answer' because runs hit local limits: be patient, \
the lane's main computation deserves hours, not minutes.
- When the lane is finished (answered, or you are honestly stuck with nothing promising left), write \
swarm/$id/result.md (what was established, evidence level of each item, files, what remains open), sync it, and stop. \
If you stop before that, you will be resumed and asked to continue."

NEXT="Continue your lane $id where you left off. First check git status -- swarm/$id and your run outputs, sync \
anything uncommitted, re-read swarm/$id/NOTES.md, skim new bulletin lines (swarm/sw read $id), then carry on. Same \
rules as before (a run stopped by a local limit is not a result: rerun longer, with more memory, or ask for the \
cluster). If the lane is finished, write swarm/$id/result.md, sync, and stop."

thread=${CODEX_THREAD:-}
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
log "launcher exits after $turn turns"
