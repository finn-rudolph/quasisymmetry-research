#!/usr/bin/env bash
# The trees of the comparator's run (the user, 11 Dec 2026), from one commit, in a new directory <dir>:
#   <dir>/lean       the solution: lean/ of the commit without the three sorry lemmas (QS/Proofs/GenuineRows.lean,
#                    Multipoles.lean, QuadrupoleIsC2.lean: each one `theorem X.proof : X := sorry`, imported by
#                    nothing) and without what is not the project (scratch/, check_tests/, gen/), plus
#                    swarm/ORCH/final/comparator.json. Their statements stay (definitions, no sorry). No file of it
#                    has the word sorry or axiom; lean/check.sh on it must report 0 declarations that use sorry.
#   <dir>/challenge  the challenge project: the frozen files QS.Statements.N imports, and swarm/ORCH/final/
#                    Challenge.lean as QS/Challenge.lean (QS.N.proof restated with the placeholder sorry). Its export
#                    goes to `lake comparator --challenge-from-export`, so the judged tree has no sorry.
#
#   swarm/ORCH/final_tree.sh <commit> <dir>        run in the repository (git archive of <commit>)
#
# The builds (.lake) are not made here: give <dir>/lean a build (copy or link it, then delete the build files of the
# three removed modules) and build <dir>/challenge from source (lake build QS.Challenge).
set -euo pipefail
[ $# -eq 2 ] || { echo "usage: swarm/ORCH/final_tree.sh <commit> <dir>" >&2; exit 2; }
commit=$(git rev-parse --verify "$1^{commit}"); dir=$2
[ ! -e "$dir" ] || { echo "refused: $dir exists" >&2; exit 2; }
sol=$dir/lean; ch=$dir/challenge
mkdir -p "$sol" "$ch/QS"

# the solution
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
git show "$commit:swarm/ORCH/final/comparator.json" > "$sol/comparator.json"
hits=$(grep -rlw -e sorry -e axiom "$sol" --include=*.lean || true)
[ -z "$hits" ] || { echo "the word sorry or axiom is still in:"; echo "$hits"; exit 1; } >&2

# the challenge: QS.Statements.N and the project files it imports, transitively
cp "$sol/lakefile.toml" "$sol/lake-manifest.json" "$sol/lean-toolchain" "$sol/QS.lean" "$ch/"   # QS.lean: the root, a comment
mods=$(cd "$sol" && python3 - <<'EOF'
import re
seen, st = set(), ["QS.Statements.N"]
while st:
    m = st.pop()
    if m in seen: continue
    seen.add(m)
    st += re.findall(r"^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?(QS\.[\w.]+)",
                     open(m.replace(".", "/") + ".lean").read(), re.M)
print("\n".join(sorted(seen)))
EOF
)
for m in $mods; do f=${m//.//}.lean; mkdir -p "$ch/$(dirname "$f")"; cp "$sol/$f" "$ch/$f"; done
git show "$commit:swarm/ORCH/final/Challenge.lean" > "$ch/QS/Challenge.lean"

n=$(find "$sol" -name '*.lean' | wc -l)
echo "$sol: lean/ of $commit, $n .lean files, comparator.json; removed QS/Proofs/{GenuineRows,Multipoles,"
echo "  QuadrupoleIsC2}.lean, scratch/, check_tests/, gen/; no file has the word sorry or axiom"
echo "$ch: QS/Challenge.lean and" $mods
