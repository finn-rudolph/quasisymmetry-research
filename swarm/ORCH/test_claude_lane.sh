#!/usr/bin/env bash
# Offline launcher tests. Use a disposable checkout and fake both model CLIs.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
root=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/bin" "$tmp/repo"
export PATH=$tmp/bin:$PATH SW_LANES=$tmp/lanes
unset CLAUDE_MODEL CLAUDE_EFFORT CLAUDE_MEM_GB CLAUDE_RULES CLAUDE_WORKTREE CLAUDE_HOURS CLAUDE_THREAD CLAUDE_RESUME_MSG
cd "$tmp/repo"
git init -qb swarm
git config user.name Test
git config user.email test@example.invalid
s=swarm/.state
mkdir -p "$s" swarm/ORCH rules rounds/R1
cp "$root"/swarm/ORCH/{claude_lane,codex_lane,launch_research,codex_referee,check_lane_slot}.sh swarm/ORCH/
cp "$root/swarm/sw" swarm/
echo R1 > rounds/CURRENT
echo rules > rules/LANE.md
for id in M1 M2 M3 M4 M5 M6; do
  mkdir -p swarm/$id
  echo brief > swarm/$id/BRIEF.md
done
cores=$(awk '/Cpus_allowed_list/ {print $2}' /proc/self/status)
lane=swarm/ORCH/claude_lane.sh
cat > "$tmp/bin/claude" <<'CLI'
#!/usr/bin/env bash
set -eu
[[ $1 == -p && $* == *"--output-format stream-json"* && $* == *"--permission-mode bypassPermissions"* && $* != *"--settings"* ]]
mode=${@: -2:1}
session=${!#}
echo '{"type":"system","subtype":"init","model":"fake-model"}'
case $mode in
  --session-id) echo "$session" > session ;;
  --resume) [[ $session == "$(cat session)" ]] ;;
  *) exit 7 ;;
esac
reply=done
case $TEST_MODE in
  pause) reply='**PAUSED**: waiting' ;;
  resume) [[ $mode == --resume && $2 == 'Here is 28.'* ]]; echo 419 > swarm/M1/result.md ;;
  deadline)
    if [[ $mode == --session-id ]]; then sleep 30; else
      [[ $2 == 'Wrap up '* ]]; echo partial > swarm/M2/result.md
    fi ;;
  error) echo '{"type":"result","is_error":true,"result":"usage limit"}'; exit 0 ;;
  worktree)
    [[ $2 == *'rules/test.md'* && $2 == *'MISSION.md'* && $PWD == *'other tree' ]]
    echo done > swarm/M4/result.md ;;
  quick) : ;;
  max)
    [[ $* == *'--model claude-fable-5-2 --effort max'* && $SW_MEM_GB == 2 && $SW_CORES == 12-15 ]]
    echo done > swarm/M8/result.md ;;
  paired)
    [[ $* == *'--model claude-fable-5-2 --effort xhigh'* && $SW_MEM_GB == 2 && $SW_CORES == 12-15 ]]
    [[ $SW_MODEL == "Claude Fable 5.2" ]]
    echo done > swarm/M6/result.md ;;
  *) exit 9 ;;
esac
printf '{"type":"result","subtype":"success","num_turns":2,"result":"%s"}\n' "$reply"
CLI
cat > "$tmp/bin/codex" <<'CLI'
#!/usr/bin/env bash
set -eu
[[ $* == *'gpt-6.3-astra'* ]]
if [[ $* == *'You are agent X7 '* ]]; then
  [[ $* == *'model_reasoning_effort="persistent"'* ]]
  echo done > swarm/X7/result.md
  echo '{"type":"turn.completed"}'
  exit 0
fi
[[ $* == *'model_reasoning_effort="xhigh"'* && $* =~ referee[[:space:]]of[[:space:]]lane[[:space:]](M6|X7|M8) ]]
id=${BASH_REMATCH[1]}
[[ -s swarm/$id/result.md ]]
sleep 3  # launch_research checks that the referee is running at two seconds
echo reviewed > swarm/$id/REVIEW.md
echo '{"type":"turn.completed"}'
CLI
cat > "$tmp/bin/systemd-run" <<'CLI'
#!/usr/bin/env bash
set -eu
[[ $* == *'MemoryMax=2G'* ]]
while [[ $1 == -* ]]; do
  if [[ $1 == -p ]]; then shift; fi
  shift
done
if [[ $1 == taskset ]]; then
  [[ $2 == -c && $3 == 12-15 ]]
  shift 3
else
  [[ $1 == codex && $* == *'You are agent X7 '* ]]
