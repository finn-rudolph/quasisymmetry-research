# Last updated 2026-11-23 08:59 by M76 (Claude Opus 5.5)
"""Part B measurement (Singular): on X41's chart with r the only parameter, M = the F_p[r]- (or Q[r]-) module spanned
by the Macaulay rows z^j A2^k row_i (j <= KZ, k <= KA) of M75's scaled N (swarm/M75/mac.py); for each U_m, the ideal
quotient(M, gen(0,0,U_m)) = {c(r) : c e_Um in M}, std and factorize. Its generator E_m(r) is the smallest exceptional
polynomial of this formulation: Prop. 1's hypothesis for U_m holds at every (r0, z0, A2_0) with E_m(r0) != 0.
usage: sing_quot_chart.py KZ KA char [timeout_s=1200]   (char > 0: mod-p measurement, CLAIM-level)"""
import sys, subprocess, time
sys.path.insert(0, 'swarm/M75')
import mac
from math import lcm
KZ = int(sys.argv[1]); KA = int(sys.argv[2]); CH = int(sys.argv[3]); TO = int(sys.argv[4]) if len(sys.argv) > 4 else 1200
c3, order, N = mac.build(11)
kidx = {k: i for i, k in enumerate(order)}
uks = [kidx[k] for k in order if not any(k[0])]
base = []
dz = da = 0
for st, lab, row in N:
    ent = {}
    for k, f in row.items():
        for m, c in f.to_dict().items():
            m = tuple(int(x) for x in m)
            ent.setdefault((m[1], m[2], kidx[k]), {})[m[0]] = c
            dz = max(dz, m[1]); da = max(da, m[2])
    L = lcm(*[int(c.q) for f in ent.values() for c in f.values()])
    base.append({key: {i: int(c * L) for i, c in f.items()} for key, f in ent.items()})
na = KA + da + 1
def col(ez, ea, c): return (ez * na + ea) * len(order) + c + 1
gens = []
for j in range(KZ + 1):
    for k in range(KA + 1):
        for b in base:
            terms = []
            for (ez, ea, c), f in sorted(b.items()):
                p = '+'.join('(%d)*r^%d' % ((v % CH) if CH else v, i) for i, v in sorted(f.items()) if (v % CH if CH else v))
                if p: terms.append('(%s)*gen(%d)' % (p, col(ez + j, ea + k, c)))
            if terms: gens.append('+'.join(terms))
fn = 'swarm/M76/scratch/sqc_KZ%d_KA%d_c%d.sing' % (KZ, KA, CH)
with open(fn, 'w') as fh:
    fh.write('ring R = %d, (r), (c, dp);\noption(redSB);\nmodule M = ' % CH + ',\n'.join(gens) + ';\n')
    fh.write('int tt = timer;\nmodule S = std(M);\nprint("std done, size " + string(size(S)) + ", time " + string(timer - tt));\n')
    for u in uks:
        fh.write('ideal I = std(quotient(S, module(gen(%d))));\n' % col(0, 0, u))
        fh.write('print("target U%d: quotient generators " + string(size(I)) + ", deg " + string(deg(I[1])));\n' % (order[u][1] + 1))
        fh.write('print(factorize(I[1]));\nkill I;\n')
    fh.write('print("time " + string(timer - tt));\nquit;\n')
t0 = time.time()
try:
    out = subprocess.run(['Singular', '-q', fn], capture_output=True, text=True, timeout=TO)
    print(out.stdout[-8000:], out.stderr[-2000:])
except subprocess.TimeoutExpired:
    print('NO ANSWER: Singular timed out after %d s' % TO)
print('chart KZ=%d KA=%d char %d: %.1fs' % (KZ, KA, CH, time.time() - t0))
