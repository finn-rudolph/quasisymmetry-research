#!/usr/bin/env bash
# Last updated 2026-12-12 20:42 by the orchestrator (Codex)
# Tests of swarm/ORCH/watch_cluster_local.sh and swarm/ORCH/open_round.sh (and `swarm/sw status --tsv`) in a scratch
# repository with a fake ssh and fake independent-lane launchers: no cluster, nothing in this repository changes.
#   bash swarm/ORCH/test_watch_open_round.sh        (about a minute; exit 1 if a check fails)
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
T=$(mktemp -d) F=$T/repo
PIDS=()
cleanup() { local p; for p in "${PIDS[@]}"; do kill "$p" 2>/dev/null; done; rm -rf "$T"; }
trap cleanup EXIT
NP=0 NF=0
pass() { NP=$((NP + 1)); echo "ok   $1"; }
failx() { NF=$((NF + 1)); echo "FAIL $1"; printf '%s\n' "$OUT" | sed 's/^/     | /' | head -30; }
# expect <name> <rc> [<regex that must match OUT> | !<regex that must not>]...
expect() {
  local name=$1 rc=$2 r; shift 2
  [ "$RC" = "$rc" ] || { failx "$name (exit $RC, expected $rc)"; return; }
  for r in "$@"; do
    case $r in
      !*) if printf '%s\n' "$OUT" | grep -qE -- "${r#!}"; then failx "$name (output matches ${r#!})"; return; fi ;;
      *) printf '%s\n' "$OUT" | grep -qE -- "$r" || { failx "$name (output lacks $r)"; return; } ;;
    esac
  done
  pass "$name"
}
# the watcher in the scratch repository: <seconds>; a run that wakes nobody ends by timeout (exit 124)
watch() {
  OUT=$(cd "$F" && PATH="$T/bin:$PATH" SW_LANES="$F/lanes" FAKE_Q="$T/q.txt" FAKE_SACCT="$T/sacct.txt" \
        FAKE_FAIL="$T/fail" WATCH_POLL=1 timeout "${1:-4}" bash swarm/ORCH/watch_cluster_local.sh 2>&1); RC=$?
}
openr() { OUT=$(cd "$F" && PATH="$T/bin:$PATH" SW_LANES="$F/lanes" FAKE_Q="$T/q.txt" FAKE_FAIL="$T/fail" \
               swarm/ORCH/open_round.sh "$@" 2>&1); RC=$?; }
age() {   # <ID> <minutes>: pretend the watcher has seen the lane's status line unchanged for that long
  local s=$F/swarm/.state/watch_status.txt
  awk -v id="$1" -v t=$(( $(date +%s) - $2 * 60 )) '$1 == id { $3 = t } { print }' "$s" > "$s.x" && mv "$s.x" "$s"
}
row() {   # <ID> <new State>: set the lane's State cell in R99's LANES.md
  sed -i "s/^| $1 |\(.*\)| [^|]* |\$/| $1 |\1| $2 |/" "$F/rounds/R99/LANES.md"
}
fakelauncher() {   # <ID>: a live process whose command line names independent_lane, as swarm/sw checks
  bash -c 'exec -a independent_lane_fake sleep 600' & PIDS+=($!); echo $! > "$F/swarm/.state/indep_$1.pid"
}

# --- the scratch repository -----------------------------------------------------------------------------------------
mkdir -p "$T/bin" "$F/swarm/ORCH" "$F/swarm/.state" "$F/rounds/R99" "$F/lanes"
cat > "$T/bin/ssh" <<'EOF'
#!/usr/bin/env bash
[ -e "${FAKE_FAIL:-/nonexistent}" ] && { echo "ssh: fake failure" >&2; exit 255; }
case "$*" in *squeue*) cat "$FAKE_Q" ;; *sacct*) cat "${FAKE_SACCT:-/dev/null}" ;; *) exit 1 ;; esac
EOF
chmod +x "$T/bin/ssh"
cp "$ROOT/swarm/sw" "$F/swarm/sw"
cp "$ROOT/swarm/ORCH/watch_cluster_local.sh" "$ROOT/swarm/ORCH/open_round.sh" "$F/swarm/ORCH/"
cp -r "$ROOT/rounds/template" "$F/rounds/template"
echo R99 > "$F/rounds/CURRENT"
cat > "$F/rounds/R99/LANES.md" <<'EOF'
Last updated 2026-11-28 12:00 by the orchestrator

