# Last updated 2026-11-25 09:38 by M86 (Claude Fable 5.2)
"""M86: Lemma S of theorem.md Sec. 3 by characteristic polynomials (second method; the first is work/sheet.py, which
eliminates in Singular and is slow for some functions).
Modulo P, chart B_s (a2, a3, sig, m; n = 0), over K = F_P(t):
  1. Singular: G = std of J_1(B_s) over K; Gw = std(G + (w*INV - 1)) (INV = a2 for utT, a3 for vtT); the monomial
     basis kb of AA = K[a2, a3, sig, m, w]/Gw (20 elements); the matrices of the multiplication by the five
     coordinates a2, a3, sig, m, w on AA in that basis (normal forms of x*kb[j]); entries printed as
     numerator/denominator in F_P[t]. (An earlier form took the matrix of each function f from Singular; it gave
     the same characteristic polynomials for utT and was too slow for vtT.)
  2. Python (python-flint, exact arithmetic in F_P[t]): M_f = the product of the coordinate matrices (they commute;
     M_w M_INV = 1 is checked) = N/d with d a common denominator; the characteristic
     polynomial of N by Faddeev-LeVerrier: det(Y - N) = sum c_k(t) Y^k; then chi_f(X) = det(X - M_f) = sum c_k d^(k-n) X^k.
     f is integral at every place over t0 iff every coefficient c_k/d^(n-k) is regular at t0 (it is checked that the
     order of c_k at t0 is at least (n - k) * the order of d). Then chi_f(X) at t0, factored.
  3. Singular, fibre over t0: the values of every f on the points of the fibre of B_s with INV != 0.
The roots of chi_f in an algebraic closure of K are the values of f at the Kbar-points of the family (with
multiplicities); the minimal polynomial of Lemma S divides chi_f and has the same roots, so (S1) for chi_f is (S1).
usage: sheet2.py P UNIT t0[,t0...] [timeout]      (UNIT = utT, vtT, rtT; rtT: INV = sig, T^2 = 1/sig, Up = a2/sig,
Vp = a3/sig^2, Q^2 = m^2/sig). The multiplication matrices are cached in scratch (they do not depend on t0)."""
import sys, time, os, re
sys.path.insert(0, 'swarm/M86/work')
from lib86 import spec, load_rows, res, sing, emit, mono
from chartlib import toric_setup, toric_transform
from flint import nmod_poly
P = int(sys.argv[1]); unit = sys.argv[2]; t0s = sys.argv[3].split(','); tmo = float(sys.argv[4]) if len(sys.argv) > 4 else 800
V, bd, A = toric_setup(spec('Bs')); assert V == ['a2', 'a3', 'sig', 'n', 'm'] and bd == ['n']
rows = toric_transform(load_rows(P), V, bd, A, 1, bd)        # the rows at n = 0
aff = ['a2', 'a3', 'sig', 'm']; ia = [V.index(x) for x in aff]
def rstr(r, tfix=None):
    d = {}
    for key, c in r.items():
        e = tuple(key[1 + i] for i in ia)
        if tfix is None: k2 = (key[0],) + e; v = c
        else: k2 = (0,) + e; v = c * pow(tfix, key[0], P)
        d[k2] = (d.get(k2, 0) + v) % P
    return '+'.join('%d%s' % (c, mono(['t'] + aff, k)) for k, c in d.items() if c) or '0'
if unit == 'utT':
    inv = 'a2'; F = [('T^2', 'w'), ('V', 'a3*w*w'), ('R', 'sig*w'), ('Q^2', 'm*m*w')]
elif unit == 'vtT':
    inv = 'a3'; F = [('T^4', 'w'), ('Up^2', 'a2*a2*w'), ('R^2', 'sig*sig*w'), ('Q^4', 'm*m*m*m*w'), ('Up*Q^2', 'a2*m*m*w')]
elif unit == 'rtT':
    inv = 'sig'; F = [('T^2', 'w'), ('Up', 'a2*w'), ('Vp', 'a3*w*w'), ('Q^2', 'm*m*w')]
else:
    raise SystemExit('UNIT = utT, vtT or rtT')
gens = ',\n'.join(rstr(r) for r in rows if r)
code = 'ring r0 = (%d, t), (a2, a3, sig, m), dp;\noption(redSB);\nideal J = %s;\nideal G = std(J);\n' % (P, gens) + emit('G', 'string(size(G)) + " " + string(dim(G)) + " " + string(vdim(G))')
code += ('ring r1 = (%d, t), (a2, a3, sig, m, w), dp;\noption(redSB);\nideal G = imap(r0, G);\nideal Gw = std(G + ideal(w*%s - 1));\nideal kb = kbase(Gw);\nint N = size(kb);\n' % (P, inv)
         + emit('N', 'N') + emit('Gw', 'string(dim(Gw)) + " " + string(vdim(Gw))') + 'int i; int j; ideal F; matrix C; string s; number c; poly f;\n')
