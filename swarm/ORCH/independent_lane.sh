#!/usr/bin/env bash
# Run one independent lane outside the repository (orchestrator only; the lane's rules: rules/INDEPENDENT_LANE.md;
# commands: swarm/ORCH/HOWTO.md).
#
#   swarm/ORCH/independent_lane.sh <ID> codex|claude <cores> <memory MB> <hours>
#       Creates ~/Code/lanes/<ID>/ (SW_LANES=<dir> for another place) with BRIEF.md (swarm/<ID>/BRIEF.md and a setup
#       section: start, time limit, cores, memory), RULES.md (rules/INDEPENDENT_LANE.md), AIM.md (the current round's
#       rounds/R<n>/aim.md, named in the first message; the user, 7 Dec 2026; LANE_NO_AIM=1 leaves it out, e.g. when
#       the aim states results the brief withholds), empty NOTES.md and INBOX.md, and starts the agent there, detached
#       from the caller's session; returns at once. <hours>: a number (decimals
#       allowed), or <n>m for minutes.
#   swarm/ORCH/independent_lane.sh --message <ID> <file>    a running lane: append the message to its INBOX.md, stop the
#       current turn and resume the session with the message; the deadline stays (a message that can wait: just
#       append it to INBOX.md, the lane reads it at its next status update)
#   swarm/ORCH/independent_lane.sh --stop <ID>              stop a running lane now; the short final turn follows
#   swarm/ORCH/independent_lane.sh --resume <ID> <file> <hours>   an ended lane: resume its session with the message
#       (appended to INBOX.md), same agent, model, cores and memory, a new time limit counted from now
#   swarm/ORCH/independent_lane.sh --collect <ID> [--force] copy the lane's directory into swarm/<ID>/lane/ with
#       SHA256SUMS.txt; files over 2 MB are not copied but listed with their hashes in NOT_COPIED.txt. --force: copy
#       although the lane is running, or replace an earlier copy.
#
# Agents (both run inside the lane's directory, with web search, and without the user's agent configuration):
#   codex:  `codex --search exec`, sandbox workspace-write (writes only in the lane's directory and /tmp), without
#           ~/.codex/config.toml (MCP servers) and without the user's command rules.
#   claude: `claude -p`, --safe-mode (no CLAUDE.md, skills, plugins, hooks, MCP servers), tools Bash, Read, Edit,
#           Write, Glob, Grep, WebSearch, WebFetch, permission mode dontAsk with edits allowed only in the lane's
#           directory and file reads only there; Bash in Claude Code's sandbox, which hides the home directory except
#           the lane's directory (and the orchestrator's temporary files) and allows writes only in the lane's
#           directory and Claude's temporary directory. The Claude variables of the caller's session are unset.
#   Model and effort: LANE_MODEL, LANE_EFFORT; defaults codex gpt-6.2-astra, claude fable, effort xhigh (rules/ORCH.md).
# Resources: the agent and everything it starts run in one systemd user scope in swarm.slice (the cap shared by all
#   agents' runs, the RAM less 6 GB) with MemoryMax=<memory MB>, MemorySwapMax=0 and OOMPolicy=continue (a process
#   above the cap is killed, the agent goes on), pinned to <cores> with taskset; OMP_NUM_THREADS etc. = the core count.
# Time: the agent is told its limit (first message and BRIEF.md). At the limit plus GRACE_MIN minutes (default 15)
#   the scope is stopped and one short final turn (at most FINAL_MIN minutes, default 15) brings result.md up to date.
#   The final turn also runs when the agent ended earlier without result.md, or was stopped with --stop. An agent that
#   dies before its limit (a signal: e.g. its own process killed for memory) is resumed, at most twice.
# Files (swarm/.state/): indep_<ID>.log (one line per event; the last is 'launcher exits', which the watcher
#   reports), indep_<ID>.jsonl (the agent's events), indep_<ID>.err, indep_<ID>.last.md (the last message of the last
#   turn), indep_<ID>.meta (setup and session id), indep_<ID>.pid (the launcher), <ID>.cores. The transcript is also
#   in ~/.codex/sessions or ~/.claude/projects/<the lane's directory>/.
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT" || exit 1
SELF="$ROOT/swarm/ORCH/independent_lane.sh"
S="$ROOT/swarm/.state"; mkdir -p "$S"
LR=${SW_LANES:-$HOME/Code/lanes}
GRACE=$(( ${GRACE_MIN:-15} * 60 )); FINAL=$(( ${FINAL_MIN:-15} * 60 ))
TOOLS="Bash,Read,Edit,Write,Glob,Grep,WebSearch,WebFetch"
ALLOW="Read Glob Grep Edit(./**) Bash WebSearch WebFetch"

