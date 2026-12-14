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
python3 - "$out" "$@" <<'PY'
import json
import re
import sys
from pathlib import Path
p = Path('lean-pressure')
sys.path.insert(0, str(p))
import check
out, names = Path(sys.argv[1]), sys.argv[2:]
if len(names) != len(set(names)) or not all(re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*', n) for n in names):
    sys.exit("Use distinct statement names without the QS namespace or .proof suffix.")
rows, problems = check.read_register(p)
if problems:
    sys.exit(problems)
graph = check.import_graph(p, check.project_files(p))
frozen = []
for mod in sorted(check.closure(graph, ['QS.Statements.' + n for n in names])):
    f = check.file_of(mod)
    if not mod.startswith(('QS.Statements.', 'QS.Defs.')):
        sys.exit("Inspect additional statement input " + f)
    r = rows.get(f)
    if not r or r['state'] != 'frozen' or r['sha'] != check.sha256(p/f):
        sys.exit("Statement or definition lacks matching freeze: " + f)
    frozen.append(r['sha'] + '  ' + f)
(out/'SHA256SUMS').write_text('\n'.join(frozen) + '\n')
for n in names:
    if 'QS.Proofs.' + n not in graph:
        sys.exit("Missing proof module for " + n)
challenge = 'module\n' + ''.join(f'public import QS.Statements.{n}\n' for n in names)
challenge += '\n' + ''.join(f'public theorem QS.{n}.proof : QS.{n} := sorry\n' for n in names)
solution = 'module\n' + ''.join(f'public import QS.Proofs.{n}\n' for n in names)
(out/'ReplayChallenge.lean').write_text(challenge)
(out/'ReplaySolution.lean').write_text(solution)
(out/'comparator.json').write_text(json.dumps({
    'challenge_module': 'QS.Tests.ReplayChallenge',
    'solution_module': 'QS.Tests.ReplaySolution',
    'theorem_names': [f'QS.{n}.proof' for n in names],
    'permitted_axioms': ['propext','Quot.sound','Classical.choice']
}, indent=2) + '\n')
print(len(frozen), 'frozen inputs,', len(names), 'proofs')
PY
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
