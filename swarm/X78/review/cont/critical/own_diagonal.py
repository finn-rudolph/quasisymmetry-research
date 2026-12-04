"""Referee's own check of the diagonal syzygy (critical_continuation.md lines 22-33) and of the first
axial syzygy defects (critical_axis_first.md), from own rows.

1. p_i(c, rc, U, V, z/c) = c^{w_i} pbar_i(r,U,V,z): weights.
2. Criterion: u is the value at the point P of a polynomial syzygy of (pbar_i) over Q(r)[U,V,z]
   iff sum u_i pbar_i lies in m_P * I.  Checked by Singular reduce against std(m_P * I).
3. Pairing sum u_i c^{-w_i} q_i at the residue point (sympy).
4. Axial crossings: all evaluated syzygy generators (Singular syz) paired with the first layer.
"""
import sys
import time
import sympy as sp
from qslib import singular
import own_sing
from own_common import rows, c, d, x, U, V, Z, b, P

T0 = time.time()
r, z, g = sp.symbols('r z g')
names = ['H30', 'H31', 'H32', 'H33', 'W30', 'W31', 'H40', 'H41', 'H42', 'H43', 'H44']
R = rows(names)
pbar, w = [], []
for nm in names:
    p = sp.expand(R[nm][0].subs({d: r * c, Z: z / c}, simultaneous=True))
    if p == 0:
        pbar.append(sp.Integer(0)); w.append(None); continue
    terms = sp.Add.make_args(p)
    pw = set()
    for tm in terms:
        e = sp.powsimp(tm).as_powers_dict().get(c, 0)
        pw.add(e)
    assert len(pw) == 1, (nm, pw)
    k = pw.pop()
    w.append(int(k))
    pbar.append(sp.expand(p / c**k))
print('weights', dict(zip(names, w)), flush=True)


def sing(e):
    # own_sing: sympy's 'z**2/4' would become Singular 'z^2/4' = z^(2/4) (error) and '(1)/(8)' is int division
    return own_sing.sing(e, (U, V, z))


def check_point(label, pt, u=None):
    body = 'ring B=(0,r),(U,V,z),dp; short=0; option(redSB);\n'
    body += 'ideal I=' + ','.join(sing(f) for f in pbar) + ';\n'
    body += 'ideal M=' + ','.join(sing(sp.Symbol(k) - v) for k, v in zip(('U', 'V', 'z'), pt)) + ';\n'
    body += 'ideal Pt=subst(subst(subst(I,U,' + sing(pt[0]) + '),V,' + sing(pt[1]) + '),z,' + sing(pt[2]) + ');\n'
    body += singular.emit('ptzero', 'size(Pt)') + '\n'
    if u is not None:
        body += 'ideal MI=std(M*I); poly s=' + '+'.join(f'({sing(a)})*({sing(f)})' for a, f in zip(u, pbar) if a != 0) + ';\n'
        body += singular.emit('nf', 'size(reduce(s,MI))') + '\n'
        body += singular.emit('nfI', 'size(reduce(s,std(I)))') + '\n'
    body += 'module S=syz(I); matrix T=matrix(S); matrix ck=matrix(I)*T;' + singular.emit('syzck', 'size(ideal(ck))') + '\n'
    body += 'ring C=(0,r),(y),dp; short=0; map ep=B,' + ','.join(sing(v) for v in pt) + '; matrix K=ep(T);\n'
    body += 'int i,j; for(i=1;i<=nrows(K);i++){for(j=1;j<=ncols(K);j++){if(K[i,j]!=0){print("VAL "+string(i)+" "+string(j)+" "+string(K[i,j]));}}}\n'
    body += singular.emit('nc', 'ncols(K)') + '\n'
    out = singular.run(body, timeout=300, max_rss_gb=1)
    print(label, out.summary(), dict(out.raw_values), flush=True)
    if not out.ok:
        print(out.error_lines[:8])
        open('own_diag_fail.sing', 'w').write(body)
        raise SystemExit(3)
    assert out.values['ptzero'] == '0' and out.values['syzck'] == '0'
    nc = int(out.values['nc'])
    mat = sp.zeros(nc, len(names))
    for ln in out.output.splitlines():
        if ln.startswith('VAL '):
            _, i, j, s = ln.split(' ', 3)
            mat[int(j) - 1, int(i) - 1] = sp.sympify(s.replace('^', '**'), locals={'r': r})
    return out.values, mat


# 1. diagonal
ptD = (sp.Rational(1, 8), sp.Rational(1, 8), sp.Integer(0))
u = [0] * len(names)
u[names.index('H30')] = 1
u[names.index('H43')] = 16 * r**2 - 16
u[names.index('H44')] = -sp.Rational(32, 3) * r**2 + sp.Rational(64, 9) * r - sp.Rational(32, 3)
vals, matD = check_point('diagonal', ptD, u)
assert vals['nf'] == '0', 'u is not the value of a polynomial syzygy'
print('diagonal: sum u_i pbar_i in m_P*I (nf 0); in I itself:', vals['nfI'], '; evaluated syzygy rank', matD.rank(), flush=True)
pair = 0
subsD = {U: sp.Rational(1, 8), V: sp.Rational(1, 8), Z: 0}
for ui, wi, nm in zip(u, w, names):
    if ui != 0:
        qv = R[nm][1].subs(subsD, simultaneous=True).subs(d, r * c)
        pair += ui * c**(-wi) * qv
pair = sp.factor(sp.cancel(pair))
print('diagonal pairing sum u_i c^{-w_i} q_i =', pair, flush=True)

# 2. axial crossings: g=d and g=-c
for label, pt, res in [('axial g=d', (((1 + r) / (8 * r)), sp.Integer(0), (1 + r) / (64 * r**2)),
                        {U: (c + d) / (8 * d), V: 0, Z: (c + d) / (64 * d**2)}),
                       ('reflected g=-c', (sp.Integer(0), (1 + r) / 8, sp.Integer(0)),
                        {U: 0, V: (c + d) / (8 * c), Z: 0})]:
    vals, mat = check_point(label, pt)
    qs = []
    for wi, nm in zip(w, names):
        qv = sp.cancel(R[nm][1].subs(res, simultaneous=True).subs(d, r * c) / c**wi if wi is not None else 0)
        qs.append(qv)
    rk = mat.rank()
    eqs = []
    for i in range(mat.shape[0]):
        tot = sp.factor(sp.cancel(sum(mat[i, j] * qs[j] for j in range(len(names)) if mat[i, j] != 0)))
        if tot != 0:
            eqs.append(tot)
    gg = d if label.startswith('axial') else -c
    print(label, 'evaluated syzygy rank', rk, 'nonzero pairings', len(eqs), flush=True)
    for e in eqs[:6]:
        print('   ', e if len(str(e)) < 300 else str(e)[:300], flush=True)
    # common factor
    gc = eqs[0]
    for e in eqs[1:]:
        gc = sp.gcd(sp.numer(sp.together(gc)), sp.numer(sp.together(e)))
    print(label, 'gcd of pairing numerators', sp.factor(gc), flush=True)
print('time', round(time.time() - T0, 1), 's')
