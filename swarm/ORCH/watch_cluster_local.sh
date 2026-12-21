#!/usr/bin/env bash
# Orchestrator watcher for the WORKSTATION: polls the cluster over ssh (needs the user's live ControlMaster connection,
# see rules/CLUSTER.md). Run it from the repository root as a background task; restart it after every wake-up.
# Exit (and print) when one of the orchestrator's cluster jobs leaves the queue, the last one included (ignoring
# generators/exports that COMPLETED normally), or when a lane or referee launcher exits
# (a pause or an end), or when a lane registers a cluster request: a new REQ row in the current round's JOBS.md
# (swarm/sw ask), or when a lane's status line (the first line of its NOTES.md) goes stale or says URGENT: (below).
# The bulletin is retired (28 Nov); independent lanes have no cluster access.
J=rounds/$(cat rounds/CURRENT)/JOBS.md   # current round; run from the repository root
# Jobs whose names match WATCH_IGNORE (extended regex, matched against "<id> <name> <state>") are not watched: e.g. the
# many array tasks of a census; watch a single sentinel job (--dependency=afterany:...) for them instead.
IGN=${WATCH_IGNORE:-' K1-| M41_(iia|i|iib)_| M41-cen'}
PAT='^\| *[0-9-]+ [0-9:]+ *\| *[^|]+ \| *REQ *\|'   # a REQ row of JOBS.md
# q fails when ssh or squeue fails, so an empty queue (the last job gone) is told apart from a dropped connection.
q() { local o; o=$(timeout 90 ssh -o BatchMode=yes engaging 'squeue --me -h -o "%i %j %T"' 2>/dev/null) || return 1
      printf '%s\n' "$o" | grep -v -E "$IGN" | grep -v '^\s*$' | sort; return 0; }
