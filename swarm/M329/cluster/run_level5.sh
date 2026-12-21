#!/bin/bash
# run_level5.sh <out dir>: M329's declaration-level query on the verified build of job 33884030 (as the census).
# The reference project is only read: LEAN_PATH points at its compiled modules; Level5.lean and every output are
# written under <out dir>.
set -eu
OUT=$1
REF=$HOME/orcd/pool/orch/out/ORCH/checkM282/run-33884030-0/project/lean-pressure
IN=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$IN/../../.." && pwd)
mkdir -p "$OUT"
LP=$REF/.lake/build/lib/lean
for p in "$REF"/.lake/packages/*/; do LP=$LP:${p}.lake/build/lib/lean; done
export LEAN_PATH=$LP
python3 "$IN/make_level5.py" "$REPO" "$OUT" "$OUT/Level5.lean"
cd "$OUT"
LEAN=$HOME/.elan/toolchains/leanprover--lean4---v4.36.0/bin/lean
rc=0; /usr/bin/time -v "$LEAN" Level5.lean > level5.log 2> time.log || rc=$?
tail -5 level5.log
grep -E "Elapsed|Maximum resident|Exit status" time.log
exit $rc
