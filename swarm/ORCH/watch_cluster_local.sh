#!/usr/bin/env bash
# Orchestrator watcher for the WORKSTATION: polls the cluster over ssh (needs the user's live ControlMaster connection,
# see rules/CLUSTER.md). Run it from the repository root as a background task; restart it after every wake-up.
# Exit (and print) when one of the orchestrator's cluster jobs leaves the queue, the last one included (ignoring
# generators/exports that COMPLETED normally), or when a new ASK line appears on the bulletin, or a lane's line that
# asks for a cancellation or reports a pause (Codex lanes post these as CLAIM/INFO; 27 Nov: X43's requests were missed).
B=rounds/$(cat rounds/CURRENT)/BULLETIN.md   # current round; run from the repository root
# Jobs whose names match WATCH_IGNORE (extended regex, matched against "<id> <name> <state>") are not watched: e.g. the
# many array tasks of a census; watch a single sentinel job (--dependency=afterany:...) for them instead.
IGN=${WATCH_IGNORE:-' K1-| M41_(iia|i|iib)_| M41-cen'}
# Bulletin lines that wake the orchestrator: every ASK, and a lane's (M<n>/X<n>) line naming a cancellation, a pause or a request ('please').
PAT='\| ASK \||^[0-9-]+ [0-9:]+ \| [MX][0-9]+ \| [A-Z]+ \|.*([Cc]ancel([^a-z]|$)|PAUSED|[Pp]lease )'   # 'cancel' as a word: not 'cancellations'; 'please': a lane's request (27 Nov: X47's copy request)
# q fails when ssh or squeue fails, so an empty queue (the last job gone) is told apart from a dropped connection.
q() { local o; o=$(timeout 90 ssh -o BatchMode=yes engaging 'squeue --me -h -o "%i %j %T"' 2>/dev/null) || return 1
      printf '%s\n' "$o" | grep -v -E "$IGN" | grep -v '^\s*$' | sort; return 0; }
# The last queue snapshot and the count of such lines persist across restarts (swarm/.state/watch_*), so that a job leaving or an
# ASK posted between two runs of the watcher is still reported. Delete both files after a round change.
SQ=swarm/.state/watch_queue.txt; SA=swarm/.state/watch_nask.txt
if [ -f "$SA" ]; then nask=$(cat "$SA"); else nask=$(grep -c -E "$PAT" $B); echo "$nask" > "$SA"; fi
if [ -f "$SQ" ]; then prev=$(grep -v -E "$IGN" "$SQ"); else prev=$(q) && printf '%s\n' "$prev" > "$SQ"; fi
first=1
while true; do
  [ "$first" = 1 ] && first=0 || sleep 300
  n=$(grep -c -E "$PAT" $B)
  if [ "$n" -gt "$nask" ]; then echo "$(date +%H:%M) new ASK, cancellation request or pause on the bulletin:"; grep -E "$PAT" $B | tail -n $((n - nask)) | cut -c1-600; echo "$n" > "$SA"; exit 0; fi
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
