"""M41: the sign symmetry of the (AX) conditions, read off M31's exports over Q (exact: only monomial supports are used).
For each part, solve over F_2 for sign bits b_i of the unknowns such that the substitution
    (h0, g0[, s0]) -> -(h0, g0[, s0]),   x_i -> (-1)^b_i x_i
maps every exported condition to plus or minus itself (all monomials of a condition pick up the same sign).
usage (repository root): python swarm/M41/sign_symmetry.py
Result (19 Nov): a unique pattern for iia, i, iib: a_n, s_j, ni_n change sign, nr_n do not. So every exceptional set
E_L of these parts is invariant under parameters -> -parameters (hits come in +- pairs, as seen in the controls)."""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
for part, fn in (('iia', 'iia_L10'), ('i', 'i3_L10'), ('iib', 'iib_L9')):
    d = json.load(open(os.path.join(ROOT, 'swarm/M31/runs/%s.json' % fn)))
    names = d['names']
    ip = [names.index(q) for q in ('h0', 'g0', 's0') if q in names]
    unk = [i for i in range(len(names)) if i not in ip]
    n, piv, bad = len(unk), {}, False
    for st, lab, dd in d['conds']:
        mons = [tuple(int(e) for e in k.split(',')) for k in dd]
        m0 = mons[0]
        for m in mons[1:]:
            v = [(m[i] - m0[i]) % 2 for i in unk] + [sum(m[i] - m0[i] for i in ip) % 2]
            for c in range(n):
                if v[c]:
                    if c in piv:
                        v = [(a + b) % 2 for a, b in zip(v, piv[c])]
                    else:
                        piv[c] = v
                        break
            else:
                bad = bad or bool(v[n])
    if bad:
        print(part, ': NO such sign symmetry')
        continue
    b = [0] * n
    for c in sorted(piv, reverse=True):
        b[c] = (piv[c][n] + sum(piv[c][j] * b[j] for j in range(c + 1, n))) % 2
    print('%s (%s): symmetry; odd unknowns %s; free bits %d' % (part, fn, [names[unk[i]] for i in range(n) if b[i]],
                                                            n - len(piv)))
