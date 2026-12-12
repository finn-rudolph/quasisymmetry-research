#!/usr/bin/env bash
# The comparator's run (the user, 12 Dec 2026) on the tree swarm/ORCH/final_tree.sh made in <dir>/lean:
# lake comparator --paranoid with its comparator.json (QS.N.proof of QS.Proofs.N against QS.Challenge; only propext,
# Quot.sound, Classical.choice). It runs Lean's paranoid kernel, lean4lean, nanoda, con-leche, con-ron and Lean's
# default kernel, one after another. On the cluster set COMPARATOR_BWRAP=swarm/ORCH/final/bwrap_noclearenv.sh (its
# bwrap 0.4.0, and /home a link on the compute nodes) and TMPDIR (the exports go there).
#
#   swarm/ORCH/final/run.sh <dir>        exit: the comparator's (0 accepted, 1 rejected, 2 could not start)
set -uo pipefail
[ $# -eq 1 ] || { echo "usage: swarm/ORCH/final/run.sh <dir>" >&2; exit 2; }
dir=$(cd "$1" && pwd -P)
export PATH=$HOME/.elan/bin:$PATH
cd "$dir/lean" || exit 2
echo "== lake comparator --paranoid in $dir/lean ($(date '+%F %T')); TMPDIR=${TMPDIR:-}; COMPARATOR_BWRAP=${COMPARATOR_BWRAP:-}"
cat comparator.json
T=(); [ -x /usr/bin/time ] && T=(/usr/bin/time -v)
${T[@]+"${T[@]}"} lake comparator --paranoid > "$dir/comparator.txt" 2>&1; rc=$?
sed -n '/Build completed/,$p' "$dir/comparator.txt" | grep -vE "^\s*(✔|⣿)" | cut -c1-400 | tail -60
echo "== comparator: exit $rc (0 accepted, 1 rejected, 2 could not start) ($(date '+%F %T'))"
exit "$rc"
