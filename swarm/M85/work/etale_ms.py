# Last updated 2026-11-24 13:51 by M85 (Claude Fable 5.2)
"""M85: the checks of work/etale_unit.py (Lemma E, Lemma E'; theorem.md Sec. 3) with msolve for the two Groebner
bases modulo q that Singular computes slowly:
 (b) (G1) every element of G (Singular std over Q(t), file SCRATCH/QT_<NAME>.txt; coefficients in Z[t]), divided by
         its content over Z[t], has a leading coefficient that is not 0 modulo q: divided by it, the element has
         coefficients in the local ring of Z_(q)[t] at (q);
     (G2a) every leading monomial of G is divisible by the leading x-monomial of an element of J_1 mod q (taken from
           msolve's block-order basis x >> t with t a variable): LM(J_1 F_q(t)[x]) contains <LM(G)>, so the generic
           fibre modulo q has at most as many points as G has standard monomials (vdim);
     (G2b) at one t0 the checks (c) give that many simple points on sheets: at least that many points in the generic
           fibre modulo q. Together: J_1 F_q(t)[x] has the leading ideal <LM(G)>.
 (c) per t0: the fibre of J_1 mod q at t0: length and number of points (Singular); the saturation
     (J_1 mod q : (t - t0)^infinity) = elimination of z from J_1 + (z (t - t0) - 1) (msolve -e 1), its fibre at t0:
     length (Singular). All three equal: every boundary point over t0 is simple and lies on a sheet.
usage: etale_ms.py ROWS_Q.json SYS_modq.json Q0 NAME SPEC SCRATCH QS(,) t0 [t0 ...]"""
import sys, json, os, time, re
from fractions import Fraction
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform, singular
from qslib import msolve
rowfile, sysfile, q0, name, spec, scr = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
QS = [int(x) for x in sys.argv[7].split(',')]; t0s = sys.argv[8:]
V, bd, A = toric_setup(spec); aff = [v for v in V if v not in bd]; ai = [V.index(v) for v in aff]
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
def dmod(r, q, order):
    """row over Q -> dict {exponents in order: coefficient mod q}; order = aff + ['t'] (+ leading extra variables)"""
    off = len(order) - len(aff) - 1; d = {}
    for key, c in r.items():
        v = int(c.numerator) * pow(int(c.denominator), -1, q) % q
        if v:
            e = [0] * len(order)
            for j, i_ in enumerate(ai): e[off + j] = key[1 + i_]
            e[-1] = key[0]; d[tuple(e)] = v
    return d
G = open(os.path.join(scr, 'QT_%s.txt' % name)).read().strip()
# Singular: recheck that G is a Groebner basis over Q(t) and contains the generators of J_1
code = ('ring r = (0, t), (%s), dp;\nideal J = %s;\nideal G = %s;\nideal G2 = std(G);\nideal L1 = lead(G); ideal L2 = lead(G2); attrib(L2, "isSB", 1); ideal L1s = std(L1);\n'
        'print("A1 " + string(size(reduce(L1, L2)) == 0) + " " + string(size(reduce(L2, L1s)) == 0));\nattrib(G, "isSB", 1);\nprint("A2 " + string(size(reduce(J, G))) + " of " + string(ncols(J)));\n'
        'print("A3 " + string(vdim(G2)));\nquit;\n' % (','.join(aff), ',\n'.join(qstr(r) for r in TQ), G))
t1 = time.time(); out = singular(code, timeout=1200)
a = {l.split()[0]: l[3:] for l in out.split('\n') if l.startswith('A')}
vd = int(a.get('A3', '-1'))
# the elements of G as Singular prints them: sums of (polynomial in t with integer coefficients) * monomial
from flint import fmpz_poly
def tpoly(s):
    s = s.strip().replace(' ', '')
    if s.startswith('(') and s.endswith(')'): s = s[1:-1]
    s = s.replace('-', '+-'); tot = {}
    for term in [x for x in s.split('+') if x]:
        m = re.fullmatch(r'(-?\d*)\*?(t(\^(\d+))?)?', term); assert m, term
        c = m.group(1); c = -1 if c == '-' else (1 if c == '' else int(c)); e = 0 if m.group(2) is None else int(m.group(4) or 1)
        tot[e] = tot.get(e, 0) + c
    return fmpz_poly([tot.get(e, 0) for e in range(max(tot) + 1)])
