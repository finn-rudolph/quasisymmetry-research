# Last updated 2026-11-24 16:26 by the referee of M85 (Claude Opus 5.5)
"""Referee of M85: an independent check of Lemma G'' ((T2) in family form) for one unit, from the EXACT rows over
Q[t] (swarm/M83/scratch/g6_N10_Q.json, sha256 248c1ead32914174) with an own chart transform (not chartlib, not
rows_full.py), against the lane's reconstructed basis G (swarm/M85/scratch/GF_Q_<unit>_k<k>_<mo>.json).
Checks (Singular 4.4.1):
  Q0  every element of G has leading coefficient 1 in G's own monomial order (recomputed here);
  Q1  (G'1) over Q: lead(std(G)) = lead(G);
  Q2  (G'2) over Q: every generator of J_k (own transform, truncated mod theta^k, theta^k, zg g(t) - 1) reduces to 0;
  D   no denominator of G divisible by 65521 or 65519;
  P   (G'3) at q in {65521, 65519}, in Singular alone: (a) G mod q reduces to 0 modulo std(J_k mod q) for degrevlex,
      (b) G mod q is a Groebner basis in G's order (lead(std(Gq)) = lead(Gq)), (c) J_k mod q reduces to 0 modulo Gq.
      So (G mod q) = J_k mod q with leading ideal <LM(G)>. (The same three steps as the lane's frecon.py; a direct
      block-order std of J_k mod q ran more than 4 min for a3vwt and was stopped.)
usage: ref_fam.py UNIT SPEC K GFJSON [noP]"""
import sys, json, subprocess, time, hashlib
from fractions import Fraction
unit, spec, K, gfile = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
doP = not (len(sys.argv) > 5 and sys.argv[5] == 'noP')
ROWS = 'swarm/M83/scratch/g6_N10_Q.json'
raw = open(ROWS, 'rb').read(); print('exact rows %s sha256 %s' % (ROWS, hashlib.sha256(raw).hexdigest()[:16]))
E = json.loads(raw)
rows = []
for p_ in E['polys']:
    if p_['label'] == 'inv':
        continue
    d = {}
    for k, e, c in p_['terms']:
        key = (int(k), tuple(e[:5])); d[key] = d.get(key, 0) + Fraction(c)
    rows.append({a: v for a, v in d.items() if v})
sp = dict(x.split('=', 1) for x in spec.split(';'))
V = sp['vars'].split(','); bd = sp['bd'].split(','); th = sp['th'].split('*') if 'th' in sp else bd
A = []
for n in ['a2v', 'a3v', 's1v', 'nr2', 'nr3']:
    e = [0] * len(V)
    for f in sp[n].split('*'):
        b, _, a = f.partition('^'); e[V.index(b)] += int(a) if a else 1
    A.append(e)
gens = []
for r in rows:
    tr = {}
    for (k, e), c in r.items():
        u = tuple(sum(A[i][j] * e[i] for i in range(5)) for j in range(len(V)))
        tr[(k, u)] = tr.get((k, u), 0) + c
    sh = [min(u[j] for (_, u) in tr) if V[j] in bd else 0 for j in range(len(V))]
    out = {}
    for (k, u), c in tr.items():
        uu = tuple(u[j] - sh[j] for j in range(len(V)))
        assert min(uu) >= 0
        if all(uu[V.index(b)] >= K for b in th):
            continue  # divisible by theta^K
        out[(k, uu)] = c
    if out:
        gens.append(out)
def qs(r, q=None):
    ts = []
    for (k, u), c in r.items():
        if q:
            v = c.numerator * pow(c.denominator, -1, q) % q
            if not v: continue
            cs = str(v)
        else:
            cs = '(%s)' % c
        ts.append(cs + ''.join('*%s^%d' % (n, a) for n, a in zip(V, u) if a) + ('*t^%d' % k if k else ''))
    return '+'.join(ts) if ts else '0'
GF = json.load(open(gfile)); order = GF['order']; mo = GF['mo']
assert GF['spec'] == spec and GF['k'] == K, (GF['spec'], GF['k'])
nv = len(order)
ringord = '(dp(%d),dp(1))' % (nv - 1) if mo == 'block' else 'dp'
G = []; dens = 1; nterm = 0; maxb = 0
from math import gcd
for lm, terms in GF['G']:
    tl = []
    for e, num, den in terms:
        num, den = int(num), int(den); nterm += 1; maxb = max(maxb, num.bit_length(), den.bit_length())
        dens = dens * den // gcd(dens, den)
        tl.append((tuple(e), Fraction(num, den)))
    G.append(tl)
