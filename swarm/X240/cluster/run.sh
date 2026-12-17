#!/usr/bin/env bash
# Run from cluster checkout with the two pinned archives in ../in.
# No checkout modification, no writes to any shared project build.
set -euo pipefail
group=${1:?group}
code=${2:?full code revision}
case "$group" in
  half|coarse|longU|longV) lane=X225; rev=54830432b243ebbfb0060cfe10508890216a7c57 ;;
  slices) lane=X227; rev=be732a73c6b9fa0e4a48f8b399a1a42fbe265faf ;;
  Bound|Full|Half|smoke|raw|algebra|columns|pilot|before|profiles|repilot|detpair|clip|stack) lane=X240; rev=$code ;;
  *) exit 2 ;;
esac
test -n "${SLURM_JOB_ID:-}"
root=$PWD/..
data=$root/in/ORCH-$lane-$rev.tar
driver=$root/in/ORCH-X240-$code.tar
cache_job=33126660
cache_root=$root/out/ORCH/checkX190
cache=$cache_root/run-$cache_job-0/project/lean-pressure
grep -Fqx "Integrated check X190 e24390a8445dc273042534fe5c982b09494e696e passed." "$cache_root/slurm-$cache_job.out"
grep -qx '  PASS' "$cache/../../check.log"
dir=$root/out/X240/$group
mkdir -p "$dir"
out=$(mktemp -d "$dir/job-$SLURM_JOB_ID.XXXXXXXX")
echo "Inputs $lane $rev driver $code cache $cache_job mode $group output $(basename "$out")"
cd "$out"
test "$(git get-tar-commit-id < "$data")" = "$rev"
test "$(git get-tar-commit-id < "$driver")" = "$code"
tar -xf "$driver" swarm/X240
if [[ $group == pilot || $group == repilot ]]; then tar -xf "$driver" swarm/M209/bench/lean/Mono.lean; fi
tar -xf "$data" lean-pressure
if [[ "$lane" = X225 ]]; then
  tar -xf "$data" swarm/X225/generated.txt
  sha256sum --quiet -c swarm/X225/generated.txt
elif [[ "$lane" = X240 ]]; then
  tar -xf "$data" swarm/X209/generated.txt
  sha256sum --quiet -c swarm/X209/generated.txt
fi
cd lean-pressure
for f in lean-toolchain lake-manifest.json lakefile.toml; do cmp "$cache/$f" "$f"; done
mkdir .lake scratch
ln -s "$HOME/lean/mathlib_base/.lake/packages" .lake/packages
cp -a "$cache/.lake/build" .lake/
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS="${SLURM_CPUS_PER_TASK:-4}"
export X_THREADS=$LEAN_NUM_THREADS PYTHONDONTWRITEBYTECODE=1
program=run.py
case $group in pilot|coarse|columns|algebra|raw|slices|longU|longV|before|profiles|repilot|detpair|clip|stack) program=extra.py ;; esac
if [[ "$group" = stack ]]; then
  export X_STACK_RETRY=1
  echo "Lean thread stack 524288 KiB"
fi
deps=$(python3 ../swarm/X240/"$program" "$group" --deps)
echo "Prebuild -j$LEAN_NUM_THREADS $deps"
read -ra modules <<<"$deps"
/usr/bin/time -f 'prebuild wall=%e user=%U sys=%S rss=%M' -o ../prebuild.txt lake build "${modules[@]}" > ../deps.log 2>&1 || { tail -30 ../deps.log; exit 3; }
cat ../prebuild.txt
tail -2 ../deps.log
/usr/bin/time -f 'experiment wall=%e user=%U sys=%S rss=%M' lake env python3 ../swarm/X240/"$program" "$group" | tee ../measure.txt
echo "X240 done $group"
