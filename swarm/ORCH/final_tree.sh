#!/usr/bin/env bash
# The tree of the comparator's run (the user, 11-12 Dec 2026), from one commit, in a new directory <dir>/lean:
# lean/ of the commit without the three sorry lemmas (QS/Proofs/GenuineRows.lean, Multipoles.lean,
# QuadrupoleIsC2.lean: each one `theorem X.proof : X := sorry`, imported by nothing) and without what is not the
# project (scratch/, check_tests/, gen/), plus swarm/ORCH/final/comparator.json and the challenge
# swarm/ORCH/final/Challenge.lean as QS/Challenge.lean (QS.N.proof restated, with the placeholder sorry: the
# comparator's standard layout). Apart from the challenge no file has the word sorry or axiom.
#
#   swarm/ORCH/final_tree.sh <commit> <dir>        run in the repository (git archive of <commit>)
#
# The build (.lake) is not made here: give <dir>/lean a build (copy or link it, then delete the build files of the
# three removed modules) and the packages as real files inside the project (the comparator's sandbox hides the home
# directories, so a link out of the project breaks).
set -euo pipefail
[ $# -eq 2 ] || { echo "usage: swarm/ORCH/final_tree.sh <commit> <dir>" >&2; exit 2; }
commit=$(git rev-parse --verify "$1^{commit}"); dir=$2
[ ! -e "$dir" ] || { echo "refused: $dir exists" >&2; exit 2; }
sol=$dir/lean
mkdir -p "$sol"
git archive "$commit" lean | tar -x -C "$sol" --strip-components=1
rm -rf "$sol/scratch" "$sol/check_tests" "$sol/gen"
for m in GenuineRows Multipoles QuadrupoleIsC2; do
  f="$sol/QS/Proofs/$m.lean"
  [ -f "$f" ] || { echo "missing: QS/Proofs/$m.lean" >&2; exit 1; }
  if grep -rqE "^\s*(public\s+)?(meta\s+)?import\s+(all\s+)?QS\.Proofs\.$m\s*$" "$sol/QS" --include=*.lean; then
    echo "refused: a module imports QS.Proofs.$m" >&2; exit 1
  fi
  rm -f "$f"
done
hits=$(grep -rlw -e sorry -e axiom "$sol" --include=*.lean || true)
[ -z "$hits" ] || { echo "the word sorry or axiom is still in:"; echo "$hits"; exit 1; } >&2
git show "$commit:swarm/ORCH/final/comparator.json" > "$sol/comparator.json"
git show "$commit:swarm/ORCH/final/Challenge.lean" > "$sol/QS/Challenge.lean"
n=$(find "$sol" -name '*.lean' | wc -l)
echo "$sol: lean/ of $commit, $n .lean files, comparator.json, QS/Challenge.lean; removed QS/Proofs/{GenuineRows,"
echo "  Multipoles,QuadrupoleIsC2}.lean, scratch/, check_tests/, gen/"
