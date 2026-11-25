# Last updated 2026-11-25 12:20 by M86 (Claude Fable 5.2)
"""M86: the unit nr2wt at its point Pb = (tau, y2, y3, ys, yn3) = (0, -16/3, 0, -16/3, 0) (order 4): the LOCAL
multiplicity at Pb of the fibre ideals  Ibar(t0) + (tau^k)  (rows of the chart nr2wt at t = t0, modulo P; P = 0: over
Q, with the exact rows), k = 1..KMAX: vdim of a standard basis for the local order ds after the translation to Pb
(-1: Pb is not an isolated point of that fibre). With t0 = 'gen' the same over the field F_P(t) (resp. Q(t)).
usage: pbloc.py P t0[,t0...] KMAX [timeout]     (t0 = residue, rational number or 'gen')"""
import sys, json, time
from fractions import Fraction
sys.path.insert(0, 'swarm/M86/work')
from lib86 import spec, load_rows, res, sing, emit, mono
from chartlib import toric_setup, toric_transform
P = int(sys.argv[1]); t0s = sys.argv[2].split(','); kmax = int(sys.argv[3]); tmo = float(sys.argv[4]) if len(sys.argv) > 4 else 600
V, bd, A = toric_setup(spec('nr2wt')); assert V == ['tau', 'y2', 'y3', 'ys', 'yn3'] and bd == ['tau']
if P:
    rows = load_rows(P)
    full = toric_transform(rows, V, bd, A)
else:
    rows0 = load_rows(65521); _, mins = toric_transform(rows0, V, bd, A, None, None, ret_mins=True)
    Rf = json.load(open('swarm/M83/scratch/g6_N10_Q.json')); RQ = [dict() for _ in Rf['rows']]
    for i, r in enumerate(Rf['rows']):
        for kk, e, co in r['terms']: RQ[i][(int(kk), tuple(e))] = Fraction(co)
    RQ = [r for r in RQ if r]
    assert len(RQ) == len(rows0)
    full = toric_transform(RQ, V, bd, A, None, None, mins=mins)
def cs(c):
    return '(%s)' % c if not P else '%d' % c
def rowstr(r, k, a):
    """the row modulo tau^k; t a parameter (a = 'gen') or t = a"""
    d = {}
    for key, c in r.items():
        if key[1] >= k: continue
        if a == 'gen': k2 = key; v = c
        else:
            tv = res(a, P) if P else Fraction(a)
            k2 = (0,) + key[1:]; v = c * (pow(tv, key[0], P) if P else tv ** key[0])
        d[k2] = (d.get(k2, 0) + v) % P if P else d.get(k2, 0) + v
    return '+'.join('%s%s' % (cs(c), mono(['t'] + V, kk)) for kk, c in d.items() if c) or '0'
print('== pbloc.py: p = %d, chart nr2wt, local multiplicity at Pb of Ibar(t0) + (tau^k), k = 1..%d' % (P, kmax), flush=True)
for a in t0s:
    out = []
    for k in range(1, kmax + 1):
        gens = ',\n'.join(rowstr(r, k, a) for r in full if r)
        fld = ('(%d, t)' % P) if a == 'gen' else '%d' % P
        code = ('ring r0 = %s, (%s), dp;\nideal J = %s;\nJ = J, tau^%d;\nring r = %s, (%s), ds;\nmap ph = r0, tau, y2 - 16/3, y3, ys - 16/3, yn3;\nideal K = std(ph(J));\n'
                % (fld, ','.join(V), gens, k, fld, ','.join(V)) + emit('v', 'string(dim(K)) + " " + string(vdim(K)) + " " + string(size(K))'))
        t1 = time.time(); r = sing(code, timeout=tmo)
        if not r.ok:
            out.append('k=%d: no answer (%s)' % (k, r.reason)); break
        d_, vd, sz = r.values['v'].split()
        out.append('k=%d: %s (%.0f s)' % (k, vd if d_ == '0' else 'dim %s' % d_, time.time() - t1))
    print('   t0 = %-6s %s' % (a, ';  '.join(out)), flush=True)