def gs(tl, q=None):
    ts = []
    for e, c in tl:
        if q:
            v = c.numerator * pow(c.denominator, -1, q) % q
            if not v: continue
            cs = str(v)
        else:
            cs = '(%s)' % c
        ts.append(cs + ''.join('*%s^%d' % (n, a) for n, a in zip(order, e) if a))
    return '+'.join(ts)
th_s = '*'.join('%s^%d' % (b, K) for b in th)
Jq = lambda q=None: ',\n'.join([qs(r, q) for r in gens] + [th_s, 'zg*(8*t^2+6*t)-1'])
print('unit %s k=%d: %d generators of J_k (own transform, %d terms); G: %d elements, %d terms, %d bits, order %s %s' %
      (unit, K, len(gens) + 2, sum(len(r) for r in gens), len(G), nterm, maxb, ','.join(order), ringord))
print('D denominators of G divisible by 65521: %s, by 65519: %s' % (dens % 65521 == 0, dens % 65519 == 0), flush=True)
def sing(code, tmo):
    r = subprocess.run('ulimit -v 5000000; Singular -q', shell=True, input=code, capture_output=True, text=True, timeout=tmo)
    return r.stdout + r.stderr[-500:]
t0 = time.time()
code = ('ring r = 0, (%s), %s;\nideal G = %s;\nint i; int mon = 1; for (i = 1; i <= ncols(G); i++) { if (leadcoef(G[i]) != 1) { mon = 0; } }\n'
        'print("Q0 " + string(mon));\nideal J = %s;\nattrib(G, "isSB", 1);\nprint("Q2 " + string(size(reduce(J, G))) + " of " + string(ncols(J)));\n'
        'attrib(G, "isSB", 0);\nideal S = std(G);\nideal L1 = lead(G); ideal L2 = lead(S); attrib(L2, "isSB", 1); ideal L1s = std(L1);\n'
        'print("Q1 " + string(size(reduce(L1, L2)) == 0) + " " + string(size(reduce(L2, L1s)) == 0));\nprint("DIM " + string(dim(S)));\nquit;\n'
        % (','.join(order), ringord, ',\n'.join(gs(t) for t in G), Jq()))
o = sing(code, 3000)
print('over Q (%.0f s): %s' % (time.time() - t0, ' | '.join(l for l in o.split('\n') if l[:2] in ('Q0', 'Q1', 'Q2', 'DI') or 'error' in l.lower())), flush=True)
if doP:
    for q in (65521, 65519):
        t0 = time.time()
        # (a) G mod q lies in J mod q: reduce modulo std(J mod q) for degrevlex (a block-order std mod q is slow);
        # (b) G mod q is a Groebner basis in G's order (lead(std(Gq)) = lead(Gq)); (c) J mod q reduces to 0 modulo Gq.
        # Then (Gq) = J mod q, and its leading ideal in G's order is <LM(G)>.
        code = ('ring r1 = %d, (%s), dp;\nideal J = %s;\nideal S = std(J);\nideal Gq = %s;\nprint("P a " + string(size(reduce(Gq, S))));\n'
                'ring r2 = %d, (%s), %s;\nideal Gq = imap(r1, Gq); ideal J = imap(r1, J);\nideal G2 = std(Gq);\n'
                'ideal L1 = lead(Gq); ideal L2 = lead(G2); attrib(L2, "isSB", 1); ideal L1s = std(L1);\n'
                'print("P b " + string(size(reduce(L1, L2)) == 0) + " " + string(size(reduce(L2, L1s)) == 0));\nattrib(Gq, "isSB", 1);\n'
                'print("P c " + string(size(reduce(J, Gq))) + " of " + string(ncols(J)));\nquit;\n'
                % (q, ','.join(order), Jq(q), ',\n'.join(gs(t, q) for t in G), q, ','.join(order), ringord))
        o = sing(code, 3000)
        print('q = %d (%.0f s): %s' % (q, time.time() - t0, ' | '.join(l for l in o.split('\n') if l.startswith('P ') or 'error' in l.lower())), flush=True)
