#!/usr/bin/env bash
# Orchestrator watcher, to run ON the cluster from the root of the orchestrator's checkout of branch swarm
# (e.g. as a background task of the orchestrating Claude Code session). It exits, printing what happened, when
#   - one of your jobs leaves the queue (jobs named K1-* belong to the K1 lane and are ignored; generator / export
#     jobs that COMPLETED normally are ignored too, because they only submit the real solve jobs), or
#   - a new ASK line appears on the bulletin.
# Restart it after every wake-up.   Usage:  swarm/ORCH/cluster/watch_jobs.sh [poll_seconds]
POLL=${1:-300}
B=rounds/$(cat rounds/CURRENT)/BULLETIN.md
q() { local o; o=$(squeue --me -h -o "%i %j %T" 2>/dev/null) || return 1; echo "$o" | grep -v " K1-" | sort; }
nask=$(grep -c '| ASK |' "$B")
prev=$(q)
while true; do
  sleep "$POLL"
  n=$(grep -c '| ASK |' "$B")
  if [ "$n" -gt "$nask" ]; then
    echo "$(date +%H:%M) new ASK on the bulletin:"; grep '| ASK |' "$B" | tail -n $((n - nask)) | cut -c1-600; exit 0
  fi
  cur=$(q) || continue
  gone=$(comm -23 <(echo "$prev" | awk 'NF{print $1" "$2}' | sort) <(echo "$cur" | awk 'NF{print $1" "$2}' | sort))
  prev=$cur
  [ -z "$gone" ] && continue
  ids=$(echo "$gone" | awk '{print $1}' | tr '\n' ',')
  info=$(sacct -j "${ids%,}" -X -n -o JobID,JobName%40,State,Elapsed,MaxRSS 2>/dev/null)
  interesting=$(echo "$info" | awk '!(($2 ~ /^gen-/ || $2 ~ /export/) && $3 == "COMPLETED")' | grep -v '^\s*$')
  if [ -n "$interesting" ]; then
    echo "$(date +%H:%M) finished:"; echo "$interesting"
    echo "still queued or running: $(echo "$cur" | grep -c .) jobs"
    exit 0
  fi
done
