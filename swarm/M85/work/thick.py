# Last updated 2026-11-24 13:51 by M85 (Claude Fable 5.2)
"""M85: (T1) in family form near ONE residue t0, tested on the thickenings t = t0 + s, s^m = 0 (m = 1 is the fibre):
   is theta^k in J_m := Ibar(t0 + s) + theta^(k+1) + (h_j theta^k) + (s^m)   in F_p[chart variables, s] ?
(Singular, degrevlex.) Necessary for (T1f) at t0 for every m; (T1f) at the points {theta = h_j = 0} over t0 is the
statement for all m at once (Krull), which needs Lemma C's certificate with D(t0) != 0 or a standard basis in
F_p[s]_(s)[x] (mode 'loc': the mixed order (dp, ds(1)) in Singular; reduce = 0 there is membership in the
localisation at s = 0, i.e. the statement for all m).
theta = the product of the variables in TH (comma separated); h_j: polynomials in the chart variables (H, ';').
usage: thick.py SYS.json P SPEC TH k H t0 m1,m2,...|loc [timeout]"""
import sys, json, time
from math import comb
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); spec = sys.argv[3]; tv = sys.argv[4].split(','); k = int(sys.argv[5])
H = [h for h in sys.argv[6].split(';') if h and h != '-']; a = sys.argv[7]; ms = sys.argv[8]
tmo = float(sys.argv[9]) if len(sys.argv) > 9 else 600
num, _, den = a.partition('/'); t0 = int(num) * pow(int(den) if den else 1, -1, P) % P
V, bd, A = toric_setup(spec)
rows = []
for p_ in S['polys']:
    if p_['label'] == 'inv': continue
    d = {}
    for kk, e, c in p_['terms']:
        key = (int(kk), tuple(e[:5])); d[key] = (d.get(key, 0) + int(c)) % P
    rows.append({x: v for x, v in d.items() if v})
T = toric_transform(rows, V, bd, A, k + 1, tv)          # rows modulo theta^(k+1), t-exponent first
thk = '*'.join('%s^%d' % (b, k) for b in tv); thk1 = '*'.join('%s^%d' % (b, k + 1) for b in tv)
def rowstr(r, m):
    """t = t0 + s, truncated modulo s^m (m None: no truncation)"""
    d = {}
    for key, c in r.items():
        kt = key[0]
        for j in range(kt + 1):
            if m is not None and j >= m: break
            kk = (j,) + key[1:]
            d[kk] = (d.get(kk, 0) + c * comb(kt, j) * pow(t0, kt - j, P)) % P
    return '+'.join('%d%s%s' % (c, '*s^%d' % kk[0] if kk[0] else '', ''.join('*%s^%d' % (n, x) for n, x in zip(V, kk[1:]) if x)) for kk, c in d.items() if c) or '0'
print('p = %d, chart %s, t0 = %s (%d), theta = %s, k = %d, localised at {%s}: is theta^k in Ibar(t0 + s) + theta^(k+1) + (h theta^k) + (s^m)?' % (P, spec.split(';')[0], a, t0, '*'.join(tv), k, ' = '.join(H) + ' = 0' if H else 'no localisation'), flush=True)
if ms == 'loc':
    t1 = time.time()
    code = ('ring r = %d, (%s,s), (dp(%d), ds(1));\nideal J = %s;\nJ = J, %s%s;\nideal Js = std(J);\nprint("LOC " + string(reduce(%s, Js) == 0) + " " + string(size(Js)));\nquit;\n'
            % (P, ','.join(V), len(V), ',\n'.join(rowstr(r, None) for r in T if r), thk1, ''.join(', (%s)*%s' % (h, thk) for h in H), thk))
    out = singular(code, timeout=tmo)
    l = [x for x in out.split('\n') if x.startswith('LOC ')]
    print('   localisation at s = 0 (mixed order (dp, ds(1)), standard basis): theta^k in J F_p[s]_(s)[x]: %s (%.0f s)' % (l[0].split()[1] + ', basis %s elements' % l[0].split()[2] if l else 'no answer: ' + out[-200:].replace('\n', ' | '), time.time() - t1), flush=True)
else:
    for m in [int(x) for x in ms.split(',')]:
        t1 = time.time()
        code = ('ring r = %d, (%s,s), dp;\nideal J = %s;\nJ = J, %s%s, s^%d;\nideal Js = std(J);\nint a = (reduce(%s, Js) == 0);\nideal Q = std(quotient(Js, ideal(%s)));\nprint("M " + string(a) + " " + string(dim(Js)) + " " + string(mult(Js)) + " " + string(dim(Q)) + " " + string(mult(Q)));\nquit;\n'
                % (P, ','.join(V), ',\n'.join(rowstr(r, m) for r in T if r), thk1, ''.join(', (%s)*%s' % (h, thk) for h in H), m, thk, thk))
        out = singular(code, timeout=tmo)
        l = [x for x in out.split('\n') if x.startswith('M ')]
        if not l:
            print('   m = %d: no answer (%.0f s): %s' % (m, time.time() - t1, out[-200:].replace('\n', ' | ')), flush=True); break
        f = l[0].split()
        print('   m = %d: theta^k in J_m: %s; J_m: dim %s mult %s; (J_m : theta^k): dim %s mult %s (dim -1 = the unit ideal)  (%.0f s)' % (m, 'YES' if f[1] == '1' else 'NO', f[2], f[3], f[4], f[5], time.time() - t1), flush=True)
