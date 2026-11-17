"""Linear algebra of the induction step of the pressure Lemma F, from the exact table of cross.py (all listed
parameters symbolic).  hh := h0 + (p0 + l0)/2.  Unknowns s_t, mr_t, mi_t (sg = sum s_t X^(j+t), M = sum (mr_t + i mi_t) X^(j+t))."""
import sys, pickle, os
from flint import fmpq_mpoly_ctx, fmpq, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
fn = sys.argv[1] if len(sys.argv) > 1 else 'crossS_K3_NA5_NP2_v0.pkl'
d = pickle.load(open(os.path.join(HERE, 'runs', fn), 'rb'))
rn = d['rn']
R = fmpq_mpoly_ctx.get(rn, Ordering.degrevlex)
rn2 = ['hh' if n == 'h0' else n for n in rn]
R2 = fmpq_mpoly_ctx.get(rn2, Ordering.degrevlex)
G2 = dict(zip(rn2, R2.gens()))
img = [(G2['hh'] - (G2['p0'] + G2['l0']) * fmpq(1, 2)) if n == 'h0' else G2[n] for n in rn]
res = {nm: {k: R.from_dict(v).compose(*img, ctx=R2) for k, v in tab.items()} for nm, tab in d['res'].items()}
zero = R2.from_dict({})
jv, hh, g0, p0, l0 = G2['j'], G2['hh'], G2['g0'], G2['p0'], G2['l0']
def co(nm, ex, u, t):
    return res[nm].get((ex, u, t), zero)
def show(c, lim=400):
    if c.is_zero():
        return '0'
    cc, fs = c.factor()
    s = str(cc) + ''.join(('*(%s)' % q if e == 1 else '*(%s)^%d' % (q, e)) for q, e in fs)
    return s if len(s) < lim else '[%d terms; factors (terms, mult): %s]' % (len(c), [(len(q), e) for q, e in fs])
def det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    out = zero
    for c in range(n):
        if M[0][c].is_zero():
            continue
        minor = [row[:c] + row[c + 1:] for row in M[1:]]
        out = out + M[0][c] * det(minor) * (-1 if c % 2 else 1)
    return out
E4, A, Bq, Cq = 'E4_re21', 'E6_re32', 'E6_re41', 'E6_im41'
print('--- lowest coefficients (hh = h0 + (p0+l0)/2) ---')
for nm, ex in ((E4, -1), (A, -3), (Bq, -3), (Cq, -3)):
    print('%-8s X^(j%+d): s_0 * %s' % (nm, ex, show(co(nm, ex, 'sg', 0))))
for nm, ex in ((A, -2), (Bq, -2), (Cq, -2), (E4, 0)):
    print('%-8s X^(j%+d): mi_0 * %s | mr_0 * %s | s_1 * %s | s_0 * %s' % (nm, ex, show(co(nm, ex, 'Mi', 0)), show(co(nm, ex, 'Mr', 0)),
          show(co(nm, ex, 'sg', 1)), show(co(nm, ex, 'sg', 0), 60)))
rows = [(A, -2), (Bq, -2), (Cq, -2), (E4, 0)]
unk = [('Mi', 0), ('Mr', 0), ('sg', 0), ('sg', 1)]
M4 = [[co(nm, ex, u, t) for (u, t) in unk] for nm, ex in rows]
D4 = det(M4)
print('--- det of [re32, re41, im41 at X^(j-2); E4 at X^j] in (mi_0, mr_0, s_0, s_1):')
print('   ', show(D4, 1500))
# the 3x3 system once s_0 = 0
unk3 = [('Mi', 0), ('Mr', 0), ('sg', 1)]
for trip in ((0, 1, 2), (0, 2, 3), (1, 2, 3), (0, 1, 3)):
    M3 = [[co(*rows[r], u, t) for (u, t) in unk3] for r in trip]
    print('--- s_0 = 0: det of rows %s in (mi_0, mr_0, s_1): %s' % ([rows[r][0][3:] + ('@%+d' % rows[r][1]) for r in trip], show(det(M3), 900)))
# hh = 0: the extra equation im41 [X^(j-1)]
sub0 = [zero if n == 'hh' else G2[n] for n in rn2]
def at0(c):
    return c.compose(*sub0, ctx=R2)
print('--- at hh = 0:')
print('    re41 X^(j-2): mr_0 *', show(at0(co(Bq, -2, 'Mr', 0))), '; mi_0 *', show(at0(co(Bq, -2, 'Mi', 0))), '; s_1 *', show(at0(co(Bq, -2, 'sg', 1))))
print('    re32 X^(j-2): mi_0 *', show(at0(co(A, -2, 'Mi', 0))), '; s_1 *', show(at0(co(A, -2, 'sg', 1))))
print('    E4   X^(j)  : mi_0 *', show(at0(co(E4, 0, 'Mi', 0))), '; s_1 *', show(at0(co(E4, 0, 'sg', 1))))
cmi, cs1, cmr1 = at0(co(Cq, -1, 'Mi', 0)), at0(co(Cq, -1, 'sg', 1)), at0(co(Cq, -1, 'Mr', 1))
print('    im41 X^(j-1): mi_0 *', show(cmi), '; s_1 *', show(cs1), '; mr_1 *', show(cmr1))
print('    with mi_0 = -(j+1) s_1:  s_1 *', show(cs1 - (jv + 1) * cmi))
for nm in (A, Bq):
    cmi, cs1, cmr1, cmi1, cs2 = [at0(co(nm, -1, u, t)) for (u, t) in (('Mi', 0), ('sg', 1), ('Mr', 1), ('Mi', 1), ('sg', 2))]
    print('    %s X^(j-1): mi_0 * %s ; s_1 * %s ; mr_1 * %s ; mi_1 * %s ; s_2 * %s' % (nm[3:], show(cmi, 200), show(cs1, 200), show(cmr1, 200), show(cmi1), show(cs2)))
