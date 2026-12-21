#!/bin/bash
# run_census.sh <out dir>: the declaration census (census_body.lean) on the verified build of job 33884030.
# The reference project is only read: LEAN_PATH points at its compiled modules; Census.lean and every output are
# written under <out dir>.
set -eu
OUT=$1
REF=$HOME/orcd/pool/orch/out/ORCH/checkM282/run-33884030-0/project/lean-pressure
IN=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT/census"
LP=$REF/.lake/build/lib/lean
for p in "$REF"/.lake/packages/*/; do LP=$LP:${p}.lake/build/lib/lean; done
export LEAN_PATH=$LP
echo "sources: $(cd "$REF" && find QS -name '*.lean' | LC_ALL=C sort | xargs sha256sum | sha256sum | cut -c1-16) ($(cd "$REF" && find QS -name '*.lean' | wc -l) files)"
python3 "$IN/make_census.py" "$REF" "$OUT/census" "$OUT/Census.lean"
cd "$OUT"
LEAN=$HOME/.elan/toolchains/leanprover--lean4---v4.36.0/bin/lean
rc=0; /usr/bin/time -v "$LEAN" Census.lean > census.log 2> time.log || rc=$?
tail -20 census.log
grep -E "Elapsed|Maximum resident|Exit status" time.log
ls -la census
exit $rc
