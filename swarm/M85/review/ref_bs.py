# Last updated 2026-11-24 16:26 by the referee of M85 (Claude Opus 5.5)
"""Referee of M85: independent checks of Lemma E / E' for the unit Bs at given residues t0, and of "Bn is void off
the roots of e(t)", from the EXACT rows over Q[t] (swarm/M83/scratch/g6_N10_Q.json) with an own chart transform.
Singular 4.4.1, msolve 0.11 for the saturation only (the lane used msolve also for the block-order family).
 Bs, J_1 = I + n (n = 0 substituted), variables a2, a3, sig, m:
  QT   std over Q(t) (redSB): size, vdim, leading monomials;
  G1   every element of the Q(t)-basis, made monic, has coefficients in Z[t]_(q) (Gauss valuation at q: every
       coefficient has valuation >= that of the leading coefficient);
  G2   std over F_q(t) has the same leading monomials (direct; the lane used (G2a) + (G2b));
  FIB  at t0 mod q: vdim of the fibre, vdim of its radical, vdim at t0 of the saturation (J_1 mod q : (t - t0)^inf)
       (msolve -e 1 on J_1 + (z (t - t0) - 1); Singular's sat ran > 15 min) and whether the fibre ideal equals the
       saturation's fibre (Singular).
 Bn, J_1 + (mp): eliminant in t mod q (Singular eliminate), its degree and its value at t0; the fibre at t0.
usage: ref_bs.py q t0 [t0 ...]   (t0 as integers or a/b)"""
import sys, json, subprocess, time, re, os
from fractions import Fraction
q = int(sys.argv[1]); T0 = sys.argv[2:]
E = json.load(open('swarm/M83/scratch/g6_N10_Q.json'))
rows = []
for p_ in E['polys']:
    if p_['label'] == 'inv':
        continue
    d = {}
    for k, e, c in p_['terms']:
        key = (int(k), tuple(e[:5])); d[key] = d.get(key, 0) + Fraction(c)
    rows.append({a: v for a, v in d.items() if v})
def chart(spec):
    sp = dict(x.split('=', 1) for x in spec.split(';')); V = sp['vars'].split(','); bd = sp['bd'].split(',')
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
            if uu[V.index(bd[0])] >= 1:
                continue  # J_1: boundary variable set to 0
            out[(k, uu)] = c
        if out:
            gens.append(out)
    return V, bd[0], gens
def ps(r, V, mod=None, t0=None, with_t=True):
    ts = {}
    for (k, u), c in r.items():
        if mod:
            v = c.numerator * pow(c.denominator, -1, mod) % mod
            if t0 is not None:
                v = v * pow(t0, k, mod) % mod; k = 0
            mono = ''.join('*%s^%d' % (n, a) for n, a in zip(V, u) if a) + ('*t^%d' % k if k else '')
            ts[mono] = (ts.get(mono, 0) + v) % mod
        else:
            mono = ''.join('*%s^%d' % (n, a) for n, a in zip(V, u) if a) + ('*t^%d' % k if k else '')
            ts[mono] = ts.get(mono, 0) + c
    s = '+'.join(('%d' % v if mod else '(%s)' % v) + m for m, v in ts.items() if v)
    return s or '0'
def sing(code, tmo=900):
    r = subprocess.run('ulimit -v 2800000; Singular -q', shell=True, input=code, capture_output=True, text=True, timeout=tmo)
    return r.stdout + r.stderr[-400:]
def res(a):
    n, _, d = a.partition('/'); return int(n) * pow(int(d) if d else 1, -1, q) % q