fi
exec "$@"
CLI
chmod +x "$tmp/bin/"*
if "$lane" X1 "$cores" 2>/dev/null; then exit 1; fi
if CLAUDE_HOURS=bad "$lane" M1 "$cores" 2>/dev/null; then exit 1; fi
[[ ! -e $s/M1.pid ]]
touch "$s/M1.stop"
TEST_MODE=stop "$lane" M1 "$cores"
[[ ! -e session ]]
rm "$s/M1.stop"
TEST_MODE=pause "$lane" M1 "$cores" 3
[[ $(cat "$s/M1.cores") == "$cores" && ! -f swarm/M1/result.md ]]
grep -q PAUSED "$s/M1.last.md"
echo 'Here is 28.' > addend
TEST_MODE=resume CLAUDE_THREAD=$(cat "$s/M1.thread") CLAUDE_RESUME_MSG=addend "$lane" M1 "$cores"
[[ $(cat swarm/M1/result.md) == 419 && $(cat "$s/M1.last.md") == done ]]
grep -q 'model fake-model, success, 2 turns' "$s/claude_M1.log"
echo 'ok   validation, stop, cluster pause, resume and usage'
TEST_MODE=deadline CLAUDE_HOURS=0.02m CLAUDE_GRACE_MIN=0 "$lane" M2 "$cores"
[[ $(cat swarm/M2/result.md) == partial ]]
grep -q 'rc 124' "$s/claude_M2.log"
if TEST_MODE=error "$lane" M3 "$cores"; then exit 1; fi
grep -q 'launcher exits after 1 turns (rc 1)' "$s/claude_M3.log"
if TEST_MODE=quick "$lane" M5 "$cores" 4; then exit 1; fi
grep -q 'two quick turns' "$s/claude_M5.log"
echo 'ok   real timeout, final turn, failure and quick-turn cutoff'
echo notes > swarm/M6/BRIEF_NOTES.md
echo '| M6 | test | repository, Fable 5.2 xhigh, 12-15, 2 GB, cluster | today, 1 h | RUNNING. |' > rounds/R1/LANES.md
git add -- rounds rules swarm/M4 swarm/M6
git commit -qm fixture -- rounds rules swarm/M4 swarm/M6
git worktree add --quiet --detach "$tmp/other tree"
mv "$tmp/other tree"/swarm/M4/{BRIEF,MISSION}.md
echo test > "$tmp/other tree/rules/test.md"
TEST_MODE=worktree CLAUDE_RULES=rules/test.md CLAUDE_WORKTREE="$tmp/other tree" "$lane" M4 "$cores"
[[ -s "$tmp/other tree/swarm/M4/result.md" && ! -e swarm/M4/result.md && -s $s/M4.thread ]]
echo 'ok   alternate rules, legacy brief and linked worktree'
echo 12-15 > "$s/M6.cores"
REFEREE=astra TEST_MODE=paired swarm/ORCH/launch_research.sh M6
for i in {1..16}; do
  grep -q 'launcher exits after referee turn' "$s/codex_referee_M6.log" && break
  sleep 1
done
[[ -s swarm/M6/REVIEW.md ]]
grep -q 'referee finished' "$s/codex_referee_M6.log"
echo 'ok   Fable 5.2 xhigh research launch and automatic Astra xhigh referee'
mkdir -p swarm/M8
echo brief > swarm/M8/BRIEF.md
echo notes > swarm/M8/BRIEF_NOTES.md
echo 12-15 > "$s/M8.cores"
echo '| M8 | test | repository, Fable 5.2 max, 12-15, 2 GB, cluster | today, 4 h | RUNNING. |' > rounds/R1/LANES.md
git add -- rounds/R1/LANES.md swarm/M8
git commit -qm max -- rounds/R1/LANES.md swarm/M8
REFEREE=astra TEST_MODE=max swarm/ORCH/launch_research.sh M8
for i in {1..16}; do
  grep -q 'launcher exits after referee turn' "$s/codex_referee_M8.log" && break
  sleep 1
done
[[ -s swarm/M8/REVIEW.md ]]
grep -q 'referee finished' "$s/codex_referee_M8.log"
echo 'ok   Fable 5.2 max research launch and automatic Astra xhigh referee'
mkdir -p swarm/X7
echo brief > swarm/X7/BRIEF.md
echo notes > swarm/X7/BRIEF_NOTES.md
echo 12-15 > "$s/X7.cores"
echo '| X7 | test | repository, Astra persistent, 12-15, 2 GB, cluster | today, 5 h | RUNNING. |' > rounds/R1/LANES.md
git add -- rounds/R1/LANES.md swarm/X7
git commit -qm persistent -- rounds/R1/LANES.md swarm/X7
REFEREE=astra swarm/ORCH/launch_research.sh X7
for i in {1..16}; do
  grep -q 'launcher exits after referee turn' "$s/codex_referee_X7.log" && break
  sleep 1
done
[[ -s swarm/X7/REVIEW.md ]]
grep -q 'referee finished' "$s/codex_referee_X7.log"
echo 'ok   Persistent Astra research launch and automatic Astra xhigh referee'
