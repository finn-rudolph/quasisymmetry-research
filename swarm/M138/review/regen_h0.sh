#!/bin/bash
# M138 referee: the h0 = 0 core mod 65521 and 65519 (core60) and the exact core (the lane's core60q.py), compared at both
# primes.  usage: bash swarm/M138/review/regen_h0.sh S
set -eu
S=$1; mkdir -p "$S"
RUN="env SW_CORES=4-7 SW_MEM_GB=4 SW_TIMEOUT=1800 swarm/sw run M138"
RAW=swarm/X45/scratch/raw_L11_0ss.json
sha256sum $RAW
for P in 65521 65519; do
  [ -f $S/core_h0_$P.pkl ] || $RUN swarm/M60/core60.py $RAW $P - t u $S/core_h0_$P.pkl --order lin | tail -1
  $RUN swarm/M138/corehash.py $S/core_h0_$P.pkl
done
/usr/bin/time -f "core60q: %e s, %M KB" $RUN swarm/M138/core60q.py $RAW 65521 - t u $S/core_h0_exact.pkl --order lin --check $S/core_h0_65521.pkl 2>&1 | grep -E "CHECK|sha256|max coefficient|core60q" | cut -c1-200
$RUN -c "
import pickle
E = pickle.load(open('$S/core_h0_exact.pkl','rb')); C = pickle.load(open('$S/core_h0_65519.pkl','rb')); P = C['p']
assert list(E['names']) == list(C['names'])
def norm(d):
    d = {e: c % P for e, c in d.items() if c % P}; lead = max(d); inv = pow(d[lead], -1, P)
    return repr(sorted((e, c * inv % P) for e, c in d.items()))
print('exact core reduced mod %d equals core60 at %d up to scalars: %s (%d, %d polys)' % (P, P, sorted(map(norm, E['polys'])) == sorted(map(norm, C['polys'])), len(E['polys']), len(C['polys'])))
"
