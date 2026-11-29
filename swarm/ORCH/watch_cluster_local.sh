#!/usr/bin/env bash
# Orchestrator watcher for the WORKSTATION: polls the cluster over ssh (needs the user's live ControlMaster connection,
# see rules/CLUSTER.md). Run it from the repository root as a background task; restart it after every wake-up.
# Exit (and print) when one of the orchestrator's cluster jobs leaves the queue, the last one included (ignoring
# generators/exports that COMPLETED normally), or when a Codex lane's launcher or an independent lane's launcher exits
# (a pause or an end), or when a lane registers a cluster request: a new REQ row in the current round's JOBS.md
# (swarm/sw ask). The bulletin is retired (28 Nov); independent lanes have no cluster access.
J=rounds/$(cat rounds/CURRENT)/JOBS.md   # current round; run from the repository root
# Jobs whose names match WATCH_IGNORE (extended regex, matched against "<id> <name> <state>") are not watched: e.g. the
# many array tasks of a census; watch a single sentinel job (--dependency=afterany:...) for them instead.
IGN=${WATCH_IGNORE:-' K1-| M41_(iia|i|iib)_| M41-cen'}
PAT='^\| *[0-9-]+ [0-9:]+ *\| *[^|]+ \| *REQ *\|'   # a REQ row of JOBS.md
# q fails when ssh or squeue fails, so an empty queue (the last job gone) is told apart from a dropped connection.
q() { local o; o=$(timeout 90 ssh -o BatchMode=yes engaging 'squeue --me -h -o "%i %j %T"' 2>/dev/null) || return 1
      printf '%s\n' "$o" | grep -v -E "$IGN" | grep -v '^\s*$' | sort; return 0; }
# The last queue snapshot and the count of REQ rows persist across restarts (swarm/.state/watch_*), so that a job
# leaving or a request made between two runs of the watcher is still reported. Delete both files after a round change.
SQ=swarm/.state/watch_queue.txt; SR=swarm/.state/watch_nreq.txt
# Codex lanes and independent lanes: every pause or end makes the launcher log 'launcher exits'
# (swarm/.state/codex_<ID>.log, swarm/.state/indep_<ID>.log). Count those lines too.
SL=swarm/.state/watch_nexit.txt
nex() { cat swarm/.state/codex_*.log swarm/.state/indep_*.log 2>/dev/null | grep -c 'launcher exits'; }
nreq() { grep -c -E "$PAT" "$J" 2>/dev/null; }
if [ -f "$SL" ]; then nexit=$(cat "$SL"); else nexit=$(nex); echo "$nexit" > "$SL"; fi
if [ -f "$SR" ]; then nr=$(cat "$SR"); else nr=$(nreq); echo "${nr:-0}" > "$SR"; fi
nr=${nr:-0}
if [ -f "$SQ" ]; then prev=$(grep -v -E "$IGN" "$SQ"); else prev=$(q) && printf '%s\n' "$prev" > "$SQ"; fi
first=1
while true; do
  [ "$first" = 1 ] && first=0 || sleep "${WATCH_POLL:-300}"
  n=$(nreq)
  if [ "${n:-0}" -gt "$nr" ]; then echo "$(date +%H:%M) new cluster request in $J:"; grep -E "$PAT" "$J" | tail -n $((n - nr)) | cut -c1-600; echo "$n" > "$SR"; exit 0; fi
  m=$(nex)
  if [ "$m" -gt "$nexit" ]; then echo "$(date +%H:%M) a Codex lane or an independent lane paused or ended:"; for f in $(find swarm/.state \( -name 'codex_*.log' -o -name 'indep_*.log' \) -mmin -15); do tail -1 "$f" | grep -q 'launcher exits' && echo "$(basename "$f" .log | sed 's/^codex_//; s/^indep_/independent /'): $(tail -2 "$f" | head -1 | cut -c1-160)"; done; echo "$m" > "$SL"; exit 0; fi
  cur=$(q) || continue
  gone=$(comm -23 <(echo "$prev" | awk 'NF{print $1" "$2}' | sort) <(echo "$cur" | awk 'NF{print $1" "$2}' | sort))
  prev=$cur; printf '%s\n' "$cur" > "$SQ"
  [ -z "$gone" ] && continue
  ids=$(echo "$gone" | awk '{print $1}' | tr '\n' ',')
  info=$(timeout 90 ssh -o BatchMode=yes engaging "sacct -j ${ids%,} -X -n -o JobID,JobName%40,State,Elapsed 2>/dev/null" 2>&1)
  interesting=$(echo "$info" | awk '!(($2 ~ /^gen-/ || $2 ~ /export/) && $3 == "COMPLETED")' | grep -v '^\s*$')
  if [ -n "$interesting" ]; then
    echo "$(date +%H:%M) finished:"; echo "$interesting"
    echo "still queued: $(echo "$cur" | wc -l) jobs"
    exit 0
  fi
done
