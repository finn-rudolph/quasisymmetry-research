# Last updated 2026-11-24 13:11 by M85 (Claude Fable 5.2)
"""M85: (T2) in family form for a unit with FINITELY many boundary points (Bs, Bn), by Lemma E and Lemma G at the
generic point of the special fibre (theorem.md Sec. 3). Input: the reduced Groebner basis G of J_1 over Q(t) computed
by Singular itself from the exact rows (work/qt_std.py: SCRATCH/QT_<NAME>.txt).
 (a) G is recomputed here only if the file is missing.
 (b) good reduction at the generic point of the special fibre, for each prime q in QS:
     (G1) every element of G, cleared of denominators (primitive over Z[t]), has a leading coefficient in Z[t] that is
          not 0 modulo q;
     (G2) the leading ideal of J_1 mod q over F_q(t) is <LM(G)>, in Singular alone: with Gq := G mod q,
          (i) the cleared elements of G reduce to 0 modulo S := std(J_1 mod q) for degrevlex with t a ring variable
              (so Gq lies in J_1 F_q(t)[x]);  (ii) over F_q(t), std(Gq) has the leading ideal of Gq (Gq is a Groebner
              basis) and (iii) the generators of J_1 mod q reduce to 0 modulo Gq.  So (Gq) = J_1 F_q(t)[x].
 (c) modulo q, at each given t0: the fibre of J_1 has length L and L distinct points (all simple: the boundary scheme
     is unramified over the base there), and the fibre of the saturation (J_1 mod q : (t - t0)^infinity) at t0 has the
     same length (every point lies on a sheet of the family, i.e. in the closure of the generic fibre).
Then (Lemma E) Z_(q)[t][x]/J_1 is etale over Z_(q)[t] at every boundary point over t0: (T2f) holds there.
usage: etale_unit.py ROWS_Q.json SYS_modq.json Q0 NAME SPEC SCRATCH QS(,) t0 [t0 ...]"""
import sys, json, os, time, re
from fractions import Fraction
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform, singular
rowfile, sysfile, q0, name, spec, scr = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
QS = [int(x) for x in sys.argv[7].split(',')]; t0s = sys.argv[8:]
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
TQ = [r for r in toric_transform(RQ, V, bd, A, 1, bd, mins=mins) if r]
def qstr(r):
    return '+'.join('(%s)%s%s' % (c, '*t^%d' % key[0] if key[0] else '', ''.join('*%s^%d' % (n, a) for n, a in zip(V, key[1:]) if a)) for key, c in r.items())
def pstr(r, q):
    return '+'.join('%d%s%s' % (int(c.numerator) * pow(int(c.denominator), -1, q) % q, '*t^%d' % key[0] if key[0] else '', ''.join('*%s^%d' % (n, a) for n, a in zip(V, key[1:]) if a)) for key, c in r.items() if int(c.numerator) % q)
gfile = os.path.join(scr, 'QT_%s.txt' % name)
assert os.path.exists(gfile), 'run qt_std.py first'
G = open(gfile).read().strip()
print('unit %s (boundary %s = 0; variables %s): %d generators of J_1 over Q[t]; G = Singular std over Q(t), %d bytes' % (name, bd[0], ','.join(aff), len(TQ), len(G)), flush=True)
# (a') G generates J_1 over Q(t) and is a Groebner basis (rechecked), leading monomials, cleared leading coefficients
code = ('ring r = (0, t), (%s), dp;\nideal J = %s;\nideal G = %s;\nideal G2 = std(G);\nideal L1 = lead(G); ideal L2 = lead(G2); attrib(L2, "isSB", 1); ideal L1s = std(L1);\n'
        'print("A1 " + string(size(reduce(L1, L2)) == 0) + " " + string(size(reduce(L2, L1s)) == 0));\nattrib(G, "isSB", 1);\nprint("A2 " + string(size(reduce(J, G))) + " of " + string(ncols(J)));\n'
        'print("A3 " + string(vdim(G2)));\nint i; poly h;\nfor (i = 1; i <= ncols(G); i++) { h = cleardenom(G[i]); print("LM " + string(leadmonom(h))); print("LC " + string(leadcoef(h))); print("CL " + string(h)); }\nquit;\n'
        % (','.join(aff), ',\n'.join(qstr(r) for r in TQ), G))