die() { echo "independent_lane: $*" >&2; exit 2; }
usage() { awk 'NR > 1 && /^#/ { sub(/^# ?/, ""); print; next } NR > 1 { exit }' "$SELF"; exit 2; }
log() { printf '%s %s\n' "$(date '+%m-%d %H:%M:%S')" "$*" >> "$S/indep_$ID.log"; }
hm() { date -d "@$1" '+%Y-%m-%d %H:%M'; }
alive() { local p; p=$(cat "$S/indep_$1.pid" 2>/dev/null) || return 1
          [ -n "$p" ] && kill -0 "$p" 2>/dev/null && grep -qa independent_lane "/proc/$p/cmdline" 2>/dev/null; }
secs_of() {   # <hours> | <n>m -> seconds
  [[ "$1" =~ ^[0-9]+(\.[0-9]+)?m?$ ]] || die "time limit '$1': hours (e.g. 4 or 1.5) or minutes (e.g. 90m)"
  case $1 in *m) awk -v m="${1%m}" 'BEGIN { printf "%d", m * 60 }' ;; *) awk -v h="$1" 'BEGIN { printf "%d", h * 3600 }' ;; esac; }
span() { case $1 in *m) echo "${1%m} minutes" ;; 1) echo "1 hour" ;; *) echo "$1 hours" ;; esac; }
check_id() { [[ "${1:-}" =~ ^[A-Z][0-9]+$ ]] || die "lane IDs look like M117 or X59"; }
save_meta() { local v; for v in AGENT MODEL EFFORT CORES MB DIR START DEADLINE SESSION; do printf '%s=%q\n' "$v" "${!v}"; done \
              > "$S/indep_$ID.meta.tmp" && mv "$S/indep_$ID.meta.tmp" "$S/indep_$ID.meta"; }
load_meta() { [ -f "$S/indep_$ID.meta" ] || die "no $S/indep_$ID.meta: lane $ID was not started by this script here"
              # shellcheck disable=SC1090
              . "$S/indep_$ID.meta"; }
stop_turn() { local u; u=$(cat "$S/indep_$ID.unit" 2>/dev/null) && systemctl --user stop "$u.scope" 2>/dev/null; return 0; }
inbox() { printf '\n## Message, %s\n\n%s\n' "$(date '+%Y-%m-%d %H:%M')" "$(cat "$1")" >> "$DIR/INBOX.md"; }

# --- the agent's command line ---------------------------------------------------------------------------------------
claude_settings() {   # sandbox: hide $HOME except the lane's directory, and the orchestrator's temporary files
  local deny="\"$HOME\"" tmpo
  tmpo="/tmp/claude-$(id -u)/$(dirname "$(git -C "$ROOT" rev-parse --path-format=absolute --git-common-dir)" | sed 's/[^A-Za-z0-9]/-/g')"
  [ -d "$tmpo" ] && deny="$deny, \"$tmpo\""
  printf '{"sandbox": {"enabled": true, "autoAllowBashIfSandboxed": true, "allowUnsandboxedCommands": false, %s}, %s}' \
    "\"filesystem\": {\"denyRead\": [$deny], \"allowRead\": [\"$DIR\"]}" \
    '"permissions": {"blockReadsOutsideWorkingDirectories": true}'
}
agent_cmd() {   # new|resume <message>: sets CMD
  local F
  case $AGENT in
    codex)
      F=(--skip-git-repo-check --ignore-user-config --ignore-rules -c "model=\"$MODEL\"" -c "model_reasoning_effort=\"$EFFORT\""
         -c 'sandbox_mode="workspace-write"' --json -o "$S/indep_$ID.last.md")
      if [ "$1" = new ]; then CMD=(codex --search exec -C "$DIR" "${F[@]}" "$2")
      else CMD=(codex --search exec resume "${F[@]}" "$SESSION" "$2"); fi ;;
    claude)
      F=(-p "$2" --model "$MODEL" --effort "$EFFORT" --output-format stream-json --verbose --tools "$TOOLS"
         --allowedTools "$ALLOW" --permission-mode dontAsk --safe-mode --strict-mcp-config --settings "$(claude_settings)")
      if [ "$1" = new ]; then CMD=(claude "${F[@]}" --session-id "$SESSION"); else CMD=(claude "${F[@]}" --resume "$SESSION"); fi ;;
  esac
}

