"""M136: search for a Laurent monomial change of variables v -> v * gam^i * bet^j (gam, bet are units on the guard;
also gam -> gam * bet^j) that lowers the total degrees of the stratum equations (after removing the monomial content in
gam, bet). Greedy coordinate descent on the sum of total degrees of the listed equations."""
import pickle, sys, itertools
eq = pickle.load(open(sys.argv[1], 'rb'))
names = list(eq['names'])
use = sys.argv[2].split(',') if len(sys.argv) > 2 else eq['labels']
P = [[tuple(e) for e in f] for lb, f in zip(eq['labels'], eq['eqs']) if lb in use]
jg, jb = names.index('gam'), names.index('bet')
present = [j for j in range(len(names)) if any(e[j] for f in P for e in f)]


def tdegs(shift):
    """shift[j] = (i_j, k_j): x_j -> x_j * gam^i_j * bet^k_j ; returns list of total degrees"""
    out = []
    for f in P:
        ex = []
        for e in f:
            g = e[jg] + sum(e[j] * shift[j][0] for j in present if j not in (jg, jb))
            b = e[jb] + sum(e[j] * shift[j][1] for j in present if j not in (jg, jb)) + e[jg] * shift[jg][1]
            ex.append((g, b, sum(e[j] for j in present if j not in (jg, jb))))
        mg = min(x[0] for x in ex); mb = min(x[1] for x in ex)
        out.append(max(x[0] - mg + x[1] - mb + x[2] for x in ex))
    return out


shift = {j: (0, 0) for j in present}
best = sum(tdegs(shift))
print('start: total degrees %s (sum %d)' % (tdegs(shift), best))
improved = True
while improved:
    improved = False
    for j in present:
        if j == jb:
            continue
        for i, k in itertools.product(range(-3, 4), range(-3, 4)):
            if j == jg and i != 0:
                continue
            s2 = dict(shift); s2[j] = (i, k)
            v = sum(tdegs(s2))
            if v < best:
                best, shift, improved = v, s2, True
print('best: %s ; total degrees %s (sum %d)' % ({names[j]: shift[j] for j in present if shift[j] != (0, 0)}, tdegs(shift), best))