def parse_el(e):
    e = e.replace(' ', '').replace('\n', ''); terms = []; i = 0; n = len(e)
    while i < n:
        k = i; depth = 0
        while k < n:
            ch = e[k]
            if ch == '(': depth += 1
            elif ch == ')': depth -= 1
            elif ch in '+-' and depth == 0 and k > i: break
            k += 1
        term = e[i:k]; i = k; sign = 1
        if term[0] in '+-': sign = -1 if term[0] == '-' else 1; term = term[1:]
        fs = []; dd = 0; cur = ''
        for ch in term:
            if ch == '(': dd += 1
            if ch == ')': dd -= 1
            if ch == '*' and dd == 0: fs.append(cur); cur = ''
            else: cur += ch
        fs.append(cur); ex = [0] * len(aff); co = fmpz_poly([sign])
        for f in fs:
            nm, _, pw = f.partition('^')
            if nm in aff: ex[aff.index(nm)] += int(pw) if pw else 1
            else: co = co * tpoly(f)
        terms.append((tuple(ex), co))
    return terms
EL = [parse_el(e) for e in G.split(',')]
nel = len(EL); nterm = sum(len(v) for v in EL)
def dkey(ex): return (sum(ex), tuple(-x for x in reversed(ex)))
print('unit %s (boundary %s = 0; variables %s): G = Singular std over Q(t) of J_1 (exact rows), %d elements, %d terms (coefficients in Z[t], largest degree %d), vdim %d; rechecked (%.0f s): Groebner basis %s; generators of J_1 not reducing to 0: %s' %
      (name, bd[0], ','.join(aff), nel, nterm, max(c.degree() for el in EL for _, c in el), vd, time.time() - t1, a.get('A1', '?'), a.get('A2', '?')), flush=True)
