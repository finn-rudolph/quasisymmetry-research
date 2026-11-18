#!/bin/bash
# Orchestrator (18 Nov): M31's job LD with another variable order. Lift B (order tt,s1v,nr3,a2v) passed
# lineD_verify.py with target D_B(h0) of degree 427 (factors (1,7),(2,1),(4,1),(4,1),(410,1)); lift A did not finish in
# 11.5 h. A second target coprime to D_B (up to powers of h0) completes the line 16 h0 + g0 = 0 (lineD_gcd.py).
# Usage (repository root, after lineD_gen.py has written swarm/M31/cluster/lineD_system.json), e.g. via shell_job.sbatch:
#   swarm/ORCH/cluster/m31_ld_order.sh <tag> <comma-separated order of tt,a2v,nr3,s1v> <outdir>
set -u
T=$1; VO=$2; O=$3; mkdir -p "$O"
D=swarm/M31/cluster
rm -f $D/lineD_${T}_*.terms.txt
python -B - "$T" "$VO" <<'EOF'
import json, sys
tag, vo = sys.argv[1], sys.argv[2]
polys = json.load(open('swarm/M31/cluster/lineD_system.json'))['polys']
with open('swarm/M31/cluster/lineD_%s.sing' % tag, 'w') as fh:       # same format as lineD_gen.py
    fh.write('ring r = (0,h0), (%s), dp;\nshort = 0;\n' % vo)
    fh.write('ideal I = %s,\n1 - tt*s1v;\n' % ',\n'.join(polys))
    fh.write('matrix T = lift(I, ideal(1));\nint i; poly p; string line;\n')
    fh.write('for (i = 1; i <= nrows(T); i++) { p = T[i, 1]; while (p != 0) { line = string(numerator(leadcoef(p))) + "|" + string(denominator(leadcoef(p))) + "|" + string(leadmonom(p)); '
             'write("swarm/M31/cluster/lineD_%s_" + string(i) + ".terms.txt", line); p = p - lead(p); } }\n' % tag)
    fh.write('print("PARAMETER_LIFT_DONE");\nquit;\n')
print('EXPORTED swarm/M31/cluster/lineD_%s.sing (order %s)' % (tag, vo))
EOF
/usr/bin/time -v Singular -q < $D/lineD_$T.sing > "$O/lift_$T.log" 2>&1
grep -E "PARAMETER_LIFT_DONE|Elapsed|Maximum resident|rror" "$O/lift_$T.log" | head
echo "== verify $T"
/usr/bin/time -v python -B $D/lineD_verify.py $T > "$O/verify_$T.log" 2>&1
grep -v -E "^\s+[A-Z][a-z]" "$O/verify_$T.log" | tail -n 4; grep -E "Elapsed|Maximum resident" "$O/verify_$T.log"
cp $D/lineD_$T.target.txt "$O/" 2>/dev/null
if [ -f $D/lineD_B.target.txt ]; then
  echo "== gcd with B"
  python -B - "$T" <<'EOF'
import sys, os, runpy
sys.set_int_max_str_digits(0)
src = open('swarm/M31/cluster/lineD_gcd.py').read().replace("read('A')", "read('%s')" % sys.argv[1])
exec(compile(src, 'swarm/M31/cluster/lineD_gcd.py', 'exec'), {'__file__': os.path.abspath('swarm/M31/cluster/lineD_gcd.py'), '__name__': '__main__'})
EOF
fi