# Round 99: lanes

## Next lanes

At most three lines.

- M7: a next lane; repository, Opus
  its second line

### Referee proposals

- X2-a. A grouped proposal
  and its source

### Earlier rounds

- M5-a. Another grouped proposal
- <problem; setup>

## Lanes

Next free IDs: M9 (Claude), X3 (Codex).

| ID | Problem | Setup | Started | State |
|---|---|---|---|---|
| M1 | repo lane | Opus | 28 Nov | running |
| M2 | repo lane | Opus | 28 Nov | PAUSED 10:00 for REQA |
| M3 | repo lane | Opus | 28 Nov | ENDED 11:00 (usage) |
| M4 | repo lane, no NOTES.md yet | Opus | 28 Nov | running |
| I1 | independent | Astra | 28 Nov | running |
| I2 | independent, launcher gone | Astra | 28 Nov | running |
| X2 | codex | Astra | 28 Nov | DROPPED |
EOF
cat > "$F/rounds/R99/JOBS.md" <<'EOF'
# Round 99: cluster requests and jobs

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 11-28 09:00 | - | NOTE | - | Round 99 log opened. Jobs of earlier rounds still running: one NOTE row each below. |
| 11-28 09:00 | X1/OLD | NOTE | 29000001 | X1/OLD (round 98): an answer [1] closes the gate; X1 resumes on it |
| 11-28 09:10 | M1/REQA | REQ | - | rerun at 65521 (swarm/M1/cluster/README.md) |
| 11-28 09:20 | M1/REQA | SUB | 30000001, 30000002-30000004 (p = 65521) | four primes, 8 cores, 32G, 6 h |
EOF
printf '| 11-28 09:30 | M2/ARR | SUB | 31000005 (array 1-4) | an array, 1 core each; %s |\n' \
  "$(printf 'é%.0s' {1..400})" >> "$F/rounds/R99/JOBS.md"   # long details with multibyte characters
for i in 1 2 3 4; do mkdir -p "$F/swarm/M$i"; echo "# brief" > "$F/swarm/M$i/BRIEF.md"; done
for i in 1 2 3; do printf 'STATUS 12:00 | now: M%s works | since last: - | next: -\n\nnotes\n' "$i" > "$F/swarm/M$i/NOTES.md"; done
for i in 1 2 3; do mkdir -p "$F/lanes/I$i"; printf 'STATUS 12:00 | now: I%s works\n' "$i" > "$F/lanes/I$i/NOTES.md"; done
touch -d '-3 hours' "$F/swarm/M2/NOTES.md" "$F/swarm/M3/NOTES.md" "$F/lanes/I2/NOTES.md"
fakelauncher I1; fakelauncher I3      # I3 runs without a row in LANES.md
bash -c 'exit 0' & wait $!; echo $! > "$F/swarm/.state/indep_I2.pid"   # a launcher that has exited
printf '30000001 M1-reqa RUNNING\n30000002 M1-reqa RUNNING\n29000001 X1-old RUNNING\n' > "$T/q.txt"
git -C "$F" init -q && git -C "$F" -c user.name=t -c user.email=t@t commit -q --allow-empty -m "first" \
  && git -C "$F" -c user.name=t -c user.email=t@t commit -q --allow-empty -m "the merge" || { echo "git init failed"; exit 1; }

