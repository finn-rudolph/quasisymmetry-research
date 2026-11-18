#!/usr/bin/env bash
# usage: ms.sh "<vars>" <char> "<polys separated by ;>" [msolve flags...]   -> prints rc and output
vars=$1; ch=$2; polys=$3; shift 3
f=$(mktemp -p . exp_XXXXXX.ms)
{ printf '%s\n%s\n' "$vars" "$ch"; printf '%s' "$polys" | sed 's/;/,\n/g'; printf '\n'; } > "$f"
rm -f "$f.out"
OMP_NUM_THREADS=1 taskset -c 0-3 timeout 20 msolve "${@:--g 2}" -f "$f" -o "$f.out" >/dev/null 2>"$f.err"
rc=$?
printf 'rc=%s | ' "$rc"
if [ -s "$f.out" ]; then tr '\n' ' ' < "$f.out" | cut -c1-400; else printf '(no output)'; fi
echo
rm -f "$f" "$f.out" "$f.err"
