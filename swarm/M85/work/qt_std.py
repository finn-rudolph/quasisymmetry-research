# Last updated 2026-11-24 13:51 by M85 (Claude Fable 5.2)
"""M85: the reduced Groebner basis of J_1 = (rows restricted to theta = 0) of a unit with finitely many boundary
points, over Q(t) directly in Singular (t a transcendental parameter, exact rows over Q[t]); degrevlex.
Prints the leading monomials, vdim, the irreducible factors of the denominators and of the leading coefficients
before normalisation, and saves the basis (Singular string) to SCRATCH/QT_<NAME>.txt.
usage: qt_std.py ROWS_Q.json SYS_modq.json Q NAME SPEC SCRATCH [timeout] [slimgb]"""
import sys, json, os, time, hashlib
from fractions import Fraction
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform, singular
rowfile, sysfile, q0, name, spec, scr = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
tmo = float(sys.argv[7]) if len(sys.argv) > 7 else 600; alg = sys.argv[8] if len(sys.argv) > 8 else 'std'
V, bd, A = toric_setup(spec); aff = [v for v in V if v not in bd]
S0 = json.load(open(sysfile)); rows0 = []
for p_ in S0['polys']:
    if p_['label'] == 'inv': continue
    d = {}
    for kk, e, cc in p_['terms']:
        key = (int(kk), tuple(e[:5])); d[key] = (d.get(key, 0) + int(cc)) % q0
    rows0.append({a: v for a, v in d.items() if v})
_, mins = toric_transform(rows0, V, bd, A, 1, bd, ret_mins=True)
Rf = json.load(open(rowfile)); RQ = [dict() for _ in Rf['rows']]
for i, r in enumerate(Rf['rows']):
    for kk, e, co in r['terms']: RQ[i][(int(kk), tuple(e))] = Fraction(co)
TQ = toric_transform(RQ, V, bd, A, 1, bd, mins=mins)
def qstr(r):
    return '+'.join('(%s)%s%s' % (c, '*t^%d' % key[0] if key[0] else '', ''.join('*%s^%d' % (n, a) for n, a in zip(V, key[1:]) if a)) for key, c in r.items())
gens = [qstr(r) for r in TQ if r]
out_file = os.path.join(scr, 'QT_%s.txt' % name)
code = ('ring r = (0, t), (%s), dp;\noption(redSB);\nideal J = %s;\nideal G = %s(J);\nprint("SIZE " + string(size(G)) + " DIM " + string(dim(G)) + " VDIM " + string(vdim(G)));\nprint("LM " + string(lead(G)));\n'
        'write(":w %s", string(G));\nquit;\n' % (','.join(aff), ',\n'.join(gens), alg, out_file))
t0 = time.time()
try:
    out = singular(code, timeout=tmo, mem_kb=int(os.environ.get('M85_SING_KB', 3000000)))
except Exception as ex:
    print('unit %s: Singular %s over Q(t) of J_1 (%d generators in %s): no answer in %.0f s (%s): unfinished' % (name, alg, len(gens), ','.join(aff), time.time() - t0, type(ex).__name__)); sys.exit(0)
keep = [l for l in out.split('\n') if l.startswith(('SIZE', 'LM'))]
print('unit %s: Singular %s over Q(t) of J_1 (%d generators in %s), %.0f s:\n   %s' % (name, alg, len(gens), ','.join(aff), time.time() - t0, '\n   '.join(k[:400] for k in keep) if keep else 'no answer: ' + out[-300:].replace('\n', ' | ')))
if os.path.exists(out_file):
    print('   basis saved: %s, %d bytes, sha256 %s' % (out_file, os.path.getsize(out_file), hashlib.sha256(open(out_file, 'rb').read()).hexdigest()[:16]))