# --- swarm/sw status --tsv ------------------------------------------------------------------------------------------
OUT=$(cd "$F" && SW_LANES="$F/lanes" swarm/sw status --tsv); RC=$?
expect "sw status --tsv: rows not ended, independent lanes by their launcher" 0 \
  $'^M1\trepo\trunning\tswarm/M1/NOTES.md\t[0-9]+$' $'^M2\trepo\tpaused\t' $'^M4\trepo\trunning\t' \
  $'^I1\tindep\trunning\t.*/lanes/I1/NOTES.md\t[0-9]+$' $'^I2\tindep\tended\t' $'^I3\tindep\trunning\t.*\t$' '!^M3' '!^X2'
OUT=$(cd "$F" && SW_LANES="$F/lanes" swarm/sw status); RC=$?
expect "sw status: the same lanes for people" 0 '^M1 +repo +running' '^I2 +indep +ended' '!^M3'

# --- the watcher: what it did before --------------------------------------------------------------------------------
watch; expect "watcher: first run is quiet (baseline)" 124 '^$'
[ -f "$F/swarm/.state/watch_status.txt" ] && grep -q '^I3 1 ' "$F/swarm/.state/watch_status.txt" \
  && ! grep -q '^M3 ' "$F/swarm/.state/watch_status.txt"; RC=$?; OUT=$(cat "$F/swarm/.state/watch_status.txt")
expect "watcher: status state written for the listed lanes only" 0
echo '| 11-28 13:00 | M1/REQB | REQ | - | one more run (swarm/M1/cluster/README.md) |' >> "$F/rounds/R99/JOBS.md"
watch; expect "watcher: a new REQ row wakes" 0 'new cluster request' 'M1/REQB'
watch; expect "watcher: ... once" 124 '^$'
echo "11-28 13:05:00 launcher exits after 3 turns" >> "$F/swarm/.state/indep_I2.log"
watch; expect "watcher: a launcher exiting wakes" 0 'paused or ended' 'independent I2'
echo "11-28 13:06:00 launcher exits after 1 turns (rc 0)" >> "$F/swarm/.state/claude_M1.log"
watch; expect "watcher: a Claude launcher exiting wakes" 0 'paused or ended' 'Claude M1'
watch; expect "watcher: ... once" 124 '^$'
printf '30000002 M1-reqa RUNNING\n29000001 X1-old RUNNING\n' > "$T/q.txt"; echo "30000001 M1-reqa FAILED 01:00:00" > "$T/sacct.txt"
watch; expect "watcher: a job leaving the queue wakes" 0 'finished:' '30000001 M1-reqa FAILED' 'still queued: 2 jobs'
printf '29000001 X1-old RUNNING\n' > "$T/q.txt"; echo "30000002 gen-M1 COMPLETED 00:10:00" > "$T/sacct.txt"
watch; expect "watcher: a generator that COMPLETED does not wake" 124 '^$'
touch "$T/fail"; printf '' > "$T/q.txt"
watch; expect "watcher: ssh down: quiet retries" 124 '^$'
grep -q 29000001 "$F/swarm/.state/watch_queue.txt"; RC=$?; OUT=$(cat "$F/swarm/.state/watch_queue.txt")
expect "watcher: ssh down: queue snapshot kept" 0
rm "$T/fail"; echo "29000001 X1-old COMPLETED 30:00:00" > "$T/sacct.txt"
watch; expect "watcher: the last job leaving wakes" 0 '29000001 X1-old COMPLETED' 'still queued: 1 jobs'
printf '31000009_[1-9] Z9-census PENDING\n' > "$T/q.txt"; watch
expect "watcher: a new job does not wake" 124 '^$'
printf '' > "$T/q.txt"; OUT=$(cd "$F" && PATH="$T/bin:$PATH" SW_LANES="$F/lanes" FAKE_Q="$T/q.txt" WATCH_POLL=1 \
  WATCH_IGNORE=' Z9-' timeout 4 bash swarm/ORCH/watch_cluster_local.sh 2>&1); RC=$?
