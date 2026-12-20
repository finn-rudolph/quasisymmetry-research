#!/usr/bin/env bash
# Integration test with stand-ins for the two agent CLIs. No calls to models.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
src=$PWD
temp=$(mktemp -d "$PWD/swarm/.state/pressure-test.XXXXXXXX")
trap 'rm -rf -- "$temp"' EXIT
export HOME=$temp PATH=$temp/bin:/usr/bin:/bin
unset PRESSURE_ALLOW_CLAUDE
mkdir -p "$temp"/{bin,checkout}
cd "$temp/checkout"
mkdir -p rounds/R24 swarm/{.state,ORCH,X1,M2} lean-pressure/.lake/packages lean
echo '/.lake/' >lean-pressure/.gitignore
echo '/.state/' >swarm/.gitignore
mkdir -p "$HOME"/{.elan/bin,test-toolchain/bin}
printf '%s\n' '#!/bin/sh' 'echo "$HOME/test-toolchain/bin/lake"' >"$HOME/.elan/bin/elan"
chmod +x "$HOME/.elan/bin/elan"
for tool in lake lean; do cp /usr/bin/true "$HOME/test-toolchain/bin/$tool"; done
p=swarm/.state/claude-python
mkdir -p "$p"/{runtime/bin,venv/bin} "$HOME/site-lib"
cp /usr/bin/true "$p/runtime/bin/python"
ln -s ../../runtime/bin/python "$p/venv/bin/python"
ln -s "$HOME/site-lib" "$p/venv/lib"
echo sample > "$HOME/site-lib/probe"
echo "home = $PWD/$p/runtime/bin" > "$p/venv/pyvenv.cfg"
cp "$src"/swarm/ORCH/{pressure_lane,pressure_review,pressure_proof_review,check_lane_slot}.sh swarm/ORCH/
cp "$src/swarm/sw" swarm/sw
cp "$src/lean/"{check.py,check.sh} lean/
ln -s ../lean/check.py lean-pressure/check.py
ln -s ../lean/check.sh lean-pressure/check.sh
cp "$src/lean-pressure/lakefile.toml" lean-pressure/
echo R24 >rounds/CURRENT
echo "# Lean statement lane X1 · test" >swarm/X1/BRIEF.md
echo "# Lean proof lane M2 · test" >swarm/M2/BRIEF.md
cat >rounds/R24/LANES.md <<'EOF'
| ID | Problem | Setup | Started | State |
| X1 | test | worktree, Astra xhigh, 0-3, 2 GB | today, 4 h | RUNNING. |
| M2 | test | worktree, Opus xhigh, 0-3, 2 GB | today, 4 h | RUNNING. |
EOF
cat >swarm/ORCH/codex_lane.sh <<'EOF'
#!/usr/bin/env bash
set -eu
test "$CODEX_EFFORT" = xhigh
test "$CODEX_MODEL" = gpt-6.3-astra
if [[ $1 == X3 ]]; then
  test "$CODEX_RULES" = rules/lean/PROOF_LANE.md
  test "$SW_CORES" = "8-9"
  grep -Fxq '8-9' "$CODEX_WORKTREE/swarm/.state/X3.cores"
  test -x "$CODEX_WORKTREE/lean-pressure/.lake/toolchain/bin/lake"
  echo "turn 1: new session rules $CODEX_RULES" >swarm/.state/codex_X3.log
  echo complete >"$CODEX_WORKTREE/swarm/X3/result.md"
  echo 'launcher exits after 1 turns' >>swarm/.state/codex_X3.log
  exit 0
