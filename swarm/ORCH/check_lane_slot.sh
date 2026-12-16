#!/usr/bin/env bash
# Called under the launch lock. A reviewer retains the writer's slot.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
fail() { echo "$*" >&2; exit 1; }
id=${1:?lane ID}
cores=${2:?core block}
s=swarm/.state
check_range() {
  [[ $1 =~ ^([0-9]|1[0-5])-([0-9]|1[0-5])$ ]] && (( ${1%-*} <= ${1#*-} )) ||
    fail "invalid lane core range $1"
}
check_range "$cores"
overlaps() {
  (( ${1%-*} <= ${cores#*-} && ${cores%-*} <= ${1#*-} ))
}
active=$(swarm/sw status --tsv | awk -v id="$id" '$1!=id && $3!="ended" && $3!="paused" {print $1}')
n=0
for peer in $active; do
  n=$((n+1))
  assigned=$(cat "$s/$peer.cores")
  check_range "$assigned"
  if overlaps "$assigned"; then fail "cores assigned to $peer"; fi
done
(( n < 6 )) || fail 'six lanes already active'
for lock in "$s"/{codex,claude}_referee_[XM]*.lock; do
  [[ -f $lock ]] || continue
  peer=${lock##*_}
  peer=${peer%.lock}
  [[ $peer != "$id" && -f "$s/$peer.cores" ]] || continue
  if ! flock -n "$lock" true; then
    assigned=$(cat "$s/$peer.cores")
    check_range "$assigned"
    if overlaps "$assigned"; then fail "active review for $peer"; fi
  fi
done
