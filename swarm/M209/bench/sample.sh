#!/usr/bin/env bash
# usage: swarm/M209/bench/sample.sh <label> <log> <command...>
# Runs the command; every 0.25 s samples every `lean` process below it: VmRSS, RssAnon, RssFile, VmSize
# (/proc/<pid>/status) and the agent cgroup's memory.current; logs the peaks and GNU time's totals.
label=$1; log=$2; shift 2
cg=/sys/fs/cgroup$(sed -n 's/^0:://p' /proc/self/cgroup)
"$@" > "$TMPDIR/sample_$$.out" 2>&1 &
pid=$!
pa=0; pf=0; pr=0; pv=0; pc=0; base=$(cat $cg/memory.current)
while kill -0 $pid 2>/dev/null; do
  for p in $(pgrep -x lean); do
    s=/proc/$p/status; [ -r $s ] || continue
    read r a f v < <(awk '/^VmRSS/{r=$2} /^RssAnon/{a=$2} /^RssFile/{f=$2} /^VmSize/{v=$2} END{print r+0, a+0, f+0, v+0}' $s)
    [ "$r" -gt "$pr" ] && pr=$r; [ "$a" -gt "$pa" ] && pa=$a; [ "$f" -gt "$pf" ] && pf=$f; [ "$v" -gt "$pv" ] && pv=$v
  done
  c=$(cat $cg/memory.current); [ "$c" -gt "$pc" ] && pc=$c
  sleep 0.25
done
wait $pid; rc=$?
t=$(grep '^TIME' "$TMPDIR/sample_$$.out" | tail -1)
echo "$(date +%H:%M:%S) $label rc=$rc $t peak_lean_kB: rss=$pr anon=$pa file=$pf vmsize=$pv cgroup_peak_MB=$((pc/1048576)) cgroup_start_MB=$((base/1048576))" | tee -a "$log"
grep -E "error|killed|stopped" "$TMPDIR/sample_$$.out" | head -5