# ---------------- Bs
V, b, gens = chart('vars=a2,a3,sig,n,m;bd=n;a2v=a2;a3v=a3;s1v=n^-1;nr2=sig*n;nr3=m*n^-1')
aff = [v for v in V if v != b]
J0 = ',\n'.join(ps(r, V) for r in gens)
t1 = time.time()
code = ('ring r = (0,t), (%s), dp;\noption(redSB);\nideal J = %s;\nideal G = std(J);\nprint("QT " + string(size(G)) + " " + string(vdim(G)));\nprint("LM " + string(lead(G)));\n'
        'int i; poly f; for (i = 1; i <= size(G); i++) { f = G[i]; while (f != 0) { print("TERM " + string(i) + " " + string(leadmonom(f)) + " :: " + string(leadcoef(f))); f = f - lead(f); } }\n'
        'ring rq = (%d,t), (%s), dp;\noption(redSB);\nideal J = %s;\nideal G = std(J);\nprint("QP " + string(size(G)) + " " + string(vdim(G)));\nprint("LP " + string(lead(G)));\nquit;\n'
        % (','.join(aff), J0, q, ','.join(aff), ',\n'.join(ps(r, V, mod=q) for r in gens)))
o = sing(code, 1200)
qt = [l for l in o.split('\n') if l.startswith('QT')]; qp = [l for l in o.split('\n') if l.startswith('QP')]
lm0 = [l[3:] for l in o.split('\n') if l.startswith('LM ')]; lmp = [l[3:] for l in o.split('\n') if l.startswith('LP ')]
def lmset(s):
    # leading monomials print with their coefficients over Q(t); keep the monomial part only
    out = set()
    for term in s[0].split(',') if s else []:
        out.add('*'.join(x for x in term.split('*') if re.fullmatch(r'(a2|a3|sig|m)(\^\d+)?', x)))
    return out
L0, LP = lmset(lm0), lmset(lmp)
print('Bs over Q(t) (%.0f s): %s; over F_%d(t): %s; leading monomials equal (G2): %s (%d monomials)' % (time.time() - t1, qt, q, qp, L0 == LP and len(L0) > 0, len(L0)), flush=True)
# (G1): Gauss valuation at q
import sympy
tt = sympy.Symbol('t')
def gv(expr):
    num, den = sympy.fraction(sympy.together(sympy.sympify(expr)))
    def pv(pexpr):
        P = sympy.Poly(pexpr, tt)
        cs = [sympy.Rational(c) for c in P.all_coeffs() if c != 0]
        def vq(x):
            n, d = x.p, x.q; v = 0
            while n % q == 0: n //= q; v += 1
            while d % q == 0: d //= q; v -= 1
            return v
        return min(vq(c) for c in cs)
    return pv(num) - pv(den)
terms = {}
for l in o.split('\n'):
    if l.startswith('TERM '):
        head, _, coef = l.partition(' :: '); i = int(head.split()[1]); terms.setdefault(i, []).append(coef.strip())
bad = 0
for i, cs in terms.items():
    v = [gv(c) for c in cs]
    if min(v) < v[0]: bad += 1
print('Bs (G1) at q = %d: elements of the Q(t)-basis whose monic form is not q-integral: %d of %d' % (q, bad, len(terms)), flush=True)
# fibres at t0: the saturation (J_1 mod q : (t - t0)^inf) by msolve (elimination of z from J_1 + (z (t - t0) - 1),
# -e 1; Singular's sat with t a variable ran > 15 min at t0 = 3 and was stopped); fibre, radical, comparison in Singular
sys.path.insert(0, '.')
from qslib import msolve
import os, tempfile
scr = os.environ.get('REF_SCR', tempfile.mkdtemp())
order2 = ['z'] + aff + ['t']
def dq(r):
    d = {}
    for (k, u), c in r.items():
        v = c.numerator * pow(c.denominator, -1, q) % q
        if not v: continue
        e = (0,) + tuple(x for x, n in zip(u, V) if n != b) + (k,)
        d[e] = (d.get(e, 0) + v) % q
    return {e: v for e, v in d.items() if v}
