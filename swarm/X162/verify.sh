#!/usr/bin/env bash
# From repository root. No parallel jobs or private inputs.
set -eu -o pipefail
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2
folder=swarm/X162
for name in terminal cartesian faces ordinary_check four bounded last corner quartic
do
    printf 'Verifying %s\n' "$name"
    if ! swarm/sw run X162 -u "$folder/$name.py" | cmp - "$folder/$name.txt"
    then
        printf 'Run or transcript comparison failed at %s\n' "$name" >&2
        exit 3
    fi
    printf 'PASS %s identical\n' "$name"
done
for mode in variable plateau
do
    printf 'Verifying level6 %s\n' "$mode"
    if ! swarm/sw run X162 -u "$folder/level6.py" "$mode" | cmp - "$folder/$mode.txt"
    then
        printf 'Run or transcript comparison failed at level6 %s\n' "$mode" >&2
        exit 3
    fi
    printf 'PASS %s identical\n' "$mode"
done
printf 'PASS eleven exact transcripts\n'
