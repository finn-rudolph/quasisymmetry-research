"""Umbilic line (h = 0) over Q: the three g'''-free combinations of the level-3 equations are linear in (k''', g'');
their 3x3 determinant Delta_U(k, k', k'', g, g', a, s) is the first hidden ODE of the umbilic branch (stage 4)."""
import pickle, time
from flint import fmpq_mpoly_ctx, Ordering
d = pickle.load(open('swarm/M25/runs/umbilic_sym.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
ix = {n: i for i, n in enumerate(names)}
P = {k: ctx.from_dict(v) for k, v in d.items() if k != 'names'}
a0 = ctx.gens()[ix['a0']]
t0 = time.time()
i_g3, i_k3, i_g2 = ix['g3'], ix['k3'], ix['g2']
Tre, Tim, Dre, Dim = P['T11_re'], P['T11_im'], P['D11_re'], P['D11_im']
k0, g0, s0 = [ctx.gens()[ix[n]] for n in ('k0', 'g0', 's0')]
def strip(f):
    for u in (k0, g0, s0, a0, a0**2 + 1):
        while not f.is_zero():
            q, r = divmod(f, u)
            if r.is_zero(): f = q
            else: break
    return f
cT = Tre.derivative(i_g3)
Cs = []
for X in (Tim, Dre, Dim):
    C = strip(cT*X - X.derivative(i_g3)*Tre)
    assert C.derivative(i_g3).is_zero()
    Cs.append(C)
C1, C2, C3 = Cs
print('g3-free combinations: terms', [len(C) for C in Cs])
rows = []
for C in (C1, C2, C3):
    A = C.derivative(i_k3); B = C.derivative(i_g2); R0 = C - A*ctx.gens()[i_k3] - B*ctx.gens()[i_g2]
    assert A.derivative(i_k3).is_zero() and A.derivative(i_g2).is_zero() and B.derivative(i_k3).is_zero() and B.derivative(i_g2).is_zero()
    rows.append((A, B, R0))
(A1, B1, R1), (A2, B2, R2), (A3, B3, R3) = rows
Det = A1*(B2*R3 - B3*R2) - B1*(A2*R3 - A3*R2) + R1*(A2*B3 - A3*B2)
print('determinant: %d terms (%.1fs)' % (len(Det), time.time() - t0), flush=True)
c, fs = Det.factor()
print('factorisation:', c)
for q, e in fs:
    dg = dict(zip(names, q.degrees()))
    sq = str(q)
    print('   factor^%d: %s' % (e, sq if len(sq) < 200 else '%d terms, degrees %s' % (len(q), {n: dg[n] for n in names if dg[n]})))
m23 = A2*B3 - A3*B2
print('pivot minor (C2, C3):', [(str(q) if len(str(q)) < 200 else '%d terms' % len(q), e) for q, e in m23.factor()[1]])
