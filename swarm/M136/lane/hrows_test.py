"""M136: do the level-5 H rows (X73's export L5_H22, L5_H13, L5_H31) add conditions to the symmetric W system?
Numeric Hurwitz rows (brief/l5w.py with M132's hz.py) at a Fix point; linear unknowns (mFFF, mFGG, hFFF, hFFFF)
(hFFF, hFFFF: profile constants first seen at level 5, constant along the orbit; in the H rows they enter linearly).
Prints (rank, augmented rank) per truncation n for W alone, H22 alone, and W + H. Controls: Killing points must stay
consistent (rank == aug rank at every n)."""
import random, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'brief')); sys.path.insert(0, str(HERE.parents[1] / 'M132/lane'))
import l5w, hz
from sympy import sqrt_mod
l5w.MS = ('mFFF', 'mFFG', 'mFGG', 'mGGG', 'hFFF', 'hFFFF')
sys.path.insert(0, str(HERE.parent / 'brief'))
import importlib.util
spec = importlib.util.spec_from_file_location('tc', str(HERE.parent / 'brief/test1_controls.py'))
N = 8
P = 1000037
I = min(int(sqrt_mod(-1, P)), P - int(sqrt_mod(-1, P)))
names = ('L5_W12', 'L5_H22', 'L5_H13', 'L5_H31')
raw = l5w.load_rows(names)
model = hz.Model()
U = ('mFFF', 'mFGG', 'hFFF', 'hFFFF')


def killing_point(rng, p, I):
    g, b = rng.randrange(1, p), rng.randrange(1, p)
    hF = (4 * b * g - g * g) % p
    r = (4 * b * b - 2 * b * g) % p
    omF, lFF = rng.randrange(p), rng.randrange(p)
    st = hz.fix_state(g, b, r, I, p)

    def d1(c):
        _, A = model.run(st, c, 1, p, I)
        return A[6][1], A[8][1]
    Q0, Q1 = st[4], st[6]
    kc3 = lambda hFF: (Q0 * d1([hF, hFF, omF, lFF, 0])[0] - Q1 * Q1) % p
    v0, v1 = kc3(0), kc3(1)
    hFF = (-v0 * pow((v1 - v0) % p, -1, p)) % p
    kc4 = lambda lGG: d1([hF, hFF, omF, lFF, lGG])[1] % p
    w0, w1 = kc4(0), kc4(1)
    lGG = (-w0 * pow((w1 - w0) % p, -1, p)) % p
    return st, [hF, hFF, omF, lFF, lGG]


def show(tag, st, c):
    rs, A = l5w.run_point(st, c, P, I, N, raw, model)
    for nm in names:
        print('   %s parts: %s' % (nm, sorted(str(k) for k in rs[nm])), end='') if tag.endswith('0') else None
    print()
    print(tag)
    print('   W12 alone, (mFFF, mFGG):     ', l5w.consistency(rs, P, N, ms=U[:2], rows=('L5_W12',)))
    print('   H22 alone, 4 unknowns:       ', l5w.consistency(rs, P, N, ms=U, rows=('L5_H22',)))
    print('   W12 + H22, 4 unknowns:       ', l5w.consistency(rs, P, N, ms=U, rows=('L5_W12', 'L5_H22')))
    print('   W12 + H22 + H13 + H31:       ', l5w.consistency(rs, P, N, ms=U, rows=names), flush=True)


rng = random.Random(5)
for t in range(2):
    g, b, r = (rng.randrange(1, P) for _ in range(3))
    show('random %d' % t, hz.fix_state(g, b, r, I, P), [rng.randrange(P) for _ in range(5)])
for t in range(2):
    st, c = killing_point(rng, P, I)
    show('Killing %d' % t, st, c)
