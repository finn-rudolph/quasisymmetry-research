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

# ---------------- assertions: every input of the proof of Lemma F_p (theorem.md Sec. 4) -----------------------------
one = R2.from_dict({tuple([0] * len(rn2)): 1})
c0 = p0 + l0
f8, f192 = fmpq(1, 8), fmpq(1, 192)
def unknowns(nm, ex):
    return sorted((u, t) for (e2, u, t), v in res[nm].items() if e2 == ex and not v.is_zero())
def lower_zero(nm, ex):
    return all(v.is_zero() for (e2, u, t), v in res[nm].items() if e2 < ex)
checks = []
checks.append(('E4 [X^(j-1)] = -(1/8)(16hh+g0) j s_0, nothing below',
               co(E4, -1, 'sg', 0) == -(16 * hh + g0) * jv * f8 and unknowns(E4, -1) == [('sg', 0)] and lower_zero(E4, -1)))
checks.append(('re32 [X^(j-3)] = (1/192)(32hh+g0) j(j-1)(j-2) s_0, nothing below',
               co(A, -3, 'sg', 0) == (32 * hh + g0) * jv * (jv - 1) * (jv - 2) * f192 and unknowns(A, -3) == [('sg', 0)] and lower_zero(A, -3)))
checks.append(('re41 [X^(j-3)] = -(1/8) hh j(j-1)(j-2) s_0, nothing below',
               co(Bq, -3, 'sg', 0) == -hh * jv * (jv - 1) * (jv - 2) * f8 and unknowns(Bq, -3) == [('sg', 0)] and lower_zero(Bq, -3)))
checks.append(('im41: nothing below X^(j-2)', lower_zero(Cq, -2)))
four = [('Mi', 0), ('Mr', 0), ('sg', 0), ('sg', 1)]
checks.append(('unknowns at re32, re41 [X^(j-2)] and E4 [X^j] are (mi_0, mr_0, s_0, s_1); at im41 [X^(j-2)]: (mr_0, s_0)',
               unknowns(A, -2) == four and unknowns(Bq, -2) == four and unknowns(E4, 0) == four and unknowns(Cq, -2) == [('Mr', 0), ('sg', 0)]))
jj = jv * (jv - 1)
checks.append(('re32 [X^(j-2)]: (1/192) j(j-1) [(16hh+g0) mi_0 + 2(32hh^2 - 7hh g0 + 8hh c0 - 2) mr_0 + (32hh+g0)(j+1) s_1]',
               co(A, -2, 'Mi', 0) == (16 * hh + g0) * jj * f192 and co(A, -2, 'Mr', 0) == 2 * (32 * hh ** 2 - 7 * hh * g0 + 8 * hh * c0 - 2) * jj * f192
               and co(A, -2, 'sg', 1) == (32 * hh + g0) * jj * (jv + 1) * f192))
checks.append(('re41 [X^(j-2)]: -(1/64) j(j-1) [4hh mi_0 + (24hh^2 - 3hh g0 + 4hh c0 - 1) mr_0 + 8hh (j+1) s_1]',
               co(Bq, -2, 'Mi', 0) == -4 * hh * jj * fmpq(1, 64) and co(Bq, -2, 'Mr', 0) == -(24 * hh ** 2 - 3 * hh * g0 + 4 * hh * c0 - 1) * jj * fmpq(1, 64)
               and co(Bq, -2, 'sg', 1) == -8 * hh * jj * (jv + 1) * fmpq(1, 64)))
checks.append(('im41 [X^(j-2)]: mr_0 coefficient -(1/12) hh j(j-1)', co(Cq, -2, 'Mr', 0) == -hh * jj * fmpq(1, 12)))
checks.append(('E4 [X^j]: -(1/8)(8hh+g0) mi_0 - (1/4)(8hh^2 - 4hh g0 + 4hh c0 - 1) mr_0 - (1/8)(16hh+g0)(j+1) s_1',
               co(E4, 0, 'Mi', 0) == -(8 * hh + g0) * f8 and co(E4, 0, 'Mr', 0) == -(8 * hh ** 2 - 4 * hh * g0 + 4 * hh * c0 - 1) * fmpq(1, 4)
               and co(E4, 0, 'sg', 1) == -(16 * hh + g0) * (jv + 1) * f8))
