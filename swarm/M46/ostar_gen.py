"""M46: towards condition (O): the GENERIC value (over the function field Q(h0, g0, s0)) of
dim O/(I(p) + m^(K+1)) at O*(p), by Singular (local ordering ds, coefficients in Q(h0,g0,s0)).
Chart nr2 = 1, O*(p) = (-32/g0, 0, 0, 32/g0); local coordinates sig, Y1 = g0 (S1 + 32/g0), y2 = S2, y3 = N3,
Y4 = g0 (I2 - 32/g0) (rescaling by the unit g0 keeps the coefficients polynomial); each row is multiplied by a power
of g0 and truncated at total degree K (exact for the quotient by m^(K+1)).
Expected (values at p0 and at 6 other points, mod P): 1, 4, 9, 16, 23, 29, 35, 38 for K = 0..7; (O) <=> 38 at K = 7.
usage: ostar_gen.py K [timeout=600] [--write-only file]   (prints vdim over the function field)"""
import sys, time
from math import comb
from flint import fmpz_mpoly_ctx, Ordering, fmpz
from m46lib import load_core, chart_nr2, RUNS
from singrun import run_sing

K = int(sys.argv[1])
tmo = int(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else 600
ctx = fmpz_mpoly_ctx.get(('h0', 'g0', 's0'), Ordering.lex)
G0 = ctx.gens()[1]
F = load_core()
t0 = time.time()
polys = []
for j, q in enumerate(F):
    ch = chart_nr2(q)
    E = max(e1 + e5 for (k, e1, e2, e4, e5) in ch)
    out = {}
    gp = [ctx.from_dict({(0, 0, 0): fmpz(1)})]
    for _ in range(E):
        gp.append(gp[-1] * G0)
    for (k, e1, e2, e4, e5), cp in ch.items():
        base = k + e2 + e4
        if base > K:
            continue
        c = ctx.from_dict({a: fmpz(v) for a, v in cp.items()}) * gp[E - e1 - e5]
        for a in range(min(e1, K - base) + 1):
            ca = comb(e1, a) * (-32) ** (e1 - a)
            for b in range(min(e5, K - base - a) + 1):
                cb = comb(e5, b) * 32 ** (e5 - b)
                key = (k, a, e2, e4, b)
                term = c * fmpz(ca * cb)
                out[key] = out[key] + term if key in out else term
    out = {m: c for m, c in out.items() if not c.is_zero()}
    assert (0, 0, 0, 0, 0) not in out, 'O*(p) is not a boundary zero of row %d' % j
    polys.append(out)
print('K = %d: truncated symbolic rows built, %.1fs; terms per row (monomials): %s' % (K, time.time() - t0, [len(f) for f in polys]), flush=True)
names = ['sig', 'Y1', 'y2', 'y3', 'Y4']


def txt(f):
    ts = []
    for m, c in f.items():
        mono = '*'.join('%s^%d' % (n, e) if e > 1 else n for n, e in zip(names, m) if e)
        ts.append('(%s)*%s' % (str(c).replace('**', '^'), mono))
    return '+'.join(ts)


scr = 'ring r = (0,h0,g0,s0),(sig,Y1,y2,y3,Y4),ds;\noption(redSB);\n'
scr += 'ideal I = %s;\n' % ',\n'.join(txt(f) for f in polys)
scr += 'I = I + maxideal(%d);\n' % (K + 1)
scr += 'ideal S = std(I);\nprint("generic vdim at truncation K = %d: " + string(vdim(S)));\nquit;\n' % K
print('Singular input: %.1f MB' % (len(scr) / 1e6), flush=True)
if '--write-only' in sys.argv:
    open(sys.argv[sys.argv.index('--write-only') + 1], 'w').write(scr)
    sys.exit(0)
out, why, sec, peak = run_sing(scr, timeout=tmo)
print('Singular: killed', why, '%.1fs %dMB' % (sec, peak))
print(out[-600:])
