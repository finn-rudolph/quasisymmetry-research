"""Referee's own check of critical_axis_obstruction.md (second divided syzygy at the axial crossings g=d, g=-c).

Rows: own engine (own_rows.py; raw C3.txt and res_L45.json only) for H30,W30,W31,H40,H41,H42 through t^2.
Only the lane's stored six-entry vector v (critical_axis_vector.txt) is taken as data; its properties are checked here.
1. d=rc, Z=z/c, x=Xc.  P_i = p_i/c^{w_i} must be c-free; Q_i = q_i/c^{w_i+2} is split into components Q_k by
   (power of c, monomial in profiles and b); H_i = h_i/c^{w_i+4}.
2. P v = 0 (sympy).  For every component: B_k = lift (own Singular call), and Q_k v = P B_k checked by multiplication.
3. At each crossing: S = H v - (sum_k a_k Q_k).(sum_k a_k B_k), a_k = c^e_k * monomial_k (all at the residue point);
   print the c^0 coefficient by profile monomial and the integer equations from powers of r.
"""
import sys
import time
from pathlib import Path
import sympy as sp
from qslib import singular
import own_sing
from own_common import rows, c, d, x, U, V, Z, b, P

T0 = time.time()
r, z, X = sp.symbols('r z X')
names = ['H30', 'W30', 'W31', 'H40', 'H41', 'H42']
R = rows(names)
print('own rows', round(time.time() - T0, 1), 's', flush=True)
PS = [P[k] for k in sorted(P)] + [b]
SUB = {d: r * c, Z: z / c, x: X * c}


def cparts(e):
    out = {}
    for tm in sp.Add.make_args(sp.expand(e)):
        co, ex = tm.as_coeff_exponent(c)
        assert not co.has(c), tm
        out[int(ex)] = out.get(int(ex), 0) + co
    return {k: sp.expand(v) for k, v in out.items() if sp.expand(v) != 0}


def split(e):
    """{(cpow, monomial in PS): coefficient in Q(r)[U,V,z,X]}"""
    out = {}
    for k, co in cparts(e).items():
        pl = sp.Poly(co, *PS)
        for mon, cf in pl.terms():
            key = (k, sp.Mul(*[s**n for s, n in zip(PS, mon)]))
            out[key] = sp.expand(out.get(key, 0) + cf.as_expr())
    return out


Pv, W, Qs, Hs = [], [], [], []
for nm in names:
    p, q, h = (sp.expand(f.subs(SUB, simultaneous=True)) for f in R[nm])
    pp = split(p)
    assert len(pp) == 1, (nm, list(pp))
    (k, mono), = pp
    assert mono == 1, (nm, mono)
    W.append(k)
    Pv.append(pp[(k, mono)])
    Qs.append({(e - k - 2, m): v for (e, m), v in split(q).items()})
    Hs.append(sp.expand(h / c**(k + 4)))
print('weights', dict(zip(names, W)), flush=True)
keys = sorted({kk for qd in Qs for kk in qd}, key=str)
print('first-layer components (c-power, monomial):', keys, flush=True)

# lane's stored vector (data)
lines = Path(__import__('os').environ.get('REPO', '.') + '/swarm/X78/critical_axis_vector.txt').read_text().splitlines()
assert lines[0] == "Rows ['H30', 'W30', 'W31', 'H40', 'H41', 'H42']"
v = [None] * 6
for ln in lines[1:]:
    _, i, j, eq = ln.split(' ', 3)
    assert j == '1'
    v[int(i) - 1] = sp.sympify(eq.replace('^', '**'), locals={'r': r, 'U': U, 'V': V, 'z': z})
assert all(e is not None for e in v)
Pdotv = sp.expand(sum(a * bb for a, bb in zip(Pv, v)))
print('P v = 0 (sympy):', Pdotv == 0, flush=True)
assert Pdotv == 0


def sing(e):
    return own_sing.sing(e, (U, V, z, X))


body = 'ring B=(0,r),(U,V,z,X),dp; short=0;\n'
body += 'ideal P=' + ','.join(sing(f) for f in Pv) + ';\n'
body += 'matrix v[6][1];\n' + ''.join(f'v[{i+1},1]={sing(e)};\n' for i, e in enumerate(v))
body += singular.emit('Pv', 'size(ideal(matrix(P)*v))') + '\n'
for n, kk in enumerate(keys):
    Fk = sum(Qs[i].get(kk, 0) * v[i] for i in range(6))
    body += f'ideal F{n}={sing(Fk)}; matrix T{n}=lift(P,F{n});\n'
    body += singular.emit(f'chk{n}', f'size(ideal(matrix(P)*T{n}-matrix(F{n})))') + '\n'
    body += singular.emit(f'F{n}zero', f'size(F{n})') + '\n'