fi
test "$CODEX_RULES" = rules/lean/STATEMENT_LANE.md
echo writer >swarm/.state/codex_X1.log
cd "$CODEX_WORKTREE"
mkdir -p lean-pressure/QS/Statements
printf 'module\n-- hidden source\ndef Test : Prop := True\n' >lean-pressure/QS/Statements/Test.lean
echo complete >swarm/X1/result.md
git add -- lean-pressure/QS/Statements/Test.lean swarm/X1/result.md
git commit -qm written
EOF
cat >swarm/ORCH/claude_lane.sh <<'EOF'
#!/usr/bin/env bash
set -eu
test "$CLAUDE_EFFORT" = xhigh
test "$CLAUDE_MODEL" = claude-opus-5-5
test -f "$CLAUDE_WORKTREE/swarm/M2/BRIEF.md"
test -x "$CLAUDE_WORKTREE/lean-pressure/.lake/toolchain/bin/lake"
p="$CLAUDE_WORKTREE/swarm/.state/claude-python"
test -x "$p/venv/bin/python"
test ! -L "$p/venv/lib"
test -f "$p/venv/lib/probe"
grep -Fxq "home = $p/runtime/bin" "$p/venv/pyvenv.cfg"
(
  cd "$CLAUDE_WORKTREE"
  HOME="$CLAUDE_WORKTREE" SW_CORES=4-7 swarm/sw lean-pressure M2 lake --version
)
echo proof >swarm/.state/claude_M2.log
EOF
cat >"$temp/bin/codex" <<'EOF'
#!/usr/bin/env bash
set -eu
[[ $* == *"--model gpt-6.3-astra"* && $* == *'model_reasoning_effort="xhigh"'* ]]
[[ $* == *'proof referee of X3'* ]]
[[ $* == *'swarm/sw lean-pressure X3 lake build'* ]]
[[ $* != *'check.sh'* && $* != *'--comparator'* ]]
echo reviewed >swarm/X3/REVIEW.md
echo '{"type":"turn.completed"}'
EOF
cat >"$temp/bin/claude" <<'EOF'
#!/usr/bin/env bash
set -eu
[[ $* == *"claude-opus-5-5 --effort xhigh"* ]]
p=swarm/X1/review
if [[ $* == *--session-id* ]]; then
  test -x lean-pressure/.lake/toolchain/bin/lean
  grep -q 'def Test' "$p/blind/QS/Statements/Test.lean"
  if grep -q 'hidden source' "$p/blind/QS/Statements/Test.lean"; then exit 1; fi
  echo reconstructed >"$p/back_translation.md"
else
  [[ $* == *--resume* && -s $p/back_translation.md ]]
  echo reviewed >swarm/X1/REVIEW.md
