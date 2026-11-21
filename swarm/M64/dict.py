"""M64: the dictionary line model (M31 qexp) <-> jet model (M63), checked exactly on the un-normalised raw rows.

Claims checked for every stage w = 5..L ((h0, g0, s0) symbolic, over Q):
 (C1) the top unknowns a_(w-3), ni_(w-3), s_(w-4) occur only in the rows D[i,0,l] (axis exponent j = 0), linearly, with
      parameter-only coefficients;
 (C2) these coefficients are EXACTLY  (-1)^l * 2 W0 * [x^i y^l] d_y E(P),  where P(x,y) z is the jet-side
      second-generation column of the corresponding combination of M63's directions,
          G  -> 8 s kap Re zeta^N,  SH -> 8 (2h+s) kap Re zeta^N,  SB -> -g kap x^N   (N = w-5, kap = (w-2)(w-3)(w-4)),
          d/da = -G/(w-2),  d/dni = (2 SB - SH - G)/(w-2),  d/ds = -2 (SH - SB)/((w-3)(w-2)),
      and E(P) is the solution of Delta_2 E = P that vanishes on the symmetry line y = 0 (even in y);
      W0 = W(0) is read from the engine (no fitted constant).
 (C3) one dependent column: (w-3) s0 [s_(w-4)] = 2 h0 [a_(w-3)] + s0 [ni_(w-3)].
Then the nr_(w-3) and s_(w-5) columns are printed (un-normalised) for the T- and D-rows.
usage (repository root): swarm/sw run M64 swarm/M64/dict.py [L=10]
"""
import sys, os, time, re
from fractions import Fraction
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m64lib import QEngRaw, lshow, ladd, lscale, lmul

L = int(sys.argv[1]) if len(sys.argv) > 1 else 10
t0 = time.time()
E = QEngRaw(L, 'sym', 'sym', 'sym', verbose=False)
W0 = {}
for w in range(5, L + 1):
    res, ls = E.solve_stage(w)
    c = res['W'][0].get((0, 0, 0))
    W0[w] = E.laurent(E.canon(c))
    print('stage %d built (%.1fs): %d raw rows, c-jet pivot rows %s; W(0) = %s' % (
        w, time.time() - t0, len(E.rawrows[w]), [(u, lab) for u, lab, cf in E.cpiv[w]], lshow(W0[w])), flush=True)

H1, G1, S1 = {(1, 0, 0): Fraction(1)}, {(0, 1, 0): Fraction(1)}, {(0, 0, 1): Fraction(1)}


def re_im(n):
    """Re, Im of (x + i y)^n as dicts {(i, l): int}"""
    R, I = {}, {}
    for l in range(n + 1):
        cf = comb(n, l) * (1 if l % 4 in (0, 1) else -1)
        (R if l % 2 == 0 else I)[(n - l, l)] = cf
    return R, I


def dirichlet_dy(P):
    """P: {(i, l): Fraction} even in y. Returns d_y E as {(i, l): Fraction}, Delta_2 E = P, E(x, 0) = 0, E even in y."""
    maxl = max(l for i, l in P) if P else 0
    Pj = {}
    for (i, l), c in P.items():
        assert l % 2 == 0
        Pj.setdefault(l // 2, {})[i] = Fraction(c)
    def d2(e):
        return {i - 2: c * i * (i - 1) for i, c in e.items() if i >= 2}
    def sub(a, b):
        out = dict(a)
        for i, c in b.items():
            out[i] = out.get(i, Fraction(0)) - c
        return {i: c for i, c in out.items() if c}
    e = {1: {i: c / 2 for i, c in Pj.get(0, {}).items()}}
    j = 1
    while True:
        nxt = sub(Pj.get(j, {}), d2(e[j]))
        if not nxt and j > maxl // 2:
            break
        e[j + 1] = {i: c / ((2 * j + 2) * (2 * j + 1)) for i, c in nxt.items()}
        j += 1
    out = {}
    for j, ej in e.items():
        for i, c in ej.items():
            if c:
                out[(i, 2 * j - 1)] = c * 2 * j
    return out


def rowkey(lab):
    m = re.match(r'([TD])\[(\d+),(\d+),(\d+)\]', lab)
    return m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))


