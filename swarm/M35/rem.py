"""Remainder orders for the pressure Lemma F (monomial inspection, exact).
Hypothesis (H_j): sg = O(X^j), M = O(X^j) (so nu = O(X^(j+2))) at an axis-type point a(x0) = 0.  Differences to the
Killing data with the same a(x), profiles, m_v(x0), m_v'(x0):
    dk_i, dh_i = O(X^(j+1-i)),  dK = O(X^(j+1)),  dP_k = O(X^(j+2)),  dq_i = O(X^(j+c-i)), c = 0 (c = 1 if s_0 = 0);
a_i, l_k, Q are not perturbed and a0 = O(X).  For a condition E (KI cleared):
    E(bg + d) = E(bg) + dE(bg).d^lin + Rem,
Rem = [terms of degree >= 2 in d] + dE(bg).(d - d^lin).  Lower bounds 'X^(2j - r)' from the monomials: the minimum over
the monomials and over pairs of perturbed factors of (sum of the two offsets) + (degree in a0); and for the second part
the offsets of d - d^lin: k_i, h_i: 2j + 3 - i;  K: 2j + 3;  P_k: 2j + 4;  q_i: 2j + 3 - i."""
from plib import *
B, cond, extra = run_engine(6)
def offsets(c):
    off = {'K0': 1}
    for i in range(1, B.nk + 1):
        off['k%d' % i] = 1 - i
    for i in range(B.nk + 1):
        off['h%d' % i] = 1 - i
    for i in range(B.nq + 1):
        off['q%d' % i] = c - i
    for i in range(B.nprof + 1):
        off['P%d' % i] = 2
    return off
off2 = {'K0': 3}
for i in range(1, B.nk + 1):
    off2['k%d' % i] = 3 - i
for i in range(B.nk + 1):
    off2['h%d' % i] = 3 - i
for i in range(B.nq + 1):
    off2['q%d' % i] = 3 - i
for i in range(B.nprof + 1):
    off2['P%d' % i] = 4
ia0 = B.idx['a0']
for nm, E in cond.items():
    E2, e = clearKI(B, E)
    out = []
    for c in (0, 1):
        off = offsets(c)
        best = None; arg = None
        for mon in E2.monoms():
            facs = []
            for i, ex in enumerate(mon):
                n = B.names[i]
                if ex and n in off:
                    facs += [off[n]] * min(ex, 2)
            if len(facs) < 2:
                continue
            facs.sort()
            v = facs[0] + facs[1] + mon[ia0]
            if best is None or v < best:
                best = v; arg = mon
        out.append(best)
        if c == 0:
            argm = ' * '.join('%s^%d' % (B.names[i], ex) for i, ex in enumerate(arg) if ex)
    # second part
    best2 = None
    for mon in E2.monoms():
        for i, ex in enumerate(mon):
            n = B.names[i]
            if ex and n in off2:
                v = off2[n] + mon[ia0]
                if best2 is None or v < best2:
                    best2 = v
    print('%s (x K^%d): Rem >= X^(2j%+d) in general, X^(2j%+d) if s_0 = 0;  dE.(d - d^lin) >= X^(2j%+d);  extremal monomial: %s'
          % (nm, e, out[0], out[1], best2, argm))

# weighted homogeneity (dilations): K, k_i, h_i, q_i: 1 + i;  a_i: i;  P_j, l_j: 1 + j;  Q: 0;  KI: -1
wt = []
for n in B.names:
    if n == 'K0':
        wt.append(1)
    elif n == 'KI':
        wt.append(-1)
    elif n[0] in 'khq' and n[1:].isdigit():
        wt.append(1 + int(n[1:]))
    elif n[0] == 'a' and n[1:].isdigit():
        wt.append(int(n[1:]))
    elif n[0] in 'Pl' and n[1:].isdigit():
        wt.append(1 + int(n[1:]))
    else:
        wt.append(0)
okh = True
for nm, E in cond.items():
    ws = set(sum(e * w for e, w in zip(mon, wt)) for mon in E.monoms())
    print('%s: weighted degrees %s' % (nm, sorted(ws)))
    okh = okh and len(ws) == 1
print('WEIGHTED HOMOGENEITY:', 'ALL OK' if okh else 'FAILED')
