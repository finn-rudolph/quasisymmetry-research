#!/usr/bin/env bash
# M197: comparator challenge of the eight-row single-jet check, from the checkout root:
#   bash swarm/M197/replay/comparator.sh <ID> [direct|truncated|wrong]
# direct    : challenge AngularEightChallenge.lean (4 theorems), solution QS.Lib.AngularEightLink
# truncated : challenge AngularEightChallengeTruncated.lean (topCheck_truncated), solution QS.Lib.AngularEightTruncated
# wrong     : AngularEightChallengeWrong.lean (sign of det_rowMatrix flipped) against the direct solution; must fail
# The challenge file is copied into lean-pressure/QS/Tests/ for the run and removed afterwards (never committed).
# --paranoid runs all six kernels; --inadvisably-no-sandbox because bubblewrap cannot start inside the swarm
# sandbox (run it without that flag on a host with bwrap).
set -uo pipefail
id=${1:?usage: comparator.sh <ID> [direct|truncated|wrong]}
which=${2:-direct}
case $which in
  direct) src=AngularEightChallenge.lean; mod=AngularEightChallenge; cfg=comparator.json ;;
  truncated) src=AngularEightChallengeTruncated.lean; mod=AngularEightChallengeTruncated; cfg=comparator_truncated.json ;;
  wrong) src=AngularEightChallengeWrong.lean; mod=AngularEightChallenge; cfg=comparator.json ;;
  *) echo "unknown case $which"; exit 2 ;;
esac
ch=lean-pressure/QS/Tests/$mod.lean
cp "swarm/M197/replay/$src" "$ch"
trap 'rm -f "$ch"' EXIT
sha256sum "swarm/M197/replay/$src" "swarm/M197/replay/$cfg"
git rev-parse HEAD
swarm/sw lean-pressure "$id" lake build "QS.Tests.$mod" 2>&1 | grep -E 'error|Build completed' || true
/usr/bin/time -f "comparator ($which): wall %e s, user %U s, sys %S s, max RSS %M KB" \
  swarm/sw lean-pressure "$id" lake comparator --config="$PWD/swarm/M197/replay/$cfg" --paranoid \
    --inadvisably-no-sandbox 2>&1 | grep -v '^\[sw\]'
echo "exit ${PIPESTATUS[0]}"
