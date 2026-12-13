#!/usr/bin/env bash
set -euo pipefail
d=swarm/X157
replay=$(mktemp -d "$d/review/copy.XXXXXX")
trap 'rm -r "$replay"' EXIT
cp "$d"/*.py "$replay/"
sed -e "s|lane=swarm/X157|lane=$replay|" -e 's|cmp "$lane/|cmp "swarm/X157/|' -e 's/^  if ! swarm/  if ! time swarm/' "$d/check_all.sh" > "$replay/run.sh"
export SW_CORES=12-15 TIMEFORMAT='elapsed %3R'
time bash "$replay/run.sh"
