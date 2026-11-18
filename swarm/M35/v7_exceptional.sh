#!/usr/bin/env bash
# Cross-check of the exceptional stage-9 parameter values of (ii-b) on the p0-line through (1,6,1/2,-1/3), mod 65521:
# (1) eliminant in p0 for target nr3 (msolve -e); (2) its roots in F_p; (3) at such a root the NUMERIC slice must be
# non-unit for nr3 at stage 9 and unit at stage 10.  From the repository root; output runs/v7_exceptional.txt
out=swarm/M35/runs/v7_exceptional.txt; : > $out
SW_MEM_GB=2 SW_TIMEOUT=1200 swarm/sw run M35 swarm/M35/ax1.py --L 9 --mode iib --pelim 1 --plast 1 --h0=1 --g0=6 --p0 sym --l0=-1/3 --tag ex9 > /dev/null 2>&1
f=swarm/M35/runs/ex9_nr3.ms; nv=$(head -1 $f | tr ',' '\n' | wc -l)
timeout 900 taskset -c 13-15 msolve -e $((nv-1)) -g 2 -t 2 -f $f -o $f.out > /dev/null 2>&1
root=$(.venv/bin/python - <<'PY'
import re
from flint import nmod_poly
p = 65521
txt = ''.join(l.strip() for l in open('swarm/M35/runs/ex9_nr3.ms.out') if not l.startswith('#'))
first = txt.lstrip('[').split(',')[0]
co = {}
for sign, c, e in re.findall(r'([+-]?)(\d+)\*p0\^(\d+)', first):
    co[int(e)] = int(c)
m = re.search(r'\+(\d+)$', first)
co[0] = int(m.group(1)) if m else 0
deg = max(co)
f = nmod_poly([co.get(i, 0) for i in range(deg + 1)], p)
fac = f.factor()[1]
roots = [int((-q[0]) * pow(int(q[1]), -1, p)) % p for q, e in fac if q.degree() == 1]
print('eliminant degree %d; degrees of its irreducible factors mod %d: %s; roots in F_p: %s' % (deg, p, sorted(q.degree() for q, e in fac), roots), file=open('swarm/M35/runs/v7_exceptional.txt', 'a'))
print(roots[0] if roots else '')
PY
)
rm -f swarm/M35/runs/ex9_*
if [ -n "$root" ]; then
  swarm/M35/axrun.sh ex9n 600 2 -- --L 9 --mode iib --h0=1 --g0=6 --p0=$root --l0=-1/3 --p 65521 2>&1 | grep -E "nr3|ni3|s1" | sed "s/^/   stage 9, p0 = $root: /" >> $out
  swarm/M35/axrun.sh ex10n 900 2 -- --L 10 --mode iib --h0=1 --g0=6 --p0=$root --l0=-1/3 --p 65521 2>&1 | grep -E "nr3|ni3|s1" | sed "s/^/   stage 10, p0 = $root: /" >> $out
fi
echo "v7 done" >> $out
