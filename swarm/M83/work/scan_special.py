# Last updated 2026-11-23 19:05 by M83 (Claude Fable 5.2)
"""M83: scan a whole line mod a small prime for the parameter values where the weighted-homogeneous order-k boundary
ideal J_k^h(t) of the stage-10 rows (weights w, x0 weight 1) does NOT have the generic leading-monomial ideal
(the special points of Lemma F'). One Singular process; prints the classes.
usage: scan_special.py SYS.json P w k [stage-9 JSON for the length drop list: no]"""
import sys, json, hashlib, collections
sys.path.insert(0, 'swarm/M83/work')
from chartlib import singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); w = [int(x) for x in sys.argv[3].split(',')]; k = int(sys.argv[4])
names = S['vars'][:5]
rows = []
for p_ in S['polys']:
    if p_['label'] == 'inv':
        inv = p_; continue
    rows.append([(int(kk), tuple(e[:5]), int(c) % P) for kk, e, c in p_['terms']])
# guard polynomial in t from the inverse row: coefficient of zt*nr2
G = {}
for kk, e, c in inv['terms']:
    if e[5] == 1: G[int(kk)] = (G.get(int(kk), 0) + int(c)) % P
code = ['ring r = %d, (%s,x0), wp(%s,1);\noption(redSB);\nint i; string s;' % (P, ','.join(names), ','.join(map(str, w)))]
ts = []
for t0 in range(P):
    if sum(c * pow(t0, kk, P) for kk, c in G.items()) % P == 0: continue
    F = []
    for terms in rows:
        d = {}
        for kk, e, c in terms:
            v = c * pow(t0, kk, P) % P
            d[e] = (d.get(e, 0) + v) % P
        d = {e: v for e, v in d.items() if v}
        if not d: continue
        D = max(sum(a * b for a, b in zip(w, e)) for e in d)
        tt = []
        for e, v in d.items():
            i = D - sum(a * b for a, b in zip(w, e))
            if i < k:
                tt.append('%d%s%s' % (v, '*x0^%d' % i if i else '', ''.join('*%s^%d' % (n, a) for n, a in zip(names, e) if a)))
        F.append('+'.join(tt))
    ts.append(t0)
    code.append('ideal I = %s;\nI = I + ideal(x0^%d);\nideal Is = std(I);\ns = ""; for (i = 1; i <= size(Is); i++) { s = s + string(leadmonom(Is[i])) + ";"; }\nprint("T %d " + string(dim(Is)) + " " + s);\nkill I; kill Is;' % (',\n'.join(F), k, t0))
code.append('quit;')
out = singular('\n'.join(code), timeout=3000)
cls = collections.defaultdict(list)
for l in out.split('\n'):
    if l.startswith('T '):
        _, t0, dim, s = l.split(' ', 3)
        cls[(dim, hashlib.sha256(';'.join(sorted(s.strip(';').split(';'))).encode()).hexdigest()[:12], len(s.strip(';').split(';')))].append(int(t0))
print('p = %d, w = %s, k = %d: %d parameter values (guards excluded), %d classes of leading-monomial ideals' % (P, w, k, len(ts), len(cls)))
for key, v in sorted(cls.items(), key=lambda kv: -len(kv[1])):
    print('  dim %s, LM sha %s, %d basis elements: %d values%s' % (key[0], key[1], key[2], len(v), '' if len(v) > 30 else ' ' + str(v)))
if sum(len(v) for v in cls.values()) != len(ts): print('MISSING', len(ts) - sum(len(v) for v in cls.values()), out[-500:])