# The last queue snapshot and the count of REQ rows persist across restarts (swarm/.state/watch_*), so that a job
# leaving or a request made between two runs of the watcher is still reported. All its state is in
# swarm/.state/watch_*.txt; swarm/ORCH/open_round.sh deletes it when a round opens.
# REQ rows copied by the orchestrator from a worktree lane's JOBS.md ("row copied") are not counted: wtreq below
# reports those requests where the lane made them. (A new file name, as the count changed meaning on 21 Dec.)
SQ=swarm/.state/watch_queue.txt; SR=swarm/.state/watch_nreq_own.txt
# Every pause or end makes the launcher log 'launcher exits'. Count those lines too.
SL=swarm/.state/watch_nexit.txt
nex() { cat swarm/.state/{codex,claude,indep}_*.log 2>/dev/null | grep -c 'launcher exits'; }
own() { grep -E "$PAT" "$J" 2>/dev/null | grep -v 'row copied'; }
nreq() { own | grep -c .; }
# Status lines: the lanes `swarm/sw status` lists (`--tsv`: the round's LANES.md rows not ended, running independent
# lanes). Wake when a running lane's line has not changed for WATCH_STALE_MIN minutes (default 90), or when a line (any
# listed lane, paused ones included) contains URGENT:. Once per episode: a stale line wakes again only after it has
# changed and gone stale again; an URGENT line only when its URGENT text (from URGENT: to the next ' | ') is new.
# Not running: state paused or waiting in LANES.md, an independent lane whose launcher has exited; their clock restarts
# when they run again. The age of a line first seen is that of its NOTES.md (a missing NOTES.md: from first sight).
# State: one line per lane: <ID> <running 0|1> <unchanged since, epoch> <stale reported 0|1> <line hash> <URGENT hash|->.
SS=swarm/.state/watch_status.txt
hsh() { printf '%s' "$1" | md5sum | cut -c1-16; }
lines() {   # prints what wakes and returns 1, else returns 0; updates $SS
  local tsv now id where st notes n line h run mt since flag uk seg out="" new="" seen=" "
  local -A R S F H U
  tsv=$(swarm/sw status --tsv 2>/dev/null) || return 0
  if [ -f "$SS" ]; then
    while read -r id run since flag h uk; do
      [[ $id =~ ^[A-Za-z0-9_.-]+$ && $run =~ ^[01]$ && $since =~ ^[0-9]+$ && $flag =~ ^[01]$ ]] || continue
      R[$id]=$run S[$id]=$since F[$id]=$flag H[$id]=$h U[$id]=$uk
    done < "$SS"
  fi
  now=$(date +%s)
  while IFS=$'\t' read -r id where st notes n; do
    [ -n "$id" ] || continue
    case $seen in *" $id "*) continue ;; esac
    seen="$seen$id "
    line=""; mt=$now
    if [ -f "$notes" ]; then line=$(head -1 "$notes" | tr -d '\r'); mt=$(stat -c %Y "$notes"); [ "$mt" -le "$now" ] || mt=$now; fi
    h=$(hsh "$line")
    case $st in ended|paused*|waiting*) run=0 ;; *) run=1 ;; esac
    if [ "$run" = 0 ]; then since=$now; flag=0                           # the clock runs only while the lane runs
    elif [ -z "${R[$id]:-}" ]; then since=$mt; flag=0                     # first sight
    elif [ "${R[$id]}" = 0 ]; then since=$now; flag=0                     # running again
    elif [ "${H[$id]}" != "$h" ]; then since=$mt; flag=0                  # the line changed (at the latest at mt)
      [ "$since" -ge "${S[$id]}" ] || since=${S[$id]}
    else since=${S[$id]}; flag=${F[$id]}; fi
    if [ "$run" = 1 ] && [ "$flag" = 0 ] && [ $((now - since)) -ge $(( ${WATCH_STALE_MIN:-90} * 60 )) ]; then
      flag=1
      out+="$(date +%H:%M) status line of $id ($where, $st) unchanged for $(( (now - since) / 60 )) min: $(printf '%s' "${line:-(no status line: ${notes/#$HOME/\~})}" | cut -c1-300)"$'\n'
    fi
    uk=-
    if [[ $line == *URGENT:* ]]; then
      seg=${line#*URGENT:}; uk=$(hsh "${seg%% | *}")
      [ "$uk" = "${U[$id]:-}" ] || out+="$(date +%H:%M) URGENT in the status line of $id ($where, $st): $(printf '%s' "$line" | cut -c1-600)"$'\n'
    fi
    new+="$id $run $since $flag $h $uk"$'\n'
  done <<< "$tsv"
  printf '%s' "$new" > "$SS.tmp" && mv "$SS.tmp" "$SS"
  [ -z "$out" ] && return 0
  printf '%s' "$out"; return 1
}
# Worktree lanes register requests in their own JOBS.md (swarm/sw ask in the worktree), which nreq does not read.
# Report each new REQ row of the lane's own ID there; rows copied from the main JOBS.md are left out. State: the hashes
# of the rows seen. The first run records the rows present without reporting them.
SW=swarm/.state/watch_wtreq.txt
wtreq() {   # prints new rows and returns 1, else returns 0; updates $SW
  local tsv id where st notes n f row h out="" new=""
  tsv=$(swarm/sw status --tsv 2>/dev/null) || return 0
  while IFS=$'\t' read -r id where st notes n; do
    [ "$where" = worktree ] && [ -n "$id" ] || continue
    f=${notes%/swarm/"$id"/NOTES.md}/$J
    [ "$f" != "$notes/$J" ] && [ -f "$f" ] || continue
    while IFS= read -r row; do
      h=$(hsh "$row")
      [ -f "$SW" ] && grep -qx "$h" "$SW" && continue
      new+="$h"$'\n'; out+="$(printf '%s' "$row" | cut -c1-600) (in ${f/#$HOME/\~})"$'\n'
    done < <(grep -E "$PAT" "$f" | grep -F "| $id/" | grep -v 'row copied')
  done <<< "$tsv"
  [ -z "$new" ] && return 0
  printf '%s' "$new" >> "$SW"
  [ -n "$first_wt" ] && return 0
  printf '%s new cluster request of a worktree lane:\n%s' "$(date +%H:%M)" "$out"; return 1
}
first_wt=; [ -f "$SW" ] || { first_wt=1; wtreq >/dev/null; first_wt=; touch "$SW"; }
if [ -f "$SL" ]; then nexit=$(cat "$SL"); else nexit=$(nex); echo "$nexit" > "$SL"; fi
if [ -f "$SR" ]; then nr=$(cat "$SR"); else nr=$(nreq); echo "${nr:-0}" > "$SR"; fi
nr=${nr:-0}
if [ -f "$SQ" ]; then prev=$(grep -v -E "$IGN" "$SQ"); else prev=$(q) && printf '%s\n' "$prev" > "$SQ"; fi
first=1
while true; do
  [ "$first" = 1 ] && first=0 || sleep "${WATCH_POLL:-300}"
  n=$(nreq)
  if [ "${n:-0}" -gt "$nr" ]; then echo "$(date +%H:%M) new cluster request in $J:"; own | tail -n $((n - nr)) | cut -c1-600; echo "$n" > "$SR"; exit 0; fi
  m=$(nex)
  if [ "$m" -gt "$nexit" ]; then
    echo "$(date +%H:%M) a lane or referee paused or ended:"
    while read -r f; do
      tail -1 "$f" | grep -q 'launcher exits' &&
        echo "$(basename "$f" .log | sed 's/^codex_//; s/^claude_/Claude /; s/^indep_/independent /'): $(tail -2 "$f" | head -1 | cut -c1-160)"
    done < <(find swarm/.state -maxdepth 1 \( -name 'codex_*.log' -o -name 'claude_*.log' -o -name 'indep_*.log' \) -mmin -15)
    echo "$m" > "$SL"
    exit 0
  fi
  if ! s=$(lines); then printf '%s\n' "$s"; exit 0; fi
  if ! s=$(wtreq); then printf '%s' "$s"; exit 0; fi
  # The supervised watcher checks local events more often than it calls Slurm.
  if [[ -s "$SQ" && ${WATCH_QUEUE_POLL:-0} -gt 0 ]] &&
     (( $(date +%s) - $(stat -c %Y "$SQ") < WATCH_QUEUE_POLL )); then continue; fi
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