core = set(['j', 'hh', 'g0', 'p0', 'l0'])
def only_core(c):
    return all(rn2[i] in core for i, dg in enumerate(c.degrees()) if dg) if not c.is_zero() else True
checks.append(('all coefficients of mi_0, mr_0, s_1 used above and both determinants involve only (j, hh, g0, p0, l0)',
               all(only_core(co(nm, ex, u, t)) for nm, ex in rows for (u, t) in unk3) and only_core(D4)))
Phi = (jv - 2) * (576 * hh ** 3 - 156 * hh ** 2 * g0 - 12 * hh * g0 ** 2 + 192 * hh ** 2 * c0 + 12 * hh * g0 * c0 - 48 * hh * c0 ** 2 - 3 * g0 * c0 ** 2) \
    + 192 * jv * hh + 12 * jv * g0 - 64 * hh - 12 * g0
checks.append(('D4 = g0 hh^2 j^3 (j-1)^3 (j+1) Phi / 1769472, Phi(j=2) = 4(80hh + 3g0)',
               D4 == g0 * hh ** 2 * jv ** 3 * (jv - 1) ** 3 * (jv + 1) * Phi * fmpq(1, 1769472)
               and Phi.compose(*[(one * 2 if n == 'j' else G2[n]) for n in rn2], ctx=R2) == 4 * (80 * hh + 3 * g0)))
M3 = [[co(*rows[r], u, t) for (u, t) in unk3] for r in (0, 1, 2)]
checks.append(('D3 = det[re32, re41, im41 at X^(j-2)] in (mi_0, mr_0, s_1) = -g0 hh^2 j^3 (j-1)^3 (j+1) / 36864',
               det(M3) == -g0 * hh ** 2 * jv ** 3 * (jv - 1) ** 3 * (jv + 1) * fmpq(1, 36864)))
checks.append(('hh = 0: re41 [X^(j-2)] = (1/64) j(j-1) mr_0 (no mi_0, s_1)',
               at0(co(Bq, -2, 'Mr', 0)) == jj * fmpq(1, 64) and at0(co(Bq, -2, 'Mi', 0)).is_zero() and at0(co(Bq, -2, 'sg', 1)).is_zero()))
checks.append(('hh = 0: re32 [X^(j-2)] = (1/192) g0 j(j-1) (mi_0 + (j+1) s_1) + (..) mr_0 + (..) s_0',
               at0(co(A, -2, 'Mi', 0)) == g0 * jj * f192 and at0(co(A, -2, 'sg', 1)) == g0 * jj * (jv + 1) * f192))
cmi, cs1, cmr1 = at0(co(Cq, -1, 'Mi', 0)), at0(co(Cq, -1, 'sg', 1)), at0(co(Cq, -1, 'Mr', 1))
checks.append(('hh = 0: im41 [X^(j-1)] has unknowns (mi_0, mr_0, mr_1, s_0, s_1), mr_1 coefficient 0, and with mi_0 = -(j+1) s_1 gives (1/48) j(j+1) s_1',
               unknowns(Cq, -1) == [('Mi', 0), ('Mr', 0), ('Mr', 1), ('sg', 0), ('sg', 1)] and cmr1.is_zero()
               and cs1 - (jv + 1) * cmi == jv * (jv + 1) * fmpq(1, 48)))
print('--- assertions ---')
for txt, ok in checks:
    print('  %-4s %s' % ('OK' if ok else 'FAIL', txt))
print('LEMMA F_p TABLE:', 'ALL OK' if all(ok for _, ok in checks) else 'FAILED')
