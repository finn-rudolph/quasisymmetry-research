# Last updated 2026-11-23 18:20 by the prior-art checker of M83 (Claude Opus 5.5)
"""M83 prior-art test, step 2: from the samples of dest_sample.py, reconstruct the first K characteristic-polynomial
coefficients e_k(t) of each function on V9 as rational functions of t (interpolation + rational reconstruction mod p,
checked on held-out points), and read off, at every irreducible factor q of their denominators (a point of the line,
over F_p-bar, where some sheet of that function goes to infinity), the number m of sheets with a pole and their
total pole order: with s_k = v_q(e_k) (s_0 = 0), m = the first k where min_k s_k is attained (valuations of the
sheets sorted; generic linear forms, no cancellation assumed; m >= K flagged).
With --low (samples of dest_sample.py in M83_MODE=low: the coefficients c_0..c_(K-1) from the constant term up):
the same reading for ZEROS of the function: s'_k = v_q(c_k) - v_q(c_0), m = the first k where min s'_k is attained =
the number of sheets on which the function tends to 0 at q, and their total zero order; the places are the factors of
the numerator of c_0 (the norm) not shared with ... (all factors of num(c_0) and of the denominators are listed).
usage: recon.py SAMPLES.npz P a,b,c,d [HOLD=40] [MARGIN=10] [--low]"""
import sys
LOWM = '--low' in sys.argv
if LOWM:
    sys.argv.remove('--low')
import numpy as np
from flint import nmod_poly
Z = np.load(sys.argv[1]); P = int(sys.argv[2]); LINE = [int(x) for x in sys.argv[3].split(',')]
HOLD = int(sys.argv[4]) if len(sys.argv) > 4 else 40
MARGIN = int(sys.argv[5]) if len(sys.argv) > 5 else 10
ts = [int(x) for x in Z['t']]
EL = [k for k in Z.files if k not in ('t', 'bad_t', 'bad_v')]
n_all = len(ts); n = n_all - HOLD
tr, th = ts[:n], ts[n:]

def tree(xs):
    lv = [[nmod_poly([(-x) % P, 1], P) for x in xs]]
    while len(lv[-1]) > 1:
        a = lv[-1]
        lv.append([a[i] * a[i + 1] if i + 1 < len(a) else a[i] for i in range(0, len(a), 2)])
    return lv
TR = tree(tr); M = TR[-1][0]
dM = M.derivative()
w = [pow(int(dM(x)), -1, P) for x in tr]

def interp(ys):
    cur = [nmod_poly([ys[i] * w[i] % P], P) for i in range(len(ys))]
    for lvl in range(len(TR) - 1):
        a, ms = cur, TR[lvl]
        nxt = []
        for i in range(0, len(a), 2):
            if i + 1 < len(a):
                nxt.append(a[i] * ms[i + 1] + a[i + 1] * ms[i])
            else:
                nxt.append(a[i])
        cur = nxt
    return cur[0]

def ratrec(f, m, dden):
    r0, r1 = m, f
    s0, s1 = nmod_poly([0], P), nmod_poly([1], P)
    while r1.degree() >= m.degree() - dden:
        q, rr = divmod(r0, r1)
        r0, r1 = r1, rr
        s0, s1 = s1, s0 - q * s1
    return r1, s1

def hull_slopes(pts):
    """lower convex hull of (k, s_k); returns [(slope, length)] from the left"""
    pts = [(k, v) for k, v in pts if v < 10 ** 8]
    h = []
    for p_ in pts:
        while len(h) >= 2 and (h[-1][1] - h[-2][1]) * (p_[0] - h[-2][0]) >= (p_[1] - h[-2][1]) * (h[-1][0] - h[-2][0]):
            h.pop()
        h.append(p_)
    return [(round((b[1] - a[1]) / (b[0] - a[0]), 3), b[0] - a[0]) for a, b in zip(h, h[1:])]


def val(f, q):
    if f.is_zero():
        return 10 ** 9
    v = 0
    while True:
        a, b = divmod(f, q)
        if not b.is_zero():
            return v
        f = a; v += 1

guard = {'h0': nmod_poly([LINE[0], LINE[1]], P), 'g0': nmod_poly([LINE[2], LINE[3]], P),
         '8h0+g0': nmod_poly([(8 * LINE[0] + LINE[2]) % P, (8 * LINE[1] + LINE[3]) % P], P)}
def label(q):
    for k, g in guard.items():
        if g.degree() >= 1 and (g % q).is_zero():
            return 'guard ' + k
    if q.degree() == 1:
        c = q.coeffs(); r = (-int(c[0]) * pow(int(c[1]), -1, P)) % P
        h0 = (LINE[0] + LINE[1] * r) % P; g0 = (LINE[2] + LINE[3] * r) % P
        return 't=%d (h0,g0)=(%d,%d)' % (r, h0, g0)
    return 'deg %d' % q.degree()

summary = {}
for e in EL:
    Y = Z[e]
    K = Y.shape[1]
    nums, dens, ok = [], [], True
    for k in range(K):
        f = interp([int(y) for y in Y[:n, k]])
        num, den = ratrec(f, M, (n - MARGIN) // 2)
        lc = pow(int(den.coeffs()[-1]), -1, P); num = num * lc; den = den * lc
        if den.degree() < 0 or num.degree() + den.degree() + MARGIN > n:
            ok = False; print('%s e_%d: NOT reconstructed (deg num %d, deg den %d, n %d)' % (e, k + 1, num.degree(), den.degree(), n)); break
        for x, y in zip(th, Y[n:, k]):
            if (int(num(x)) - int(y) * int(den(x))) % P:
                ok = False
        if not ok:
            print('%s e_%d: FAILED the held-out check' % (e, k + 1)); break
        nums.append(num); dens.append(den)
    if not ok:
        continue
    D = dens[0]
    for dd in dens[1:]:
        D = D * dd // D.gcd(dd)
    if LOWM:
        D = D * nums[0] // D.gcd(nums[0])          # zeros of the norm c_0 as well
    c, fac = D.factor() if D.degree() > 0 else (1, [])
    rows = []
    for q, mult in fac:
        if LOWM:
            v0 = val(nums[0], q) - val(dens[0], q)
            s = [val(nums[k], q) - val(dens[k], q) - v0 for k in range(K)]
            mn = min(s); m = s.index(mn)
            rows.append((label(q), q.degree(), 'zeros', m, -mn, 'm>=K?' if m == K - 1 else '',
                         [sl for sl in hull_slopes(list(enumerate(s))) if sl[0] < 0][:6]))
            continue
        s = [0] + [val(nums[k], q) - val(dens[k], q) for k in range(K)]
        mn = min(s); m = s.index(mn)
        rows.append((label(q), q.degree(), m, -mn, 'm>=K?' if m == K else '',
                     [sl for sl in hull_slopes(list(enumerate(s))) if sl[0] < 0][:6]))
    degs = [(nm.degree(), dn.degree()) for nm, dn in zip(nums, dens)]
    summary[e] = rows
    print('%-8s deg(num, den) of e_1, e_K: %s %s; denominator degree %d; poles (place, deg, #sheets, total order):'
          % (e, degs[0], degs[-1], D.degree()))
    for r in sorted(rows, key=lambda r: (r[0].startswith('guard'), r[0])):
        print('    ', r)