fi
echo '{"type":"result","is_error":false}'
EOF
cat >"$temp/bin/systemd-run" <<'EOF'
#!/usr/bin/env bash
while [[ $# -gt 0 && $1 != taskset ]]; do shift; done
[[ $# -gt 0 ]] || exit 0
exec "$@"
EOF
chmod +x "$temp"/bin/* swarm/ORCH/*.sh
git init -q -b swarm
git config user.email tester@example.invalid
git config user.name Tester
git add -- swarm lean-pressure lean rounds
git commit -qm initial
# Six disjoint blocks, a seventh entrant, overlapping subranges and ORCH cores.
cp rounds/R24/LANES.md "$temp/original"
for i in {1..6}; do
  echo "$((2*i-2))-$((2*i-1))" >"swarm/.state/M$i.cores"
  if (( i > 2 )); then echo "| M$i | test | test | today | RUNNING. |" >>rounds/R24/LANES.md; fi
done
echo 0-1 >swarm/.state/X1.cores
swarm/ORCH/check_lane_slot.sh M6 10-11
if LANE_LIMIT=6 swarm/ORCH/check_lane_slot.sh M7 12-13; then echo 'missed seventh agent'; exit 1; fi
swarm/ORCH/check_lane_slot.sh M7 12-13
if swarm/ORCH/check_lane_slot.sh M6 8-11; then echo 'missed partial overlap'; exit 1; fi
if swarm/ORCH/check_lane_slot.sh M6 16-19; then echo 'missed ORCH cores'; exit 1; fi
# A writer waiting on the cluster has exited and releases its slot.
sed -i '/^| M6 /s/RUNNING[.]/PAUSED./' rounds/R24/LANES.md
swarm/ORCH/check_lane_slot.sh M7 10-11
# Two Lean proof lanes may share a core block; a third, or any other lane, may not.
if swarm/ORCH/check_lane_slot.sh M7 4-5; then echo 'missed overlap with a research lane'; exit 1; fi
mkdir -p swarm/M3 swarm/M7 swarm/M8
echo '# Lean proof lane M3 · test' >swarm/M3/BRIEF.md
echo '# Lean proof lane M7 · test' >swarm/M7/BRIEF.md
echo '# M8 · a research lane' >swarm/M8/BRIEF.md
swarm/ORCH/check_lane_slot.sh M7 4-5
if swarm/ORCH/check_lane_slot.sh M8 4-5; then echo 'missed research lane on proof cores'; exit 1; fi
echo 4-5 >swarm/.state/M7.cores
echo "| M7 | test | test | today | RUNNING. |" >>rounds/R24/LANES.md
echo '# Lean proof lane M8 · test' >swarm/M8/BRIEF.md
if swarm/ORCH/check_lane_slot.sh M8 4-5; then echo 'missed third lane on shared cores'; exit 1; fi
rm -r swarm/M3 swarm/M7 swarm/M8 swarm/.state/M7.cores
cp "$temp/original" rounds/R24/LANES.md
echo 0-3 >swarm/.state/M2.cores
if swarm/ORCH/pressure_lane.sh X1 >/dev/null 2>&1; then echo 'missed core collision'; exit 1; fi
sed -i 's/Opus xhigh, 0-3/Opus xhigh, 4-7/' rounds/R24/LANES.md
git commit -qm setup -- rounds/R24/LANES.md
printf '4-7\n' >swarm/.state/M2.cores
PRESSURE_ALLOW_CLAUDE=1 swarm/ORCH/pressure_lane.sh X1
for i in {1..15}; do
  if grep -qs 'launcher exits' swarm/.state/claude_referee_X1.log; then break; fi
  sleep 1
done
cat swarm/.state/X1.launcher.log swarm/.state/claude_referee_X1.log
grep -q 'review ready at' swarm/.state/claude_referee_X1.log
swarm/sw status --tsv | grep 'worktree.*X1/NOTES.md'
if swarm/ORCH/pressure_lane.sh M2; then echo 'unexpected Claude launch'; exit 1; fi
test ! -e swarm/.state/M2.worktree
PRESSURE_ALLOW_CLAUDE=1 swarm/ORCH/pressure_lane.sh M2
grep -q proof swarm/.state/claude_M2.log
# Check cross-worktree scheduling with the fake toolchain. The fourth
# request must wait, then use whichever of the three slots opens first.
(
  root=$PWD
  wt=$HOME/Code/mhd_wt/M2
  for lock in pressure-check.lock pressure-slot-{audit,queue,1,2,3}.lock; do
    test "$root/swarm/.state/$lock" -ef "$wt/swarm/.state/$lock"
    test "$root/swarm/.state/$lock" -ef "$HOME/Code/mhd_wt/X1/swarm/.state/$lock"
  done
  cd "$wt"
  exec 3<swarm/.state/pressure-slot-1.lock 4<swarm/.state/pressure-slot-2.lock 5<swarm/.state/pressure-slot-3.lock
  flock -n 3 && flock -n 4 && flock -n 5 || exit 1
  HOME="$wt" SW_CORES=4-7 timeout 15 swarm/sw lean-pressure M2 lake --version 3<&- 4<&- 5<&- &
  waiter=$!
  for i in {1..50}; do
    flock -n swarm/.state/pressure-slot-queue.lock true || break
    sleep 0.1
  done
  if flock -n swarm/.state/pressure-slot-queue.lock true; then echo 'missing pressure queue'; exit 1; fi
  kill -0 "$waiter"
  exec 4<&-
  wait "$waiter"
  flock -n swarm/.state/pressure-slot-2.lock true
  flock -n swarm/.state/pressure-slot-queue.lock true
)
# A second audit must wait without holding a slot. Short commands can
# still run. The fake launcher is confined to this temporary worktree.
(
  wt=$HOME/Code/mhd_wt/M2
  cd "$wt"
  cp /usr/bin/true lean-pressure/check.sh.mock
  mv -T lean-pressure/check.sh.mock lean-pressure/check.sh
  exec 6<swarm/.state/pressure-slot-audit.lock
  flock -n 6
  HOME="$wt" SW_CORES=4-7 timeout 15 swarm/sw lean-pressure M2 check.sh 6<&- >audit.log &
  waiter=$!
  for i in {1..50}; do
    grep -q 'waiting for admission' audit.log 2>/dev/null && break
    sleep 0.1
  done
  grep -q 'waiting for admission' audit.log
  for slot in 1 2 3; do flock -n "swarm/.state/pressure-slot-$slot.lock" true; done
  HOME="$wt" SW_CORES=4-7 timeout 5 swarm/sw lean-pressure M2 lake --version 6<&-
  kill -0 "$waiter"
  exec 6<&-
  wait "$waiter"
  flock -n swarm/.state/pressure-slot-audit.lock true
)
# An Astra proof writer must never start the Fable statement review.
mkdir -p swarm/X3
echo '# Lean proof lane X3 · test' >swarm/X3/BRIEF.md
echo '| X3 | test | worktree, Astra xhigh, 8-9, 2 GB | today, 4 h | RUNNING. |' >>rounds/R24/LANES.md
git add -- swarm/X3/BRIEF.md rounds/R24/LANES.md
git commit -qm 'add proof'
swarm/ORCH/pressure_lane.sh X3
for i in {1..15}; do
  kill -0 "$(cat swarm/.state/X3.pid)" 2>/dev/null || break
  sleep 1
done
test ! -e swarm/.state/claude_referee_X3.log
swarm/ORCH/pressure_proof_review.sh X3
grep -q 'referee finished' swarm/.state/codex_referee_X3.log
test -s "$HOME/Code/mhd_wt/X3/swarm/X3/REVIEW.md"
echo PASS