allok = a.get('A1', '') == '1 1' and a.get('A2', '').startswith('0 of') and nel > 0
for q in QS:
    # (G1): the element divided by its leading coefficient has coefficients in A_(q) iff, after removing the content
    # over Z[t], the leading coefficient is not 0 modulo q
    bad = 0; cls = []
    for el in EL:
        cont = fmpz_poly([0])
        for _, c in el: cont = cont.gcd(c)
        lead = max(el, key=lambda x: dkey(x[0]))[1]
        lp = lead // cont
        if all(int(c) % q == 0 for c in lp.coeffs()): bad += 1
        parts = []
        for ex, c in el:
            cs = '+'.join('%d*t^%d' % (int(x) % q, e) for e, x in enumerate(c.coeffs()) if int(x) % q)
            if cs: parts.append('(%s)%s' % (cs, ''.join('*%s^%d' % (v, x) for v, x in zip(aff, ex) if x)))
        cls.append('+'.join(parts))
    order = aff + ['t']
    path = os.path.join(scr, 'etale_%s_%d.ms' % (name, q))
    # (G2a): every leading monomial of G is divisible by the leading x-monomial of an element of J_1 mod q: the
    # elements of msolve's block-order basis (x >> t) with t a variable (pickle of tfam.py / ffam.py block)
    pk = None
    for d_ in os.environ.get('M85_PKL_DIRS', 'swarm/M85/scratch,swarm/M83/scratch').split(','):
        c_ = os.path.join(d_, 'tfam_g6_%d_%s_k1.pkl' % (q, name))
        if os.path.exists(c_): pk = c_; break
    if pk is None:
        print('(b) q = %d: no block-order family pickle tfam_g6_%d_%s_k1.pkl: unfinished' % (q, q, name)); allok = False; continue
    import pickle
    dpk = pickle.load(open(pk, 'rb')); po = dpk['order']; nvp = len(po)
    def pkey(ee): return (sum(ee), tuple(-x for x in reversed(ee)))
    tops = set()
    for g in dpk['basis']:
        pp = msolve.parse_polynomial(g, po)
        top = max(set(e[:nvp - 1] for e in pp), key=pkey)
        if all(top[j] == 0 for j, v in enumerate(po[:nvp - 1]) if v not in aff):
            tops.add(tuple(top[po.index(v)] for v in aff))
    lmG = [max(el, key=lambda x: dkey(x[0]))[0] for el in EL]
    nodiv = [m for m in lmG if not any(all(x <= y for x, y in zip(tp, m)) for tp in tops)]
    okb = bad == 0 and not nodiv
    print('(b) q = %d: (G1) elements of G whose primitive leading coefficient vanishes modulo q: %d of %d; (G2a) leading monomials of G not divisible by the leading x-monomial of an element of the block-order basis of J_1 mod q (%s, %d elements): %d of %d' %
          (q, bad, nel, pk, len(dpk['basis']), len(nodiv), nel), flush=True)
    # the residues where a leading coefficient of G vanishes modulo q (there M83's Lemma G' over Q(t) does not apply
    # and Lemma E is needed): F_q-rational roots are added to the list of t0; factors of higher degree are reported
    from flint import nmod_poly
    roots, nonlin = set(), set()
    for el in EL:
        cont = fmpz_poly([0])
        for _, c in el: cont = cont.gcd(c)
        lp = max(el, key=lambda x: dkey(x[0]))[1] // cont
        f = nmod_poly([int(x) % q for x in lp.coeffs()], q)
        if f.degree() > 0:
            for g_, mlt in f.factor()[1]:
                cf = [int(x) for x in g_.coeffs()]
                if len(cf) == 2: roots.add((-cf[0] * pow(cf[1], -1, q)) % q)
                else: nonlin.add(tuple(cf))
    roots -= {0, (-3 * pow(4, -1, q)) % q}
    given = {}
    for a_ in t0s:
        num, _, den = a_.partition('/'); given[int(num) * pow(int(den) if den else 1, -1, q) % q] = a_
    extra = sorted(r for r in roots if r not in given)
    print('    leading coefficients of G modulo q (guards 0, -3/4 apart): %d roots in F_q (%d of them among the given t0; the others are added below under their residues), irreducible factors of degree %s (their roots, of residue degree > 1, are NOT tested here)' %
          (len(roots), len(roots) - len(extra), sorted(len(c) - 1 for c in nonlin)), flush=True)
    res = []; full = False; okc = True
    for a_ in list(t0s) + [str(r) for r in extra]:
        num, _, den = a_.partition('/'); t0 = int(num) * pow(int(den) if den else 1, -1, q) % q
        order2 = ['z'] + aff + ['t']; n2 = len(order2)
        polys = [dmod(r, q, order2) for r in TQ]
        zt = {tuple([1] + [0] * (n2 - 2) + [1]): 1, tuple([1] + [0] * (n2 - 1)): (-t0) % q, (0,) * n2: q - 1}
        polys.append(zt)
        msolve.write_input(path, polys, q, order2)
        run2 = msolve.run_msolve(path, timeout=900, mode='g2', threads=3, elim=1)
        if not run2.answer.ok:
            res.append('%s: msolve NO ANSWER' % a_); okc = False; continue
        sat = [g.replace(' ', '') for g in run2.answer.basis if 'z' not in g]
        def fib(d):
            o = {}
            for e, c in d.items(): o[e[:-1]] = (o.get(e[:-1], 0) + c * pow(t0, e[-1], q)) % q
            return '+'.join('%d%s' % (c, ''.join('*%s^%d' % (n, x) for n, x in zip(aff, e) if x)) for e, c in o.items() if c) or '0'
        code = ('LIB "primdec.lib";\nring r = %d, (%s), dp;\nideal F0 = %s;\nF0 = std(F0);\nideal R0 = std(radical(F0));\nring r2 = %d, (%s), dp;\nideal Sa = %s;\nSa = subst(Sa, t, %d);\nideal F = std(Sa);\nsetring r;\n'
                'ideal F = imap(r2, F);\nF = std(F);\nprint("C " + string(vdim(F0)) + " " + string(vdim(R0)) + " " + string(vdim(F)) + " " + string(size(reduce(F0, F))));\nquit;\n'
                % (q, ','.join(aff), ',\n'.join(fib(dmod(r, q, order)) for r in TQ), q, ','.join(order), ',\n'.join(sat), t0))
        o = singular(code, timeout=600); l = [x for x in o.split('\n') if x.startswith('C ')]
        if not l: res.append('%s: no answer' % a_); okc = False; continue
        f = l[0].split(); good = f[1] == f[2] == f[3]
        okc = okc and good; full = full or (good and int(f[1]) == vd)
        res.append('%s: %s/%s/%s%s' % (a_, f[1], f[2], f[3], '' if good else ' **'))
    okq = okb and okc and full
    allok = allok and okq
    print('(c) q = %d, per t0: length of the fibre / number of points / length of the fibre of the saturation (J_1 mod q : (t - t0)^infinity) at t0:\n      %s\n    (G2b) a t0 with %d simple points on sheets: %s' % (q, ';  '.join(res), vd, full), flush=True)
    for f_ in (path, path + '.out'):
        try: os.remove(f_)
        except OSError: pass
print('ETALE %s: %s' % (name, '(T2) in family form HOLDS at every boundary point over the listed t0 and over every F_q-rational root of the leading coefficients of G, at the primes %s (Lemma E, E\'; theorem.md Sec. 3); at the other t0 that are not roots of the higher-degree factors, M83\'s Lemma G\' applies with G' % QS if allok else 'NOT established: see the entries marked ** or the failing lines above'))
