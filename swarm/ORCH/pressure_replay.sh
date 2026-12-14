#!/usr/bin/env bash
# Replay frozen pressure statements in a finished, idle worktree after check.sh.
# From the main checkout: swarm/ORCH/pressure_replay.sh M195 ClosedFrenetCircle ClosedFrenetCircle_witness
set -euo pipefail
umask 077
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
id=${1:?expected a lane ID and the statement names, e.g. M195 ClosedFrenetCircle}
shift
[[ $id =~ ^[MX][1-9][0-9]*$ && $# -gt 0 ]] || exit 2
s=$PWD/swarm/.state
w=$(cat "$s/$id.worktree")
exec 9>"$s/$id.replay.lock"
flock -n 9 || { echo "Replay already running for $id"; exit 1; }
if swarm/sw status --tsv | awk -v id="$id" '$1==id && $3!="ended" {live=1} END{exit !live}'; then
  echo "Use a finished worktree."
  exit 1
fi
cd "$w"
[[ $(git branch --show-current) == "$id" && -z $(git status --porcelain -- lean-pressure) ]] ||
  { echo "Check the worktree and its pressure project first."; exit 1; }
out=$(mktemp -d "$s/$id.replay.XXXXXXXX")
echo "Evidence directory ${out##*/}"
git rev-parse HEAD | tee "$out/revision"
python3 "$s/../ORCH/pressure_replay_inputs.py" "$out" "$@"
target=lean-pressure/QS/Tests
mkdir -p "$target"
# Only move files we just placed, and preserve them with the log.
placed=()
finish() {
  for file in "${placed[@]}"; do
    if [[ -f "$target/$file" ]] && cmp -s "$target/$file" "$out/$file"; then
      mv "$target/$file" "$out/used-$file"
    fi
  done
}
trap finish EXIT
for file in ReplayChallenge.lean ReplaySolution.lean; do
  ln "$out/$file" "$target/$file"
  placed+=("$file")
done
export SW_CORES=16-19 SW_MEM_GB=${SW_MEM_GB:-4} SW_TIMEOUT=${SW_TIMEOUT:-1800} LEAN_NUM_THREADS=1
/usr/bin/time -f 'Elapsed %e s' swarm/sw lean-pressure "$id" lake comparator \
  --config="$out/comparator.json" --paranoid 2>&1 | tee "$out/replay.log"
[[ $(grep -c 'kernel accepts the solution' "$out/replay.log") == 6 ]]
grep -q 'Your solution is okay!' "$out/replay.log"
