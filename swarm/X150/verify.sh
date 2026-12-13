#!/usr/bin/env bash
# Run from the repository root. Only one capped computation runs at a time.
set -euo pipefail
lane=swarm/X150
out=$(mktemp "$lane/recheck.XXXXXX")
trap 'rm -f -- "$out"' EXIT
for test in cylinder source audit testprofile pole intervals radial; do
    printf 'Running %s\n' "$test"
    swarm/sw run X150 "$lane/$test.py" > "$out" || {
        cat "$out"
        printf 'INCONCLUSIVE %s did not finish successfully\n' "$test" >&2
        exit 3
    }
    cmp "$lane/$test.txt" "$out" || {
        printf 'INCONCLUSIVE %s output differs\n' "$test" >&2
        exit 3
    }
    printf '%s matches\n' "$test"
done
printf 'PASS\n'
