#!/usr/bin/env bash
# Run each named proof separately so a resource stop has an identifiable target.
# bash swarm/X118/replay.sh ModuleName ...
set -u
cd "$(dirname "$0")/../.." || exit 2
out=scratch/X118/replays
mkdir -p "$out"
cg=$(sed -n 's/^0:://p' /proc/self/cgroup)
events="/sys/fs/cgroup$cg/memory.events"
status=0
for name in "$@"; do
    [[ "$name" =~ ^[A-Za-z0-9]+$ && -f "lean/QS/Proofs/$name.lean" ]] || exit 2
    before=$(awk '$1=="oom_kill"{print $2}' "$events")
    start=$SECONDS
    SW_MEM_GB=4 LEAN_NUM_THREADS=1 swarm/sw lean X118 lake build "QS.Proofs.$name" > "$out/$name.log" 2>&1
    rc=$?
    after=$(awk '$1=="oom_kill"{print $2}' "$events")
    printf '%s\t%d\t%d\t%d\n' "$name" "$rc" "$((SECONDS-start))" "$((after-before))" | tee "$out/$name.tsv"
    if ((rc != 0)); then status=$rc; fi
done
exit "$status"