for a in T0:
    t0 = res(a); t1 = time.time()
    polys = [dq(r) for r in gens]
    n2 = len(order2)
    polys.append({tuple([1] + [0] * (n2 - 2) + [1]): 1, tuple([1] + [0] * (n2 - 1)): (-t0) % q, (0,) * n2: q - 1})
    path = os.path.join(scr, 'refbs_%d_%d.ms' % (q, t0))
    msolve.write_input(path, polys, q, order2)
    run = msolve.run_msolve(path, timeout=900, mode='g2', threads=2, elim=1)
    if not run.answer.ok:
        print('Bs at t0 = %s mod %d: msolve no answer (%s)' % (a, q, run.answer.reason)); continue
    sat = [g.replace(' ', '') for g in run.answer.basis if 'z' not in g]
    code = ('LIB "primdec.lib";\nring r = %d, (%s), dp;\nideal F0 = std(ideal(%s));\nideal R0 = std(radical(F0));\n'
            'ring r2 = %d, (%s, t), dp;\nideal Sa = %s;\nideal Sf = std(subst(Sa, t, %d));\nsetring r;\nideal Sf = std(imap(r2, Sf));\n'
            'print("FIB " + string(vdim(F0)) + " " + string(vdim(R0)) + " " + string(vdim(Sf)) + " " + string(size(reduce(F0, Sf)) == 0 && size(reduce(Sf, F0)) == 0));\nquit;\n'
            % (q, ','.join(aff), ',\n'.join(ps(r, V, mod=q, t0=t0) for r in gens), q, ','.join(aff), ',\n'.join(sat), t0))
    o = sing(code, 900)
    l = [x for x in o.split('\n') if x.startswith('FIB')]
    print('Bs at t0 = %s (%d) mod %d (%.0f s; saturation: msolve -e 1, %d elements): fibre length / points / length of the saturation\'s fibre / fibre ideal = saturation\'s fibre: %s' %
          (a, t0, q, time.time() - t1, len(sat), l[0][4:] if l else 'no answer ' + o[-300:].replace('\n', ' | ')), flush=True)
# ---------------- Bn
V, b, gens = chart('vars=a2,a3,sig,n,mp;bd=n;a2v=a2;a3v=a3;nr3=n^-1;nr2=sig*n;s1v=mp*n^-1')
aff = [v for v in V if v != b]
t1 = time.time()
code = ('ring r = %d, (%s, t), dp;\nideal J = %s, mp;\nideal E = eliminate(J, a2*a3*sig*mp);\nprint("ELIM " + string(size(E)));\nprint("E " + string(E));\nquit;\n'
        % (q, ','.join(aff), ',\n'.join(ps(r, V, mod=q) for r in gens)))
o = sing(code, 900)
el = [x for x in o.split('\n') if x.startswith('E ')]
if el:
    e = el[0][2:]
    code2 = 'ring r = %d, t, dp;\npoly e = %s;\nprint("DEG " + string(deg(e)));\nprint("FAC " + string(factorize(e, 2)));\n' % (q, e)
    for a in T0:
        code2 += 'print("AT %s " + string(subst(e, t, %d)));\n' % (a, res(a))
    o2 = sing(code2 + 'quit;\n', 300)
    print('Bn mod %d (%.0f s): eliminant of J_1(B_n) + (mp) in t: %s' % (q, time.time() - t1, ' | '.join(x for x in o2.split('\n') if x[:3] in ('DEG', 'FAC', 'AT '))), flush=True)
else:
    print('Bn mod %d: no eliminant: %s' % (q, o[-300:]))
for a in T0:
    t0 = res(a)
    code = 'ring r = %d, (%s), dp;\nideal F = std(ideal(%s, mp));\nprint("BNF " + string(dim(F)) + " " + string(vdim(F)));\nquit;\n' % (q, ','.join(aff), ',\n'.join(ps(r, V, mod=q, t0=t0) for r in gens))
    o = sing(code, 300); l = [x for x in o.split('\n') if x.startswith('BNF')]
    print('Bn at t0 = %s mod %d: J_1(B_n)(t0) + (mp): dim, vdim = %s (dim -1: unit ideal, no point)' % (a, q, l[0][4:] if l else o[-200:]), flush=True)