expect "watcher: WATCH_IGNORE jobs do not wake" 124 '^$'

# --- the watcher: status lines --------------------------------------------------------------------------------------
age M1 100; watch; expect "status: a running lane's line unchanged for 90 min wakes" 0 \
  'status line of M1 \(repo, running\) unchanged for 100 min: STATUS 12:00 \| now: M1 works' '!M2|M4|I1|I2|I3'
watch; expect "status: ... once per episode" 124 '^$'
age M1 300; watch; expect "status: ... even later" 124 '^$'
sed -i '1s/.*/STATUS 13:00 | now: M1 goes on/' "$F/swarm/M1/NOTES.md"
watch; expect "status: a changed line is fresh" 124 '^$'
age M1 95; watch; expect "status: changed, then stale: wakes again" 0 'M1 \(repo, running\) unchanged for 95 min: STATUS 13:00'
age M2 500; watch; expect "status: a paused lane is never stale" 124 '^$'
sed -i '1s/.*/STATUS 13:30 | now: M1 waits for REQB/' "$F/swarm/M1/NOTES.md"
row M1 'PAUSED 14:00 for REQB'; watch; expect "status: a lane pausing with a new line" 124 '^$'
age M1 200; touch -d '-5 hours' "$F/swarm/M1/NOTES.md"; watch; expect "status: ... paused for hours" 124 '^$'
age M1 300; row M1 'RESUMED 15:00'; watch; expect "status: a resumed lane's clock restarts at the resumption" 124 '^$'
age M1 91; watch; expect "status: ... and runs from there" 0 'M1 \(repo, resumed\) unchanged for 91 min'
age M4 120; watch; expect "status: a running lane without NOTES.md" 0 'M4 \(repo, running\) unchanged for 120 min: \(no status line: swarm/M4/NOTES.md\)'
age I1 100; age I2 100; watch
expect "status: an independent lane (running launcher)" 0 'I1 \(indep, running\) unchanged for 100 min' '!I2'
age I3 100; watch; expect "status: an independent lane without a row" 0 'I3 \(indep, running\)'
sed -i '1s/.*/STATUS 13:10 | URGENT: msolve -S does not saturate (K44) | now: checking/' "$F/swarm/M2/NOTES.md"
watch; expect "urgent: a paused lane's URGENT line wakes" 0 'URGENT in the status line of M2 \(repo, paused\): STATUS 13:10 \| URGENT: msolve -S'
watch; expect "urgent: ... once" 124 '^$'
sed -i '1s/.*/STATUS 14:10 | URGENT: msolve -S does not saturate (K44) | now: still checking/' "$F/swarm/M2/NOTES.md"
watch; expect "urgent: the same URGENT text in an updated line does not wake" 124 '^$'
sed -i '1s/.*/STATUS 14:20 | URGENT: -P 0 answers are not certificates | now: x/' "$F/swarm/M2/NOTES.md"
watch; expect "urgent: a new URGENT text wakes" 0 'M2 .*URGENT: -P 0 answers'
sed -i '1s/.*/STATUS 14:30 | URGENT: found a sign error in qslib | now: x/' "$F/lanes/I2/NOTES.md"
watch; expect "urgent: an independent lane whose launcher exited" 0 'URGENT in the status line of I2 \(indep, ended\)'
sed -i '1s/.*/STATUS 14:40 | now: fixed/' "$F/lanes/I2/NOTES.md"; watch; RC=$RC
sed -i '1s/.*/STATUS 14:50 | URGENT: found a sign error in qslib | now: again/' "$F/lanes/I2/NOTES.md"
watch; expect "urgent: an URGENT text that went and came back wakes" 0 'I2 .*URGENT: found a sign error'
row M2 'ENDED 15:00'; watch
grep -q '^M2 ' "$F/swarm/.state/watch_status.txt"; RC=$?; OUT=$(cat "$F/swarm/.state/watch_status.txt")
expect "status: an ended lane leaves the state" 1
rm "$F/swarm/.state/watch_status.txt"; touch -d '-2 hours' "$F/swarm/M1/NOTES.md"
watch; expect "status: no state (after open_round): a line first seen counts from its NOTES.md" 0 \
  'M1 \(repo, resumed\) unchanged for 1[12][0-9] min' 'I2 .*URGENT' '!M4'