# --- one turn: run_turn new|resume <message> <seconds>; returns the agent's exit status (124: time limit) -------------
TURN=0
run_turn() {
  local unit rc t0 off n
  TURN=$((TURN + 1)); unit="indep-$ID-t$TURN-$$"
  agent_cmd "$1" "$2"
  rm -f "$S/indep_$ID.last.md"
  off=$(stat -c %s "$S/indep_$ID.jsonl" 2>/dev/null || echo 0)
  log "turn $TURN ($1): $AGENT $MODEL $EFFORT, cores $CORES, ${MB} MB, at most $(( $3 / 60 )) min"
  echo "$unit" > "$S/indep_$ID.unit"
  t0=$(date +%s)
  ( cd "$DIR" && exec systemd-run --user --scope --quiet --slice=swarm.slice --unit="$unit" -p "MemoryMax=${MB}M" \
      -p MemorySwapMax=0 -p OOMPolicy=continue taskset -c "$CORES" timeout -k 60 "$3" "${CMD[@]}" ) \
    < /dev/null >> "$S/indep_$ID.jsonl" 2>> "$S/indep_$ID.err"
  rc=$?
  systemctl --user stop "$unit.scope" 2>/dev/null   # whatever the agent left running
  rm -f "$S/indep_$ID.unit"
  DT=$(( $(date +%s) - t0 ))
  if [ "$AGENT" = claude ]; then   # the last message: the result event of this turn
    tail -c +$((off + 1)) "$S/indep_$ID.jsonl" | python3 -c '
import json, sys
r = None
for l in sys.stdin:
    try: d = json.loads(l)
    except ValueError: continue
    if d.get("type") == "result": r = d
if r is not None:
    open(sys.argv[1], "w").write(str(r.get("result") or "") + "\n")
    print("usage: %s turns, %.0f s, cost %s USD" % (r.get("num_turns"), (r.get("duration_ms") or 0) / 1000, r.get("total_cost_usd")))
' "$S/indep_$ID.last.md" > "$S/indep_$ID.usage.tmp" 2>/dev/null
    [ -s "$S/indep_$ID.usage.tmp" ] && log "turn $TURN $(cat "$S/indep_$ID.usage.tmp")"; rm -f "$S/indep_$ID.usage.tmp"
  elif [ -z "$SESSION" ]; then
    SESSION=$(grep '"thread.started"' "$S/indep_$ID.jsonl" | tail -1 | sed 's/.*"thread_id":"\([^"]*\)".*/\1/')
    [ -n "$SESSION" ] && { save_meta; log "session $SESSION; model: $(grep -oh '"model":"[^"]*"' "$HOME"/.codex/sessions/*/*/*/*"$SESSION"*.jsonl 2>/dev/null | sort -u | tr '\n' ' ')"; }
  fi
  n=$(grep -c . "$S/indep_$ID.last.md" 2>/dev/null || echo 0)
  log "turn $TURN ended: rc $rc after $((DT / 60)) min$( [ "$rc" = 124 ] && echo ' (time limit)'); last message: ${n} lines"
  return $rc
}

# --- the launcher's loop (detached): --run <ID> new|resume ----------------------------------------------------------
supervise() {
  local kind=$1 rc left wrap restarts=0 v
  load_meta
  echo $$ > "$S/indep_$ID.pid"
  for v in $(compgen -e | grep -E '^CLAUDE'); do unset "$v"; done   # no link to the caller's Claude session
  n=$(awk -F, '{ n = 0; for (i = 1; i <= NF; i++) { split($i, r, "-"); n += (r[2] == "" ? 1 : r[2] - r[1] + 1) } print n }' <<< "$CORES")
  export OMP_NUM_THREADS=$n OPENBLAS_NUM_THREADS=$n MKL_NUM_THREADS=$n NUMEXPR_NUM_THREADS=$n
  total=$(( $(awk '/MemTotal/ {print int($2/1048576)}' /proc/meminfo) - 6 )); [ "$total" -ge 4 ] || total=4
  systemctl --user set-property --runtime swarm.slice "MemoryMax=${total}G" MemorySwapMax=0 2>/dev/null || true
  if [ "$kind" = new ]; then
    aimtxt=""; [ -f "$DIR/AIM.md" ] && aimtxt=", AIM.md (the aim of the project's current round)"
    run_turn new "You are working alone on a problem. Read RULES.md (how you work)$aimtxt and BRIEF.md (the problem and \
your setup) in this directory, then work on it. You started at $(hm "$START"); your time limit ends at $(hm "$DEADLINE") \
(workstation time; the command date shows it). Nobody will answer questions: decide for yourself." \
      $(( DEADLINE + GRACE - $(date +%s) )); rc=$?
  else
    run_turn resume "$(cat "$S/indep_$ID.resume")

Your time limit now ends at $(hm "$DEADLINE") (it is also in BRIEF.md). This message is also in INBOX.md. Continue \
your work from NOTES.md and your files." $(( DEADLINE + GRACE - $(date +%s) )); rc=$?
    rm -f "$S/indep_$ID.resume"
  fi
  while :; do
    left=$(( DEADLINE + GRACE - $(date +%s) ))
    [ -n "$SESSION" ] || { log "no session id; giving up (see indep_$ID.err)"; break; }
    if [ -f "$S/indep_$ID.stop" ]; then log "stopped (--stop)"; break; fi
    if [ -f "$S/indep_$ID.msg" ] && [ "$left" -gt 60 ]; then
      m=$(cat "$S/indep_$ID.msg"); rm -f "$S/indep_$ID.msg"
      log "message: resuming"
      run_turn resume "A message for you (it is also in INBOX.md):

$m

Then continue your work. Your time limit still ends at $(hm "$DEADLINE")." "$left"; rc=$?
      continue
    fi
    [ "$rc" = 124 ] && { log "time limit plus $((GRACE / 60)) min reached"; break; }
    if [ "$rc" -gt 128 ] && [ "$restarts" -lt 2 ] && [ "$left" -gt 600 ]; then
      restarts=$((restarts + 1))
      log "the agent died (rc $rc) before its time limit: resuming ($restarts of at most 2)"
      run_turn resume "Your previous run was stopped from outside (most likely a process went above the memory \
limit, or the agent crashed). Check NOTES.md and your files, then continue your work. Your time limit still ends at \
$(hm "$DEADLINE")." "$left"; rc=$?
      continue
    fi
    break
  done
  if [ -n "$SESSION" ]; then
    wrap=""
    if [ -f "$S/indep_$ID.stop" ] || [ "$rc" = 124 ]; then
      wrap="Your time is up and your run has been stopped."
    elif [ ! -s "$DIR/result.md" ]; then
      if [ "$rc" != 0 ] && [ "$rc" -lt 128 ] && [ "${DT:-0}" -lt 120 ]; then log "the agent failed at once (rc $rc; see indep_$ID.err): no final turn"
      else wrap="You stopped without writing result.md."; fi
    fi
    if [ -n "$wrap" ]; then
      log "final turn"
      run_turn resume "$wrap Now bring result.md up to date with everything you have: what you proved, with complete \
arguments; what remains open; the ideas you did not pursue and what you would try next. Start no new computations: you \
have $((FINAL / 60)) minutes. Then stop." "$FINAL"
    fi
  fi
  [ -f "$S/indep_$ID.msg" ] && log "a message was not delivered: $S/indep_$ID.msg"
  rm -f "$S/indep_$ID.stop" "$S/indep_$ID.pid"
  log "launcher exits after $TURN turns ($([ -s "$DIR/result.md" ] && echo 'result.md present' || echo 'no result.md'))"
}

# --- launch --------------------------------------------------------------------------------------------------------
launch() {
  local secs rules avail n
  ID=$1; AGENT=$2; CORES=$3; MB=$4
  check_id "$ID"
  case $AGENT in codex|claude) ;; *) die "agent: codex or claude" ;; esac
  [[ "$CORES" =~ ^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$ ]] || die "cores like 12-15"
  [[ "$MB" =~ ^[0-9]+$ ]] && [ "$MB" -ge 512 ] || die "memory in MB, at least 512"
  secs=$(secs_of "$5") || exit 2
  [ -f "swarm/$ID/BRIEF.md" ] || die "no swarm/$ID/BRIEF.md"
  DIR="$LR/$ID"
  [ -e "$DIR" ] && die "$DIR exists already"
  alive "$ID" && die "lane $ID is running"
  command -v "$AGENT" > /dev/null || die "$AGENT not found"
  rules=rules/INDEPENDENT_LANE.md
  if [ ! -f "$rules" ]; then   # until the drafts move into rules/
    rules=swarm/ORCH/drafts/INDEPENDENT_LANE.md; [ -f "$rules" ] || die "no rules/INDEPENDENT_LANE.md"
    echo "independent_lane: rules/INDEPENDENT_LANE.md missing; using $rules"
  fi
  avail=$(awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo)
  [ "$MB" -le "$avail" ] || echo "independent_lane: warning: ${MB} MB asked, ${avail} MB available now"
  MODEL=${LANE_MODEL:-}; EFFORT=${LANE_EFFORT:-xhigh}
  [ -n "$MODEL" ] || { [ "$AGENT" = codex ] && MODEL=gpt-6.2-astra || MODEL=fable; }
  SESSION=""; [ "$AGENT" = claude ] && SESSION=$(cat /proc/sys/kernel/random/uuid)
  START=$(date +%s); DEADLINE=$((START + secs))
  n=$(awk -F, '{ n = 0; for (i = 1; i <= NF; i++) { split($i, r, "-"); n += (r[2] == "" ? 1 : r[2] - r[1] + 1) } print n }' <<< "$CORES")
  mkdir -p "$DIR" || die "cannot create $DIR"
  cp "swarm/$ID/BRIEF.md" "$DIR/BRIEF.md"
  cat >> "$DIR/BRIEF.md" <<EOF

## Setup at the start

- Started: $(hm "$START") (workstation time; the command date shows it). Time limit: $(span "$5"), until $(hm "$DEADLINE").
- Cores: $n ($CORES). Memory: $MB MB for all your processes together.
EOF
  cp "$rules" "$DIR/RULES.md"
  aimf=rounds/$(cat rounds/CURRENT 2>/dev/null)/aim.md   # the current round's aim (the user, 7 Dec 2026)
  if [ "${LANE_NO_AIM:-0}" = 1 ]; then echo "independent_lane: LANE_NO_AIM=1: the lane gets no AIM.md"
  elif grep -q '[^[:space:]]' "$aimf" 2>/dev/null; then cp "$aimf" "$DIR/AIM.md"
  else echo "independent_lane: warning: no $aimf (or it is empty): the lane gets no AIM.md"; fi
  : > "$DIR/NOTES.md"; : > "$DIR/INBOX.md"
  rm -f "$S/indep_$ID".{stop,msg,resume,last.md,unit}
  echo "$CORES" > "$S/$ID.cores"
  save_meta
  log "launch: $AGENT $MODEL $EFFORT, cores $CORES, ${MB} MB, $DIR, limit $5 until $(hm "$DEADLINE"), stop at +$((GRACE / 60)) min"
  setsid nohup bash "$SELF" --run "$ID" new < /dev/null >> "$S/indep_$ID.err" 2>&1 &
  echo "lane $ID started: $AGENT $MODEL ($EFFORT), cores $CORES, $MB MB, in ${DIR/#$HOME/\~}"
  echo "  time limit until $(hm "$DEADLINE"); stopped at +$((GRACE / 60)) min, then a final turn of at most $((FINAL / 60)) min"
  echo "  log swarm/.state/indep_$ID.log; status line: head -1 ${DIR/#$HOME/\~}/NOTES.md (or swarm/sw status)"
}

