#!/usr/bin/env bash
# From the repository root. --record replaces only successfully checked transcripts.
set -euo pipefail
here=swarm/X161
case "$*" in
    ""|--record) ;;
    *) echo 'Use bash swarm/X161/check.sh [--record]' >&2; exit 3 ;;
esac
record="$*"
temp=$here/.check.$$.tmp
trap 'rm -f "$temp"' EXIT
for name in rows slopes growing slow matrix diagonal complex_disk compare_disk corner raw_rate raw_check; do
    printf '%s\n' "running $name"
    if ! SW_THREADS=1 swarm/sw run X161 -u "$here/$name.py" >"$temp" || [[ $(tail -n 1 "$temp") != PASS ]]; then
        tail -n 12 "$temp" >&2
        echo "$name failed" >&2
        exit 3
    fi
    if [[ $record == --record ]]; then
        mv "$temp" "$here/$name.txt"
    elif ! cmp "$temp" "$here/$name.txt"; then
        echo "transcript mismatch $name" >&2
        exit 3
    fi
    echo "checked $name"
done
echo PASS