pts = {'axial': ['(1+r)/(8*r)', '0', '(1+r)/(64*r^2)', '-6*r'], 'reflected': ['0', '(1+r)/8', '0', '-6']}
# (these literals are safe: '1/8'-type digit/digit is a rational literal; no '^n/m')
for lab, co in pts.items():
    body += f'ring C{lab}=(0,r),(y),dp; short=0; map ev=B,' + ','.join(co) + '; int i;\n'
    for n in range(len(keys)):
        body += f'matrix E{n}=ev(T{n}); for(i=1;i<=6;i++){{print("TV {lab} {n} "+string(i)+" "+string(E{n}[i,1]));}}\n'
out = singular.run(body, timeout=600, max_rss_gb=1.5)
print(out.summary(), flush=True)
if not out.ok:
    print(out.error_lines[:10], out.reason)
    raise SystemExit(3)
vals = out.values
print('Singular checks', vals, flush=True)
assert vals['Pv'] == '0' and all(vals[f'chk{n}'] == '0' for n in range(len(keys)))
TV = {}
for ln in out.output.splitlines():
    if ln.startswith('TV '):
        _, lab, n, i, s = ln.split(' ', 4)
        TV[lab, int(n), int(i) - 1] = sp.sympify(s.replace('^', '**'), locals={'r': r})

res = {'axial': {U: (1 + r) / (8 * r), V: 0, z: (1 + r) / (64 * r**2), X: -6 * r},
       'reflected': {U: 0, V: (1 + r) / 8, z: 0, X: -6}}
for lab, pt in res.items():
    vp = [sp.cancel(e.subs(pt, simultaneous=True)) for e in v]
    print(lab, 'v at residue nonzero entries', sum(1 for e in vp if e != 0), flush=True)
    S = 0
    for i in range(6):
        S += sp.expand(Hs[i].subs(pt, simultaneous=True)) * vp[i]
        Qa = sum(c**kk[0] * kk[1] * sp.cancel(Qs[i].get(kk, 0).subs(pt, simultaneous=True)) for kk in keys)
        Ba = sum(c**kk[0] * kk[1] * TV[lab, n, i] for n, kk in enumerate(keys))
        S -= sp.expand(Qa * Ba)
    parts = cparts(sp.expand(S))
    print(lab, 'c-powers present in S:', sorted(parts), flush=True)
    s0 = sp.expand(parts.get(0, 0))
    pl = sp.Poly(s0, *PS)
    comp = {sp.Mul(*[s**n for s, n in zip(PS, mon)]): sp.factor(sp.cancel(cf.as_expr())) for mon, cf in pl.terms()}
    for m, cf in comp.items():
        print(f'  {lab} c^0 coefficient of {m}: {cf}', flush=True)
    # equations: write c^0 = sum_m cf_m * m; clear denominators; powers of r
    num = sp.cancel(s0)
    nn, dd = sp.fraction(sp.together(num))
    polyr = sp.Poly(sp.expand(nn), r)
    gens_ = sorted(comp, key=str)
    eqs = []
    for (k,), cf in sorted(polyr.terms()):
        eqs.append(sp.factor(cf))
    print(f'  {lab} denominator {sp.factor(dd)}; equations by powers of r (after clearing):', flush=True)
    for e in eqs:
        print('    ', e, flush=True)
    # linear algebra over Q in the profile monomials
    mons = sorted({mm for e in eqs for mm in sp.Poly(sp.expand(e), *PS).monoms()})
    M = sp.Matrix([[sp.Poly(sp.expand(e), *PS).coeff_monomial(mm) for mm in mons] for e in eqs])
    print(f'  {lab} monomials {[sp.Mul(*[s**n for s, n in zip(PS, mm)]) for mm in mons]} coefficient-matrix rank {M.rank()}',
          flush=True)
    # is 1 in the Q-span? (consistency of the linear system in the monomials, with 1 the constant)
    one = [i for i, mm in enumerate(mons) if sum(mm) == 0]
    if one:
        j = one[0]
        Mh = M[:, [i for i in range(len(mons)) if i != j]]
        print(f'  {lab} rank without constant column {Mh.rank()}  -> inconsistent (no profile solves it): {Mh.rank() < M.rank()}',
              flush=True)
print('time', round(time.time() - T0, 1), 's')
