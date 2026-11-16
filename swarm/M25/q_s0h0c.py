"""Zero strain + umbilic over Q, by hand: the four stage-7 conditions are P_i = A_i k''' + B_i (i = 1..4), A_i, B_i in
Q[k', k'', a, g] (k = 1; g', g'' eliminated with Z1, Z1').  Factorisations of A_i and of the minors A_i B_j - A_j B_i."""
import pickle, sys, itertools
from flint import fmpq_mpoly_ctx, Ordering, fmpq
exec(open('swarm/M25/q_s0h0b.py').read().split("vars_ = ['k4'")[0])     # reuse the construction (dictionary `out`)
i3 = ix['k3']
AB = {}
for n in ('T11_re', 'T11_im', 'D11_re', 'D11_im'):
    f = out[n]
    A = f.derivative(i3); B = f - A*ctx.gens()[i3]
    assert A.derivative(i3).is_zero()
    AB[n] = (A, B)
def show(f, lim=400):
    if f.is_zero(): return '0'
    c, fs = f.factor()
    return str(c) + ' * ' + ' * '.join(('(%s)^%d' % (q, e_) if e_ > 1 else '(%s)' % q) if len(str(q)) < lim else '[%d terms in %s]^%d' % (len(q), [x for x, dd in zip(names, q.degrees()) if dd], e_) for q, e_ in fs)
for n, (A, B) in AB.items():
    print('%s: A = %s' % (n, show(A)))
    print('%s  B = %s' % (' ' * len(n), show(B, 200)))
ks = list(AB)
for x_, y_ in itertools.combinations(ks, 2):
    M = AB[x_][0]*AB[y_][1] - AB[y_][0]*AB[x_][1]
    print('minor(%s, %s): %d terms: %s' % (x_, y_, len(M), show(M, 300)))
