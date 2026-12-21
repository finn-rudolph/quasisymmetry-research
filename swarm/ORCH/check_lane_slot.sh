#!/usr/bin/env bash
# Called under the launch lock. A reviewer retains the writer's slot.
# Lanes may share cores (the user, 20 Dec: most lanes leave the CPU idle; cores do not restrict which lanes start).
# Only the core range (0-15; ORCH keeps 16-19) and the number of active lanes (LANE_LIMIT, default 16) are checked.
# Memory is capped by swarm.slice.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
fail() { echo "$*" >&2; exit 1; }
id=${1:?lane ID}
cores=${2:?core block}
limit=${LANE_LIMIT:-16}
[[ $limit =~ ^[1-9][0-9]*$ ]] || fail "invalid LANE_LIMIT $limit"
check_range() {
  [[ $1 =~ ^([0-9]|1[0-5])-([0-9]|1[0-5])$ ]] && (( ${1%-*} <= ${1#*-} )) ||
    fail "invalid lane core range $1"
}
check_range "$cores"
n=$(swarm/sw status --tsv | awk -v id="$id" '$1!=id && $3!="ended" && $3!="paused"' | wc -l)
(( n < limit )) || fail "$limit lanes already active"
