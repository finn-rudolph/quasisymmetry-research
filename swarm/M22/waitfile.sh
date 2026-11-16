#!/usr/bin/env bash
# wait until a file contains a pattern (max N seconds): waitfile.sh <file> <pattern> <max_seconds>
f=$1; pat=$2; max=${3:-300}; t=0
until grep -q "$pat" "$f" 2>/dev/null || [ $t -ge $max ]; do sleep 5; t=$((t+5)); done
grep "$pat" "$f" | cut -c1-600