allok = True
for w in range(5, L + 1):
    n = w - 3
    N = w - 5
    kap = Fraction((w - 2) * (w - 3) * (w - 4))
    av, niv, sv = 'a%dv' % n, 'ni%d' % n, 's%dv' % (w - 4)
    R, _ = re_im(N)
    dER = dirichlet_dy(R)
    dEX = dirichlet_dy({(N, 0): 1})
    rows = E.rawrows[w]
    print('\n=== stage %d: N = %d, columns %s %s %s ===' % (w, N, av, niv, sv))
    ok1 = ok2 = ok3 = True
    nrows = 0
    for lab in sorted(rows, key=lambda q: (rowkey(q)[2], q)):
        f = rows[lab]
        kind, i, j, l = rowkey(lab)
        cs = {}
        for v in (av, niv, sv):
            c = E.coef(f, v) if v in E.ix else None
            cs[v] = None if c is None else E.laurent(E.canon(c))
            if c is not None and cs[v] is None:
                ok1 = False
                print('   %s: %s coefficient is jet-dependent' % (lab, v))
        present = any(cs[v] for v in cs)
        if not (kind == 'D' and j == 0):
            if present:
                ok1 = False
                print('   (C1) FAILS: %s has %s' % (lab, {v: lshow(c) for v, c in cs.items() if c}))
            continue
        nrows += 1
        sgn = Fraction(-1) ** l
        two_w0 = lscale(W0[w], 2 * sgn)
        eR = dER.get((i, l), Fraction(0))
        eX = dEX.get((i, l), Fraction(0))
        # jet-side columns (as laurent dicts in h, g, s)
        pa = lscale(S1, -8 * kap / (w - 2) * eR)
        pni = ladd(lscale(G1, -2 * kap / (w - 2) * eX), ladd(lscale(H1, 1), S1), -16 * kap / (w - 2) * eR)
        ps = ladd(lscale(ladd(lscale(H1, 2), S1), -16 * kap / ((w - 3) * (w - 2)) * eR),
                  lscale(G1, -2 * kap / ((w - 3) * (w - 2)) * eX))
        pred = {av: lmul(two_w0, pa), niv: lmul(two_w0, pni), sv: lmul(two_w0, ps)}
        for v in (av, niv, sv):
            got = cs[v] or {}
            if got != pred[v]:
                ok2 = False
                print('   (C2) FAILS %s %s: got %s, predicted %s' % (lab, v, lshow(got), lshow(pred[v])))
        # (C3)
        dep = ladd(lmul(cs[sv] or {}, lscale(S1, n)), ladd(lmul(cs[av] or {}, lscale(H1, 2)), lmul(cs[niv] or {}, S1)), -1)
        if dep:
            ok3 = False
        print('   %-9s a: %-28s ni: %-52s s: %s' % (lab, lshow(cs[av] or {}), lshow(cs[niv] or {}), lshow(cs[sv] or {})))
    print('   stage %d: (C1) %s, (C2) %s on %d rows x 3 columns, (C3) %s' % (w, ok1, ok2, nrows, ok3))
    allok = allok and ok1 and ok2 and ok3
    # nr and s_(w-5) columns
    nrv, s5 = 'nr%d' % n, 's%dv' % (w - 5)
    for lab in sorted(rows, key=lambda q: (rowkey(q)[2], q)):
        f = rows[lab]
        out = []
        for v in (nrv, s5):
            if v not in E.ix or f.degrees()[E.ix[v]] == 0:
                continue
            if f.degrees()[E.ix[v]] > 1:
                out.append('%s: degree %d' % (v, f.degrees()[E.ix[v]]))
                continue
            c = E.canon(E.coef(f, v))
            la = E.laurent(c, extra=('nr2',))
            out.append('%s: %s' % (v, lshow(la, ('h', 'g', 's', 'nr2')) if la is not None else 'jet-dependent (%d terms)' % len(c)))
        if out:
            print('      %-9s %s' % (lab, ';  '.join(out)))
print('\nALL (C1)-(C3) for stages 5..%d: %s   (%.1fs)' % (L, allok, time.time() - t0))