COORD = ['a2', 'a3', 'sig', 'm', 'w']
for k, f in enumerate(COORD):
    code += ('f = %s;\nF = 0;\nfor (i = 1; i <= N; i++) { F[i] = reduce(f*kb[i], Gw); }\nC = coeffs(F, kb, a2*a3*sig*m*w);\ns = "";\n'
             'for (i = 1; i <= N; i++) { for (j = 1; j <= N; j++) { c = leadcoef(C[i, j]); s = s + string(numerator(c)) + "|" + string(denominator(c)) + ";"; } }\n' % f + emit('M%d' % k, 's'))
import json, hashlib
cache = 'swarm/M86/scratch/MULC_%s_%d.json' % (inv, P); key = hashlib.sha256(code.encode()).hexdigest()
if os.path.exists(cache) and json.load(open(cache)).get('key') == key:
    v = json.load(open(cache))['values']; note = 'cached (same Singular script)'
else:
    t1 = time.time(); r = sing(code, timeout=tmo, max_rss_gb=1.5)
    if not r.ok:
        print('== sheet2.py: p = %d, %s: Singular (multiplication matrices): no answer (%s): unfinished' % (P, unit, r.reason)); sys.exit(3)
    v = dict(r.values); json.dump({'key': key, 'values': v}, open(cache, 'w')); note = 'Singular %s, %.0f s' % (r.version, time.time() - t1)
n = int(v['N'])
print('== sheet2.py: p = %d, chart B_s over F_p(t), functions of the corner chart %s; multiplication matrices: %s' % (P, unit, note))
print('   J_1(B_s) over F_p(t): elements, dim, vdim = %s;  with the inverse w of %s: dim, vdim = %s; basis of %d monomials' % (v['G'], inv, v['Gw'], n), flush=True)
term = re.compile(r'^([+-]?\d*)\*?(t?)(?:\^(\d+))?$')
def ppoly(s):
    s = s.strip().replace(' ', '')
    if s.startswith('(') and s.endswith(')'): s = s[1:-1]
    co = {}
    for tm in s.replace('-', '+-').split('+'):
        if not tm: continue
        m_ = term.match(tm); assert m_, tm
        cs, tv, ex = m_.groups()
        cv = int(cs) if cs not in ('', '+', '-') else (-1 if cs == '-' else 1)
        e = int(ex) if ex else (1 if tv else 0)
        co[e] = (co.get(e, 0) + cv) % P
    L = [0] * (max(co) + 1 if co else 1)
    for e, cv in co.items(): L[e] = cv
    return nmod_poly(L, P)
one = nmod_poly([1], P); zero = nmod_poly([0], P)
def order_at(p, t0):
    """the order of p at t0 and the quotient"""
    lin = nmod_poly([(-t0) % P, 1], P); k = 0
    while not p.is_zero() and int(p(t0)) == 0:
        p = p // lin; k += 1
    return k, p
