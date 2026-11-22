#!/bin/bash
# Addendum to M62 REVIEW (22 Nov 2026): the qexp stage-9 export read by X37's stage-9 conditional (fact 11bdaf28)
# against e50 with qexp's c-jet pivot labels, polynomial by polynomial (M62 Part B method; scripts unchanged).
# usage (repository root): swarm/M62/review/addendum_x37_s9.sh <scratch dir>   (core 8, < 3 GB; about 2 min)
# Reads swarm/X37/runs/iia_L9.raw.json (not in git; written by QEng(9, 'sym', 'sym', '0') = generate.raw_export(9);
# sha256 d39979c1..., reproduced by the fresh qexp dump below).
W=$1; PY=${PY:-$(pwd)/.venv/bin/python}
export PYTHONPATH=$(pwd) MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1
ulimit -v 3000000; mkdir -p $W/w_s9 $W/w_s9diag $W/x37
ST=swarm/X37/runs/iia_L9.raw.json
t() { local s=$(date +%s.%N); echo "### $*"; taskset -c 8 "$@"; echo "### exit $? $(echo "$(date +%s.%N) - $s" | bc) s"; }
sha256sum swarm/M31/qexp.py swarm/M50/e50.py swarm/M50/e50line.py swarm/M62/harm_gen.py swarm/M62/chk_flint.py \
  swarm/M62/chk_sing.py swarm/M62/tosing.py swarm/M62/qexp_dump.py $ST
# 1. the symbolic call, pivot labels of that call
t $PY swarm/M62/harm_gen.py 9 sym sym 0 0 $W/s9_e50.sing
t $PY swarm/M62/qexp_dump.py 9 sym sym 0 0 $W/s9_qexp_fresh.json
# qexp_dump.py passes extra=(h0, g0, s0, n2zero) to QEng.dump, X37's raw_export does not: drop those keys and compare
$PY -c "import json,sys; D=json.load(open(sys.argv[1])); [D.pop(k) for k in ('h0','g0','s0','n2zero')]; json.dump(D,open(sys.argv[2],'w'))" \
  $W/s9_qexp_fresh.json $W/s9_qexp_fresh_noextra.json
cmp $ST $W/s9_qexp_fresh_noextra.json && echo "fresh qexp dump (without the four extra keys) == stored export, byte-identical"
t $PY swarm/M62/chk_flint.py a1 $W/s9_e50.sing $ST
t $PY swarm/M62/chk_sing.py a1 $W/s9_e50.sing $ST $W/w_s9
# 2. the specialisation g0 = -8 h0 that the conditional makes after the export's elimination: e50 with g0 -> -8 h0 in
#    its raw rows BEFORE its elimination (pivot labels of the symbolic call), against the stored export specialised
#    after it (spec_json.py; the checkers' own substitution argument takes integers only)
t $PY swarm/M62/harm_gen.py 9 sym '*-8' 0 0 $W/s9diag_e50.sing --pivcall sym sym 0
t $PY swarm/M62/review/spec_json.py $ST -8 $W/s9diag_qexp.json
t $PY swarm/M62/chk_flint.py a1 $W/s9diag_e50.sing $W/s9diag_qexp.json
t $PY swarm/M62/chk_sing.py a1 $W/s9diag_e50.sing $W/s9diag_qexp.json $W/w_s9diag
# 3. the stored export is the certificate's input: X37's reduction from it reproduces stage9_equations.json
(cd swarm/X37 && t $PY resultants.py --export $W/x37/replayed.raw.json)
cmp $W/x37/replayed.raw.json swarm/X37/stage9_equations.json && echo "stage9_equations.json reproduced byte for byte"
# 4. fault control: one coefficient of one stored stage-9 row changed by +1 in a copy (must FAIL in both checkers)
$PY - $ST $W/s9_fault.json <<'EOF'
import json, sys
D = json.load(open(sys.argv[1]))
for r in D['conds']:
    if r[0] == 9:
        k = next(iter(r[2])); v = r[2][k]
        r[2][k] = str(int(v) + 1) if '/' not in v else v + '+1'
        print('fault: stage-9 row %s, monomial %s: %s -> %s' % (r[1], k, v, r[2][k])); break
json.dump(D, open(sys.argv[2], 'w'))
EOF
mkdir -p $W/w_fault
t $PY swarm/M62/chk_flint.py a1 $W/s9_e50.sing $W/s9_fault.json
t $PY swarm/M62/chk_sing.py a1 $W/s9_e50.sing $W/s9_fault.json $W/w_fault
sha256sum $W/s9_e50.sing $W/s9diag_e50.sing $W/s9diag_qexp.json $W/s9_qexp_fresh.json
