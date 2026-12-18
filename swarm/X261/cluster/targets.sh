#!/usr/bin/env bash
# Run in a private cached lean-pressure directory, with lean/check.py available.
set -euo pipefail
export LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-8}
out=$(realpath "${1:-.}")
mkdir -p scratch .lake/check
targets=(QS.Proofs.TransverseEndFastGlobal QS.Data.TransverseEndForceElimination
         QS.Proofs.TransverseInvTests QS.Proofs.TransverseKernelRigidity
         QS.Tests.RankOneInterfaces QS.Tests.RankSliceInterfaces QS.Tests.OneCircleWitness)
/usr/bin/time -v lake build "${targets[@]}" >"$out/X261-build.log" 2>&1 || {
    grep -m20 '^error:' "$out/X261-build.log" | cut -c1-300 || true
    tail -30 "$out/X261-build.log"
    exit 1
}
tail -25 "$out/X261-build.log"
roots=(QS.RankTransverse.V.Path.{zero_bounds,bounded_decay,fast_test,linear_test,lift_test,polar_rows})
{
    echo module
    echo 'import QS.Proofs.TransverseInvTests'
    echo 'import QS.Proofs.TransverseKernelRigidity'
    printf '#print axioms %s\n' "${roots[@]}" QS.TransverseKernelRigidity.proof
} >scratch/X261Roots.lean
lake lean scratch/X261Roots.lean >"$out/X261-roots.log" 2>&1
tail -15 "$out/X261-roots.log"
# Use the repository checker's own traversal, restricted to the one root.
# As in check.py its generated checker imports the full proof values.
python3 - <<'PY'
from pathlib import Path
src=Path('../lean/check.py').read_text().split('AXIOMS_LEAN = r"""',1)[1].split('"""',1)[0]
src=src.replace('MODULES','"QS.Proofs.TransverseKernelRigidity"')
src=src.replace('OUTFILE','".lake/check/X261.out"')
Path('.lake/check/X261.lean').write_text('import Lean\nimport QS.Proofs.TransverseKernelRigidity\n'+src)
PY
lake env lean .lake/check/X261.lean
cat .lake/check/X261.out
python3 - "$out/X261-roots.log" "${roots[@]}" <<'PY'
import re,runpy,sys
from pathlib import Path
log=Path(sys.argv[1]).read_text()
standard={'propext','Quot.sound','Classical.choice'}
for root in sys.argv[2:]+['QS.TransverseKernelRigidity.proof']:
    query=re.search("'"+re.escape(root)+r"' depends on axioms:\s*\[([^\]]+)\]",log)
    assert query,root
    assert {x.strip() for x in query[1].split(',')}==standard|({'sorryAx'} if root.endswith('.proof') else set()),root
want={'QS.RankTransverse.V.'+n for n in ('Fast.Projective.curves','Path.no_other',
      'Path.iso_limit','Path.fast_center','Path.fast_grading')}
rows=Path('.lake/check/X261.out').read_text().splitlines()
entry,=[s for s in rows if s.startswith('PROOF\tQS.TransverseKernelRigidity.proof\t')]
user_name=runpy.run_path('../lean/check.py')['user_name']
assert {user_name(x) for x in entry.split('\t')[2].split(',')}==want,entry
print('Six local closures use only the standard axioms. The top proof has exactly the five inherited obligations.')
PY
