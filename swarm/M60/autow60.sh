#!/usr/bin/env bash
# M60: weight search on a core, then ms60 with the best weights (Kummer substitution of the unknowns).
# usage: swarm/M60/autow60.sh CORE.pkl TAG [extra ms60 args...]   (from the repository root)
core=$1; tag=$2; shift 2
w=$(M60_TIMEOUT=900 swarm/M60/run.sh swarm/M60/wsearch60.py "$core" 6 2>/dev/null | grep -m1 "^w=" | sed -E "s/^w=\{(.*)\} maxdeg.*/\1/; s/'//g; s/: /=/g; s/, /,/g; s/(^|,)(t|u|v)=[0-9]+//g")
echo "weights: $w"
M60_TIMEOUT=${M60_TIMEOUT:-960} swarm/M60/run.sh swarm/M60/ms60.py "$core" "$tag" --wsub "$w" "$@" 2>&1 | grep "RESULT" | cut -c1-230
