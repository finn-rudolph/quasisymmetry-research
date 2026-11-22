"""Stage 6: eliminate gamma_5, convert to real variables, coefficient matrix in the stage-6 jets (k4, h4, a3, g3),
left kernel, compatibility conditions of stage <= 5."""
import sys, time, pickle
import sys; sys.path.insert(0, "swarm/M25")
from tower import *
from realvars import *
t0 = time.time()
R, S, gens = generators(6)
G = {g['name']: g['f'] for g in gens}
T01 = G['T^0_1']; D01 = G['D^0_1']; T11 = G['T^1_1']; D11 = G['D^1_1']
g5, k5, g51, k51 = [R.idx[n] for n in ('G5_0', 'K5_0', 'G5_1', 'K5_1')]
aT = T01.derivative(g5); bT = T01 - aT*R.gens[g5]
aTc, bTc = R.conj(aT), R.conj(bT)
n0, n0c = -bT, -bTc                               # G5_0 = n0/aT, K5_0 = n0c/aTc
n1 = -(R.D(bT)*aT - bT*R.D(aT))                   # G5_1 = n1/aT^2
n1c = -(R.D(bTc)*aTc - bTc*R.D(aTc))
def elim5(P):
    """numerator of P after substituting gamma_5, gamma_5' (and conj); returns (numerator, power of aT, power of aTc)"""
    dg = P.degrees()
    d0, e0, d1, e1 = dg[g5], dg[k5], dg[g51], dg[k51]
    out = R.zero
    # group by exponents
    groups = {}
    for m, c in P.to_dict().items():
        key = (m[g5], m[k5], m[g51], m[k51])
        mm = list(m); mm[g5] = mm[k5] = mm[g51] = mm[k51] = 0
        groups.setdefault(key, {})[tuple(mm)] = c
    for (i0, j0, i1, j1), dd in groups.items():
        co = R.ctx.from_dict(dd)
        out = out + co * n0**i0 * aT**(d0 - i0) * n0c**j0 * aTc**(e0 - j0) * n1**i1 * (aT**2)**(d1 - i1) * n1c**j1 * (aTc**2)**(e1 - j1)
    return out, d0 + 2*d1, e0 + 2*e1
E1 = D01 + (R.L0 + R.M0)*T01
print('degrees of T11 in gamma5 jets:', [T11.degrees()[i] for i in (g5, k5, g51, k51)], ' D11:', [D11.degrees()[i] for i in (g5, k5, g51, k51)])
T11e, pa, pb = elim5(T11); print('T11 eliminated: terms', len(T11e), 'powers', pa, pb, time.time() - t0, flush=True)
D11e, qa, qb = elim5(D11); print('D11 eliminated: terms', len(D11e), 'powers', qa, qb, time.time() - t0, flush=True)
RR = RealRing(R, 4)
img = RR.images()
def conv(P):
    re, im = RR.reim(RR.convert(P, img))
    return re, im
def strip(f):
    """remove monomial factors and powers of g0, k0, (1 + a0^2); return (stripped, description)"""
    if f.is_zero():
        return f, '0'
    c, fs = f.factor()
    keep = []; desc = []
    for q, e in fs:
        if len(q) == 1 or str(q) in ('a0^2 + 1',):
            desc.append('(%s)^%d' % (q, e))
        else:
            keep.append((q, e))
    out = RR.one
    for q, e in keep:
        out = out * q**e
    return out, ' * '.join(desc) + ' | %d nontrivial factor(s): ' % len(keep) + ', '.join('%d terms^%d' % (len(q), e) for q, e in keep)
res = {}
for nm, P in (('R1', E1), ('T11', T11e), ('D11', D11e)):
    re, im = conv(P)
    for part, f in (('re', re), ('im', im)):
        st, desc = strip(f)
        print(nm, part, ': terms', len(f), '->', desc, time.time() - t0, flush=True)
        res[nm + '_' + part] = st
pickle.dump({'names': RR.names, 'polys': {k: v.to_dict() for k, v in res.items()}}, open('swarm/M71/runs/stage6_real.pkl', 'wb'))
tops = ['k4', 'h4', 'a3', 'g3']
for nm, f in res.items():
    if f.is_zero(): continue
    dg = dict(zip(RR.names, f.degrees()))
    print(nm, 'terms', len(f), 'degrees in stage-6 jets', {t: dg[t] for t in tops}, 'stage-5 jets', {t: dg[t] for t in ('k3', 'h3', 'a2', 'g2')})