def pmat(k):
    """the multiplication matrix of the coordinate COORD[k] as (polynomial matrix, common denominator)"""
    ent = [e for e in v['M%d' % k].split(';') if e]; assert len(ent) == n * n
    num = [[None] * n for _ in range(n)]; den = [[None] * n for _ in range(n)]
    d = one
    for idx, e in enumerate(ent):
        nu, de = e.split('|'); i, j = divmod(idx, n)
        num[i][j] = ppoly(nu); den[i][j] = ppoly(de)
        g = d.gcd(den[i][j]); d = d * (den[i][j] // g)
    return [[num[i][j] * (d // den[i][j]) for j in range(n)] for i in range(n)], d
def mmul(A_, B_):
    return [[sum((A_[i][l] * B_[l][j] for l in range(n)), zero) for j in range(n)] for i in range(n)]
CM = {x: pmat(k) for k, x in enumerate(COORD)}
# the matrices commute and w is the inverse of INV: checked
Nw, dw = CM['w']; Ni, di = CM[inv]; Pr = mmul(Nw, Ni)
assert all((Pr[i][j] == (dw * di if i == j else zero)) for i in range(n) for j in range(n)), 'M_w is not the inverse of M_' + inv
CH = []
for k, (nm, f) in enumerate(F):
    t2 = time.time()
    fs_ = f.split('*'); Nm, d = CM[fs_[0]]
    for x in fs_[1:]:
        Nm = mmul(Nm, CM[x][0]); d = d * CM[x][1]
    g = d                                             # remove the common factor of d and the entries
    for row in Nm:
        for x in row:
            if not x.is_zero(): g = g.gcd(x)
    if g.degree() > 0:
        Nm = [[x // g for x in row] for row in Nm]; d = d // g
    degN = max(x.degree() for row in Nm for x in row)
    # Faddeev-LeVerrier: M_1 = I, c_(n-1) = -tr(N); M_k = N M_(k-1) + c_(n-k+1) I, c_(n-k) = -tr(N M_k)/k
    c = [None] * (n + 1); c[n] = one
    Mk = [[one if i == j else zero for j in range(n)] for i in range(n)]
    for kk in range(1, n + 1):
        NM = [[sum((Nm[i][l] * Mk[l][j] for l in range(n)), zero) for j in range(n)] for i in range(n)]
        tr = sum((NM[i][i] for i in range(n)), zero)
        c[n - kk] = tr * nmod_poly([(-pow(kk, -1, P)) % P], P)
        Mk = [[NM[i][j] + (c[n - kk] if i == j else zero) for j in range(n)] for i in range(n)]
    assert all(x.is_zero() for row in Mk for x in row), 'Cayley-Hamilton check failed'
    CH.append((d, c, degN))
    print('   %-7s = %-10s: N = d*M: degree of d %d, entries of degree <= %d; characteristic polynomial of N computed, Cayley-Hamilton holds  (%.0f s)' % (nm, f, d.degree(), degN, time.time() - t2), flush=True)
bad = False
for a in t0s:
  t0 = res(a, P)
  print('-- t0 = %s (%d)' % (a, t0))
  for k, (nm, f) in enumerate(F):
    d, c, degN = CH[k]
    ed, d1 = order_at(d, t0)
    ok = True; coef = []
    for kk in range(n + 1):
        ek, ck = order_at(c[kk], t0)
        if c[kk].is_zero(): coef.append(0); continue
        if ek < (n - kk) * ed: ok = False; break
        val = int(ck(t0))
        if ek > (n - kk) * ed: val = 0
        coef.append(val * pow(int(d1(t0)), -(n - kk), P) % P)
    head = '   %-7s: order of d at t0: %d; ' % (nm, ed)
    if not ok:
        print(head + 'chi has a coefficient with a pole at t0: NOT integral at some place over t0', flush=True); bad = True; continue
    chi0 = nmod_poly(coef, P)
    fac = chi0.factor()
    fs = ' * '.join('(%s)%s' % (str(g), '^%d' % e if e > 1 else '') for g, e in fac[1])
    print(head + 'every coefficient of chi is regular at t0: integral at every place over t0;  chi(X) at t0 = %s' % fs[:900], flush=True)
  gens0 = ',\n'.join(rstr(r, t0) for r in rows if r)
  code = ('ring r3 = %d, (a2, a3, sig, m, w, X), dp;\nideal J0 = %s;\nideal K0 = std(J0 + ideal(w*%s - 1, X));\n' % (P, gens0, inv) + emit('K0', 'string(dim(K0)) + " " + string(vdim(K0))')
          + 'ideal K00 = std(J0 + ideal(%s, w, X));\n' % inv + emit('K00', 'string(dim(K00)) + " " + string(vdim(K00))')
          + 'ideal Kall = std(J0 + ideal(w, X));\n' + emit('Kall', 'string(dim(Kall)) + " " + string(vdim(Kall))'))
  for i, (nm, f) in enumerate(F):
      code += 'ideal I%d = J0 + ideal(w*%s - 1, X - (%s));\nideal E%d = eliminate(I%d, a2*a3*sig*m*w);\n' % (i, inv, f, i, i) + emit('ord%d' % i, 'factorize(E%d[1])' % i)
  rf = sing(code, timeout=600, max_rss_gb=1.5)
  if not rf.ok:
      print('   fibre run: no answer (unfinished): %s' % rf.reason); bad = True
  else:
      vf = rf.values
      print('   fibre over t0: J_1(B_s)(t0): dim, vdim = %s; its points with %s != 0: dim, vdim = %s; with %s = 0: dim, vdim = %s (-1 0: none)' % (vf['Kall'], inv, vf['K0'], inv, vf['K00']))
      for i, (nm, f) in enumerate(F):
          print('      %-7s on the points of the fibre with %s != 0: minimal polynomial, factors then multiplicities: %s' % (nm, inv, vf['ord%d' % i].replace('\n', ' ')[:900]))
sys.exit(3 if bad else 0)