row M2 'PAUSED 10:00 for REQA'   # restore the fixture for open_round

# --- open_round.sh --------------------------------------------------------------------------------------------------
H=$(git -C "$F" rev-parse HEAD) H1=$(git -C "$F" rev-parse HEAD~1)
printf '30000002 M1-reqa PENDING\n29000001 X1-old RUNNING\n31000005_[3-4] M2-arr PENDING\n31000005_1 M2-arr RUNNING\n31000005_2 M2-arr RUNNING\n32000000 M9-what RUNNING\n' > "$T/q.txt"
ls "$F/swarm/.state"/watch_*.txt > "$T/ws_before"
openr --dry-run 100
expect "open_round --dry-run: reports" 0 "would record the last merge commit .*$H" 'warning: no rounds/R100/aim.md' \
  'would carry from R99.s LANES.md the rows of the lanes not ended or dropped: M1, M2, M4, I1, I2$' \
  'would carry 3 item' 'next free IDs: M9, X3' 'would write 4 NOTE row' 'no request found for: 32000000' \
  'would write rounds/CURRENT: R100 \(now R99\)' 'would delete .*watch_nreq.txt watch_queue.txt watch_status.txt' \
  "^Last merge commit: \`$H\`" '^\| M1 \| repo lane' '^\| I2 \|' '!^\| M3 \|' '!^\| X2 \|' '!^\| I3 \|' \
  '^- M7: a next lane' '^  its second line' '!<problem; setup>' '^Next free IDs: M9 \(Claude\), X3 \(Codex\)' \
  '^\| [0-9-]+ [0-9:]+ \| M1/REQA \| NOTE \| 30000002 \| PENDING at the opening \(job M1-reqa\)\. Submitted in R99, SUB row 11-28 09:20: four primes' \
  '^\| [0-9-]+ [0-9:]+ \| X1/OLD \| NOTE \| 29000001 \| RUNNING .*From R99.s NOTE row 11-28 09:00: X1/OLD \(round 98\)' \
  '^\| [0-9-]+ [0-9:]+ \| M2/ARR \| NOTE \| 31000005 \| array tasks \(squeue lines\): PENDING 1, RUNNING 2' \
  '^\| [0-9-]+ [0-9:]+ \| \? \| NOTE \| 32000000 \| RUNNING .*name its request by hand' \
  'Round 100 log opened\. Jobs of earlier rounds still running: one NOTE row each below' 'Fill in by hand:'
expect "open_round: grouped proposals in the preview" 0 '^### Referee proposals$' '^- X2-a\. A grouped' \
  '^  and its source$' '^### Earlier rounds$' '^- M5-a\. Another grouped'
