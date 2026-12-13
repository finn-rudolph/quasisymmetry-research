#!/usr/bin/env bash
# A disposable local watcher with fake queue, launchers, lane status and jobs.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
fixture=$(mktemp -d)
watch=swarm/ORCH/watch_round.sh
cleanup_watch_fixture() {
    ( cd "$fixture" && "$watch" stop >/dev/null 2>&1 ) || true
    rm -r -- "$fixture"
}
trap cleanup_watch_fixture EXIT
mkdir -p "$fixture"/{rounds/R1,swarm/{.state,ORCH,X1},bin}
cp "$watch" swarm/ORCH/watch_cluster_local.sh "$fixture/swarm/ORCH/"
cd "$fixture"
sed -i '2i export PATH="$PWD/bin:$PATH"' swarm/ORCH/watch_cluster_local.sh
printf '%s\n' '#!/bin/sh' 'echo "100 X1-control RUNNING"' >bin/ssh
printf '%s\n' '#!/bin/sh' 'printf "X1\\trepo\\trunning\\tswarm/X1/NOTES.md\\t1\\n"' >swarm/sw
chmod +x bin/ssh swarm/sw
echo R1 > rounds/CURRENT
touch rounds/R1/JOBS.md
awk '/Cpus_allowed_list/ {print $2}' /proc/self/status > swarm/.state/ORCH.cores
echo 'STATUS test' >swarm/X1/NOTES.md
echo 'started' >swarm/.state/codex_X1.log
WATCH_POLL=1 "$watch" start
for i in {1..60}; do
    [[ -s swarm/.state/watch_queue.txt ]] && break
    sleep 0.1
done
grep -q X1-control swarm/.state/watch_queue.txt
"$watch" start | grep -q 'Already watching'
function expect_watch_event() {
    local report event
    report=$("$watch" wait 16)
    echo "$report"
    grep -Fq "$1" <<<"$report"
    event=$(awk 'NR==1 {print $2}' <<<"$report")
    [[ $("$watch" wait 0) == "$report" ]]
    "$watch" ack "$event"
}
(sleep 1; echo 'launcher exits after 1 turns' >>swarm/.state/codex_X1.log) &
expect_watch_event 'a lane or referee paused or ended'
echo '| 12-13 00:25 | X1/test | REQ | - | fake |' >>rounds/R1/JOBS.md
expect_watch_event 'new cluster request'
echo 'STATUS URGENT: test' >swarm/X1/NOTES.md
expect_watch_event 'URGENT in the status line'
echo 'launcher exits after referee turn' >swarm/.state/codex_referee_X1.log
expect_watch_event 'referee_X1'
"$watch" wait 0 | grep -q 'no event'
"$watch" status | grep 'ActiveState=active'
echo 'PASS  blocking wake, rearming, durable receipt, deduplication and acknowledgement'
