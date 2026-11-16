"""Zero strain + umbilic over Q, case U_re != 0 (k' != k^2), by resultants.  Stage 7: P_i = A_i k''' + B_i (i = 1..4);
minors M_ij = A_i B_j - A_j B_i in Q[k', k''; a, g] (k = 1).  Units a, g, 1 + a^2 and the factor (k' - 1) are removed.
Resultants with respect to k''."""
import sys, itertools, time
exec(open('swarm/M25/q_s0h0b.py').read().split("vars_ = ['k4'")[0])
i3 = ix['k3']; i2 = ix['k2']; i1 = ix['k1']
t0 = time.time()
AB = {}
for n in ('T11_re', 'T11_im', 'D11_re', 'D11_im'):
    f = out[n]; A = f.derivative(i3); AB[n] = (A, f - A*ctx.gens()[i3])
def strip2(f):
    f = strip(f)
    while True:
        q, r = divmod(f, k1 - 1)
        if r.is_zero() and not f.is_zero(): f = q
        else: break
    return f
Q = {}
for x_, y_ in itertools.combinations(list(AB), 2):
    M = strip2(AB[x_][0]*AB[y_][1] - AB[y_][0]*AB[x_][1])
    # also strip (a0^2 - 1)
    for u in (a0 - 1, a0 + 1):
        q, r = divmod(M, u)
        if r.is_zero(): M = q
    dg = dict(zip(names, M.degrees()))
    Q[(x_, y_)] = M
    print('minor(%s,%s): %d terms, degrees %s' % (x_, y_, len(M), {v_: dg[v_] for v_ in names if dg[v_]}), flush=True)
keys = list(Q)
base = Q[keys[0]]
res = []
for kk in keys[1:4]:
    r = base.resultant(Q[kk], i2)
    fac = r.factor()
    print('Res_k2(minor%s, minor%s): %d terms; factors: %s (%.1fs)' % (keys[0], kk, len(r), [(str(q) if len(str(q)) < 60 else '%d terms in %s' % (len(q), [v_ for v_, dd in zip(names, q.degrees()) if dd]), e_) for q, e_ in fac[1]], time.time() - t0), flush=True)
    res.append(r)
