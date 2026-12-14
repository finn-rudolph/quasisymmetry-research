#!/usr/bin/env bash
# shell_job.sbatch ORCH 'swarm/ORCH/cluster/pressure_replay.sh M215 <SHA> 33070391 0 SingularDefectBounds'
# Arguments identify a passed private build, the restart number and the targets.
set -euo pipefail
umask 077
[[ $# -ge 5 && $1 =~ ^[MX][1-9][0-9]*$ && $2 =~ ^[a-f0-9]{40}$ ]]
[[ $3 =~ ^[1-9][0-9]*$ && $4 =~ ^[0-9]+$ ]]
test -n "${SLURM_JOB_ID:-}"
id=$1
rev=$2
base=$PWD/../out/ORCH/check$id
cache=$base/run-$3-$4
out=$PWD/../out/ORCH/replay$id/run-$SLURM_JOB_ID-${SLURM_RESTART_COUNT:-0}
tarfile=$PWD/../in/ORCH-$id-$rev.tar
prepare=$PWD/swarm/ORCH/pressure_replay_inputs.py
export COMPARATOR_BWRAP=$PWD/swarm/ORCH/final/bwrap_noclearenv.sh
test -x "$COMPARATOR_BWRAP"
grep -Fqx "Integrated check $id $rev passed." "$base/slurm-$3.out"
grep -qx '  PASS' "$cache/check.log"
test "$(git get-tar-commit-id <"$tarfile")" = "$rev"
shift 4
mkdir "$out"
printf '%s\n' "$rev" >"$out/revision"
echo "Replay $id $rev, attempt $(basename "$out"), targets $*"
cd "$out"
mkdir tmp
export TMPDIR=$PWD/tmp
# The comparator hides home directories. It needs Mathlib inside the
# project. Keep one private pressure copy in home on the same filesystem
# as the replay trees. Never share writable files with the vacuum tree.
tree=$HOME/lean/final_pressure_436
mkdir -p "$tree"
exec 8>"$tree/lock"
flock -n 8 || { echo 'Another cluster replay holds the package cache'; exit 75; }
if [[ -e $tree/active ]]; then
  echo 'Recover the package cache from the preceding interrupted replay first.'
  cat "$tree/active"
  exit 75
fi
if [[ ! -e $tree/ready ]]; then
  mkdir -p "$tree/packages"
  echo "Preparing private Mathlib packages at $(date -Is)"
  rsync -a "$HOME/lean/mathlib_base/.lake/packages/" "$tree/packages/"
  touch "$tree/ready"
fi
test -d "$tree/packages/mathlib/.lake/build"
project=$tree/$id-${SLURM_JOB_ID}-${SLURM_RESTART_COUNT:-0}
mkdir "$project"
tar -xf "$tarfile" -C "$project"
cd "$project"
python3 "$prepare" "$out" "$@"
cd lean-pressure
sha256sum -c "$out/SHA256SUMS"
test ! -e .lake
mkdir .lake
cp -a "$cache/project/lean-pressure/.lake/build" .lake/
printf '%s\n' "${project##*/}" >"$tree/active"
mv -T "$tree/packages" .lake/packages
return_packages() {
  if [[ -d .lake/packages && ! -e $tree/packages ]]; then
    mv -T .lake/packages "$tree/packages"
    mv -T "$tree/active" "$project/returned"
  fi
}
trap return_packages EXIT
mkdir -p QS/Tests
for f in ReplayChallenge.lean ReplaySolution.lean; do
  test ! -e "QS/Tests/$f"
  cp "$out/$f" "QS/Tests/$f"
done
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=1
lean --version
/usr/bin/time -f 'Elapsed %e s' lake comparator --config="$out/comparator.json" --paranoid 2>&1 |tee "$out/replay.log"
[[ $(grep -c 'kernel accepts the solution' "$out/replay.log") == 6 ]]
grep -q 'Your solution is okay!' "$out/replay.log"
echo "All six kernels accepted $id $rev."