t1 = time.time(); out = singular(code, timeout=1200)
lms = [l[3:].strip() for l in out.split('\n') if l.startswith('LM ')]; lcs = [l[3:].strip() for l in out.split('\n') if l.startswith('LC ')]; cls = [l[3:].strip() for l in out.split('\n') if l.startswith('CL ')]
a = {l.split()[0]: l for l in out.split('\n') if l.startswith('A')}
print('(a) over Q(t) (Singular, %.0f s): G is a Groebner basis: %s; generators of J_1 not reducing to 0: %s; vdim %s; %d elements' % (time.time() - t1, a.get('A1', '?')[3:], a.get('A2', '?')[3:], a.get('A3', '?')[3:], len(lms)), flush=True)
def polymod(s, q):
    """a polynomial in t with integer coefficients (Singular string, possibly in parentheses) modulo q: list of coefficients"""
    s = s.strip().strip('()').replace(' ', '').replace('-', '+-'); co = {}
    for term in [x for x in s.split('+') if x]:
        m = re.fullmatch(r'(-?\d*)\*?(t(\^(\d+))?)?', term); assert m, term
        c = m.group(1); c = -1 if c == '-' else (1 if c == '' else int(c)); e = 0 if m.group(2) is None else int(m.group(4) or 1)
        co[e] = (co.get(e, 0) + c) % q
    return co
allok = a.get('A1', '')[3:] == '1 1' and a.get('A2', '').startswith('A2 0 of')
for q in QS:
    bad = [lm for lm, lc in zip(lms, lcs) if not any(polymod(lc, q).values())]
    jq = ',\n'.join(pstr(r, q) for r in TQ)
    code = ('ring r1 = %d, (%s,t), dp;\nideal J = %s;\nideal S = std(J);\nideal C = %s;\nprint("B1 " + string(size(reduce(C, S))) + " of " + string(ncols(C)));\n' % (q, ','.join(aff), jq, ',\n'.join(cls)) +
            'ring r2 = (%d, t), (%s), dp;\nideal J = %s;\nideal Gq = %s;\nideal G2 = std(Gq);\nideal L1 = lead(Gq); ideal L2 = lead(G2); attrib(L2, "isSB", 1); ideal L1s = std(L1);\n' % (q, ','.join(aff), jq, G) +
            'print("B2 " + string(size(reduce(L1, L2)) == 0) + " " + string(size(reduce(L2, L1s)) == 0) + " " + string(vdim(G2)));\nattrib(Gq, "isSB", 1);\nprint("B3 " + string(size(reduce(J, Gq))) + " of " + string(ncols(J)));\nquit;\n')
    t1 = time.time(); outp = singular(code, timeout=1500)
    b_ = {l.split()[0]: l[3:] for l in outp.split('\n') if l.startswith('B')}
    okq = (not bad) and b_.get('B1', '').startswith('0 of') and b_.get('B2', '').startswith('1 1') and b_.get('B3', '').startswith('0 of')
    allok = allok and okq
    print('(b) q = %d: (G1) cleared leading coefficients that vanish modulo q: %d of %d; (G2) in Singular: cleared elements of G not in J_1 mod q: %s; G mod q a Groebner basis over F_q(t) (both inclusions of leading ideals, vdim): %s; generators of J_1 mod q not reducing to 0 modulo G mod q: %s (%.0f s)%s' %
          (q, len(bad), len(lms), b_.get('B1', 'no answer'), b_.get('B2', 'no answer'), b_.get('B3', 'no answer'), time.time() - t1, '' if okq else '  ** ' + outp[-200:].replace('\n', ' | ')), flush=True)
    res = []
    for a_ in t0s:
        num, _, den = a_.partition('/'); t0 = int(num) * pow(int(den) if den else 1, -1, q) % q
        code = ('LIB "elim.lib"; LIB "primdec.lib";\nring r = %d, (%s,t), dp;\nideal J = %s;\nideal F0 = std(J + ideal(t - %d));\nideal R0 = std(radical(F0));\nideal Js = sat(J, ideal(t - %d))[1];\nideal F = std(Js + ideal(t - %d));\n'
                'print("C " + string(vdim(F0)) + " " + string(vdim(R0)) + " " + string(vdim(F)));\nquit;\n' % (q, ','.join(aff), ',\n'.join(pstr(r, q) for r in TQ), t0, t0, t0))
        o = singular(code, timeout=600); l = [x for x in o.split('\n') if x.startswith('C ')]
        if not l: res.append('%s: no answer' % a_); allok = False; continue
        f = l[0].split(); good = f[1] == f[2] == f[3]
        allok = allok and good
        res.append('%s: %s/%s/%s%s' % (a_, f[1], f[2], f[3], '' if good else ' **'))
    print('(c) q = %d, per t0: length of the fibre / number of points / length of the fibre of the saturation at t0 (all three equal = etale over the base at every boundary point over t0):\n      %s' % (q, ';  '.join(res)), flush=True)
print('ETALE %s: %s' % (name, '(T2) in family form HOLDS at every boundary point over the listed t0, at the primes %s (Lemma E, theorem.md Sec. 3)' % QS if allok else 'NOT established at the entries marked ** or failing above'))
