"""X245 sanity check outside Lean. Recompute the matched Q5 comparison
from leadingO, matching the substitutions in ClockHarmonicReduced.
Run with swarm/sw run X245 swarm/X245/check_reduced.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lean-pressure/gen'))
import pressure_input_tables as m
from clock_disk_five import inputs5
from clock_harmonic import Filter, axis


slots = [*range(5, 21), 23, 24, 31, 32, 33, 34, 40, 41, 42, 43, *range(48, 54), 63, 64]
mask = sum(255 * 256**i for i in slots)


def trim(tab):
    den, t = tab
    assert den > 0
    return den, m.tnorm({k: {a: v for a, v in p.items() if not (a & mask)}
                         for k, p in t.items()})


def postsolve():
    I, _ = inputs5()
    I.rs += [(52, m.var(66)), (53, m.var(67))]
    for i, r in [(61, 2), (63, 4)]:
        I.rs += [(i, m.pscale(m.pmul(m.var(2), m.var(i+1)), -r)),
                 (i+1, m.pscale(m.pmul(m.var(2), m.var(i)), r))]
    # Install the extended arclength derivative for this process.
    m.RS = I.rs
    m.ALLOWED = set(I.cs) | {i for i, _ in I.rs}
    X = m.leadingO(I)
    for k in range(2, 6):
        F = m.bfO(k, I, k, X)
        print(k, 'before', [sum(map(len, t.values())) for _, t in F], flush=True)
        F = tuple(map(trim, F))
        print(k, 'specialized', [sum(map(len, t.values())) for _, t in F], flush=True)
        X = tuple(map(trim, m.advTab(k, I, k, F)))
        print(k, 'solved', [sum(map(len, t.values())) for _, t in X], flush=True)
    den, tab = trim(m.terminalO(5, I, X, 5))
    p = m.pscale(m.pmul(m.var(2), tab[4, 0]), 4)
    print('Q5 scale', den, 'terms', len(p), flush=True)
    return den, p


def check():
    f = Filter(True)
    r = f.r
    k, L, S, n, h, A = r.get('k L S n h A')
    x = [r.z]*68
    x[:5] = [k, L, n, h, -n*S]
    for i, name in ((25, 'b20 b11 b02 c30 c21 c12'), (35, 'I2 I4 pp pp2 e40'),
                    (44, 'e31 e22 e13 e04'), (54, 'g50 g41 g32 g23 g14 g05 I6'), (65, 'pp4')):
        for j, s in enumerate(name.split()):
            x[i+j] = r.g[s]
    for i, pair in [(21, 'U V'), (61, 'U2 V2')]:
        a, b = r.get(pair)
        x[i], x[i+1] = a*(k*k-A)+b*k*k*S, b*(k*k-A)-a*k*k*S
    scale, raw = postsolve()
    p = r.z
    for code, coeff in raw.items():
        q = r.R.constant(coeff)
        for i, j in enumerate(code.to_bytes(68, 'little')):
            if j:
                q *= x[i]**j
        p += q
    p = r.red(p)
    d = axis.coefficients(r, {'Q5': p})
    for i, key in enumerate(f.keys):
        if key[0] == 'Q5':
            assert d[key]*f.mult[i] == scale*f.rows[i], key
            print('match', key)


if __name__ == '__main__':
    check()