[ "$(cat "$F/rounds/CURRENT")" = R99 ] && [ ! -e "$F/rounds/R100" ] && ls "$F/swarm/.state"/watch_*.txt | cmp -s - "$T/ws_before"
RC=$?; expect "open_round --dry-run: changes nothing" 0
openr 100 nonsense; expect "open_round: a bad commit is refused" 2 'not a commit'
touch "$T/fail"; openr 100; rm "$T/fail"
[ -e "$F/rounds/R100" ] && RC="$RC, R100 created"
expect "open_round: ssh down: refuses, nothing written" 2 'squeue over ssh failed'
openr 100 HEAD~1
[ -e "$F/rounds/R100" ] && RC="$RC, R100 created"
expect "open_round: no aim.md: refuses, nothing written" 2 'no rounds/R100/aim.md .*ask the user'
mkdir -p "$F/rounds/R100"; echo 'the aim' > "$F/rounds/R100/aim.md"   # the round's aim, written before the opening
cp -r "$F/rounds" "$T/rounds_saved"
openr 100 HEAD~1
expect "open_round: opens R100" 0 'filled the existing rounds/R100/ \(kept: aim.md\)' "$H1" 'wrote rounds/CURRENT: R100 \(was R99\)' 'git add rounds/R100 rounds/CURRENT'
L=$F/rounds/R100/LANES.md J=$F/rounds/R100/JOBS.md
OUT=$(cat "$L" "$J" "$F/rounds/CURRENT"; ls "$F/swarm/.state"); RC=0
expect "open_round: the new files" 0 "^Last merge commit: \`$H1\` \(.*\"first\"\)" '^# Round 100: lanes' \
  'opened .* after round 99.s close' '^\| M1 \| repo lane' '^- M7: a next lane' '^### Referee proposals$' '^- M5-a\.' '^# Round 100: cluster' \
  '^\| [0-9-]+ [0-9:]+ \| M1/REQA \| NOTE \| 30000002 \|' '^R100$' '!watch_' '!Round <n>' '!<n-1>' '!<date>' \
  '!<MM-DD HH:MM>' '!<YYYY' '!M<n>'
iconv -f UTF-8 -t UTF-8 "$J" > /dev/null 2>&1; RC=$?; OUT=$(grep -F 'M2/ARR' "$J")
expect "open_round: long details cut at a character, marked" 0 'ééé\.\.\. \|$'
head -1 "$L" | grep -qE '^Last updated [0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2} by the orchestrator'; RC=$?; OUT=$(head -1 "$L")
expect "open_round: Last updated line" 0
OUT=$(cd "$F" && SW_LANES="$F/lanes" swarm/sw status --tsv | cut -f1 | tr '\n' ' '); RC=$?
expect "open_round: sw status reads the new round" 0 '^M1 M2 M4 I1 I2 I3 $'
watch; expect "open_round: the watcher starts afresh on the new round" 0 'I2 .*URGENT' '!new cluster request'
openr 100; expect "open_round: an existing round is refused" 2 'LANES.md exists: R100 is open already'
rm -rf "$F/rounds"; cp -r "$T/rounds_saved" "$F/rounds"
mkdir -p "$F/rounds/R100"; echo 'the strategy' > "$F/rounds/R100/STRATEGY.md"   # a folder made before the opening
openr --dry-run --no-jobs 100
expect "open_round --dry-run: an existing folder without LANES.md is used" 0 'would fill the existing rounds/R100/ \(kept: (STRATEGY.md aim.md|aim.md STRATEGY.md)\)' '!warning: no rounds/R100/aim.md'
openr --no-jobs 100
OUT="$OUT"$'\n'$(cat "$F/rounds/R100/STRATEGY.md"; ls "$F/rounds/R100" | tr '\n' ' ')
expect "open_round: an existing folder is filled, its files kept" 0 'filled the existing rounds/R100/ \(kept: (STRATEGY.md aim.md|aim.md STRATEGY.md)\)' \
  '^the strategy$' 'JOBS.md' 'LANES.md' 'STRATEGY.md' 'aim.md'
rm -rf "$F/rounds"; cp -r "$T/rounds_saved" "$F/rounds"
openr --no-jobs 100
OUT="$OUT"$'\n'$(cat "$F/rounds/R100/JOBS.md")
expect "open_round --no-jobs: no ssh, JOBS.md asks for the rows" 0 'no jobs listed' \
  'Jobs of earlier rounds still running: <not listed yet' '!\| NOTE \| 3[0-9]+ \|'

echo "$NP passed, $NF failed"
[ "$NF" = 0 ]