# --- collect -------------------------------------------------------------------------------------------------------
collect() {
  local force=${1:-} dest f rel size big=0 n=0 ign
  DIR="$LR/$ID"; [ -f "$S/indep_$ID.meta" ] && load_meta
  [ -d "$DIR" ] || die "no $DIR"
  if alive "$ID" && [ "$force" != --force ]; then die "lane $ID is still running (--force copies anyway)"; fi
  dest="swarm/$ID/lane"
  if [ -e "$dest" ]; then [ "$force" = --force ] || die "$dest exists (--force replaces it)"; rm -rf "$dest"; fi
  mkdir -p "$dest"
  : > "$dest/SHA256SUMS.txt.tmp"
  while IFS= read -r -d '' f; do
    rel=${f#"$DIR"/}
    if [ -L "$f" ] || [ ! -f "$f" ]; then echo "  skipped (not a regular file): $rel"; continue; fi
    size=$(stat -c %s "$f")
    if [ "$size" -gt 2097152 ]; then
      [ "$big" = 0 ] && printf 'Files of %s not copied (over 2 MB): sha256, size in bytes, path (relative to it)\n\n' "${DIR/#$HOME/\~}" > "$dest/NOT_COPIED.txt"
      printf '%s  %s  %s\n' "$(sha256sum < "$f" | cut -d' ' -f1)" "$size" "$rel" >> "$dest/NOT_COPIED.txt"
      big=$((big + 1)); continue
    fi
    mkdir -p "$dest/$(dirname "$rel")"
    cp -p "$f" "$dest/$rel"
    (cd "$dest" && sha256sum "$rel") >> "$dest/SHA256SUMS.txt.tmp"
    n=$((n + 1))
  done < <(find "$DIR" \( -name .git -o -name .claude \) -prune -o \( -type f -o -type l \) -print0 | sort -z)
  mv "$dest/SHA256SUMS.txt.tmp" "$dest/SHA256SUMS.txt"
  (cd "$dest" && sha256sum --quiet -c SHA256SUMS.txt) || die "copy check failed"
  echo "copied $n files into $dest (checked against SHA256SUMS.txt)"
  [ "$big" -gt 0 ] && echo "not copied (over 2 MB): $big files, listed with their hashes in $dest/NOT_COPIED.txt"
  ign=$(cd "$dest" && find . -type f -print0 | git check-ignore --stdin -z 2>/dev/null | tr '\0' '\n')
  [ -n "$ign" ] && { echo "git ignores these copies (evidence: git add -f, keeping the names the lane links to and SHA256SUMS.txt lists):"; echo "$ign" | sed 's/^/  /'; }
  echo "logs (not copied): swarm/.state/indep_$ID.{log,jsonl,err,last.md}"
}

# --- commands ------------------------------------------------------------------------------------------------------
case ${1:-} in
  --run) ID=${2:?}; check_id "$ID"; supervise "${3:-new}" ;;
  --collect) ID=${2:-}; check_id "$ID"; collect "${3:-}" ;;
  --stop)
    ID=${2:-}; check_id "$ID"; alive "$ID" || die "lane $ID is not running"
    touch "$S/indep_$ID.stop"; stop_turn; echo "lane $ID: stopping; the final turn follows (log swarm/.state/indep_$ID.log)" ;;
  --message)
    ID=${2:-}; check_id "$ID"; [ -f "${3:-}" ] || die "usage: --message <ID> <file>"
    alive "$ID" || die "lane $ID is not running (an ended lane: --resume <ID> <file> <hours>)"
    load_meta; inbox "$3"; cp "$3" "$S/indep_$ID.msg"; stop_turn
    echo "lane $ID: message appended to INBOX.md; the current turn is stopped and the session resumed with it" ;;
  --resume)
    ID=${2:-}; check_id "$ID"; [ -f "${3:-}" ] && [ -n "${4:-}" ] || die "usage: --resume <ID> <file> <hours>"
    alive "$ID" && die "lane $ID is running (a message: --message <ID> <file>)"
    load_meta; [ -n "$SESSION" ] || die "no session id in swarm/.state/indep_$ID.meta"
    secs=$(secs_of "$4") || exit 2
    DEADLINE=$(( $(date +%s) + secs )); save_meta
    inbox "$3"; cp "$3" "$S/indep_$ID.resume"; rm -f "$S/indep_$ID.stop" "$S/indep_$ID.msg"
    printf -- '- Resumed %s: the time limit now ends at %s.\n' "$(date '+%Y-%m-%d %H:%M')" "$(hm "$DEADLINE")" >> "$DIR/BRIEF.md"
    log "resume: limit $4 until $(hm "$DEADLINE")"
    setsid nohup bash "$SELF" --run "$ID" resume < /dev/null >> "$S/indep_$ID.err" 2>&1 &
    echo "lane $ID resumed until $(hm "$DEADLINE") (log swarm/.state/indep_$ID.log)" ;;
  -h|--help|"") usage ;;
  -*) die "unknown option $1" ;;
  *) [ $# -eq 5 ] || usage; launch "$@" ;;
esac
