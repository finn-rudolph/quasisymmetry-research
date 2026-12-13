#!/usr/bin/env bash
# Workstation event delivery for the orchestrator. No model calls or job submissions.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
round=$(cat rounds/CURRENT)
[[ $round =~ ^R[0-9]+$ ]] || exit 2
unit="mhd-orch-$(printf '%s' "$PWD" | sha256sum | cut -c1-12)"
root=swarm/.state/watcher
queue="$root/$round"
mkdir -p "$queue/read"
shopt -s nullglob
fail() { echo "$*" >&2; exit 1; }
pending() {
    local events=("$queue"/event-*)
    if (( ${#events[@]} )); then
        local event=${events[0]}
        echo "$round ${event##*/}"
        cat "$event"
        return 0
    fi
    return 1
}
active() { systemctl --user is-active --quiet "$unit.service"; }
case ${1:-status} in
start)
    if active; then echo "Already watching $round via $unit"; exit 0; fi
    while read -r pid; do
        [[ $(readlink "/proc/$pid/cwd") != "$PWD" ]] || fail "Check standalone watcher PID $pid before switching"
    done < <(pgrep -f '^bash swarm/ORCH/watch_cluster_local.sh$' || true)
    systemd-run --user --unit="$unit" --collect --working-directory="$PWD" \
      --property=Restart=on-failure --property=RestartSec=5s --property=UMask=0077 \
      --setenv="WATCH_POLL=${WATCH_POLL:-60}" --setenv="WATCH_STALE_MIN=${WATCH_STALE_MIN:-90}" \
      --setenv="WATCH_IGNORE=${WATCH_IGNORE:- K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig}" \
      taskset -c "$(cat swarm/.state/ORCH.cores)" bash swarm/ORCH/watch_round.sh serve "$round"
    ;;
serve)
    [[ ${2:-} == "$round" ]] || exit 0
    exec 9>"$root/lock"
    flock -n 9 || fail "Already watching this checkout"
    echo "$round" > "$root/round"
    export WATCH_QUEUE_POLL=300
    while [[ $(cat rounds/CURRENT) == "$round" ]]; do
        # A round change or service restart must not lose an event between recording and delivery.
        if [[ ! -s $queue/pending ]]; then
            rc=0
            bash swarm/ORCH/watch_cluster_local.sh > "$queue/pending" || rc=$?
            if (( rc != 0 )) || [[ ! -s $queue/pending ]]; then
                echo "Watcher stopped unexpectedly (exit $rc). Check lane, reviewer and queue status." >> "$queue/pending"
            fi
        fi
        mv "$queue/pending" "$queue/event-$(date +%s%N)"
        sleep 2
    done
    ;;
wait)
    limit=${2:-1800}
    [[ $limit =~ ^[0-9]+$ ]] || fail 'wait takes seconds'
    while ! pending; do
        if (( SECONDS % 20 < 2 )); then
            active || fail "Watcher inactive for $round"
            [[ $(cat "$root/round") == "$round" ]] || fail 'Restart the watcher after a round change'
            # A worker can be blocked in two successive 90-second SSH calls.
            stamp=swarm/.state/watch_status.txt
            if [[ -e $stamp ]] && (( $(date +%s) - $(stat -c %Y "$stamp") > 360 )); then
                fail 'No local watcher check for six minutes'
            fi
            stamp=swarm/.state/watch_queue.txt
            if [[ -e $stamp ]] && (( $(date +%s) - $(stat -c %Y "$stamp") > 720 )); then
                fail 'No successful cluster poll for twelve minutes'
            fi
        fi
        if (( SECONDS >= limit )); then echo "$round check-in, no event"; break; fi
        sleep 2
    done
    ;;
ack)
    [[ ${2:-} =~ ^event-[0-9]+$ ]] || fail 'ack needs one event name'
    mv "$queue/$2" "$queue/read/$2"
    ;;
status)
    systemctl --user show -p ActiveState -p MainPID -p NRestarts "$unit.service"
    echo "Current $round, watching $(cat "$root/round" 2>/dev/null || echo none)"
    stat -c '%y %n' swarm/.state/watch_{status,queue}.txt 2>/dev/null || true
    pending || echo 'No pending events'
    ;;
stop) systemctl --user stop "$unit.service" ;;
*) fail 'watch_round.sh start|status|wait [seconds]|ack event-name|stop' ;;
esac
