"""M96 e2: the stratified Cramer rule  S(y) v(y) = L(y) (F1..F4)(y)  (theorem.md, Theorem 1) at the Galois orbits of
invariant stage-9 jets over slices (h, g, s) mod p; exact mod p, M40's engine through M63's m63lib.

At every orbit of degree <= maxdeg:
  Kc = left kernel of C (dimension 2 where rank C = 26); for kappa in Kc:
  (a) kappa = 0 on the stage-9 rows 500, 320, 140; kappa_311 = kappa_131; kappa_302 = 3 kappa_122 - 8 (h+2s) kappa_311;
  (b) (kappa.c_P) v_P + (kappa.c_u) v_u = 5 kappa_104 F1 + 4 kappa_113 F2 + 3 kappa_122 F3 + 2 kappa_311 F4;
  (c) at a random point of the free family: the same left kernel of C, the same S, the same rank of M (Lemma 2);
  strata: rank S = 2 (rigid), rank S = 1 (H; then a^T S = 0 gives mu = a^T L with mu.F = 0, and the other row gives
  sigma = (row of S).v = (row of L).F), S v = 0 (E_T; then L F = 0).
Slices: either "h g s" or a list file with one "h g s" per line, or "line h g s dh dg ds n" (n points t = 0..n-1).
One summary line per slice; a detail line for every orbit on H.
usage (repository root): swarm/sw run M96 swarm/M96/e2_cramer.py p maxdeg h g s | p maxdeg line h g s dh dg ds n [t0]
Last updated 2026-11-26 09:15 by M96 (Claude Fable 5.2)
"""
import sys, os, time, random
sys.path.insert(0, os.path.join(os.getcwd(), 'swarm', 'M96'))
import m96lib as m  # noqa: E402
from m96lib import L, mp, dot  # noqa: E402

p = int(sys.argv[1])
maxdeg = int(sys.argv[2])
if sys.argv[3] == 'line':
    h0, g0, s0, dh, dg, ds, n = [int(x) for x in sys.argv[4:11]]
    tstart = int(sys.argv[11]) if len(sys.argv) > 11 else 0
    pts = [((h0 + t * dh) % p, (g0 + t * dg) % p, (s0 + t * ds) % p) for t in range(tstart, tstart + n)]
else:
    pts = [tuple(int(x) % p for x in sys.argv[3:6])]
t0 = time.time()
rnd = random.Random(96)
tot = dict(slices=0, orbits=0, jets=0, ok=0, H=0, ET=0, bad=0)
for (h, g, s) in pts:
    if h == 0 or g == 0 or s == 0:
        print('slice (%d,%d,%d) p=%d: on a guard plane, skipped' % (h, g, s, p)); continue
    try:
        sl = L.Slice(p, str(h), str(g), str(s), verbose=False)
    except Exception as ex:                                   # noqa: BLE001
        print('slice (%d,%d,%d) p=%d: no slice (%s)' % (h, g, s, p, str(ex)[:80]), flush=True); tot['bad'] += 1
        continue
    if sl.status != 'ok':
        print('slice (%d,%d,%d) p=%d: %s' % (h, g, s, p, sl.status), flush=True); tot['bad'] += 1
        continue
    cx = m.Ctx(sl)
    tot['slices'] += 1
    line = []
    for ob in sorted(sl.orbits, key=lambda o: o.deg):
        if ob.deg > maxdeg or ob.coords is None:
            continue
        K = ob.K
        J = cx.jet(ob)
        F, v, S, Lm, Kc, idx = J['F'], J['v'], J['S'], J['Lm'], J['Kc'], J['idx']
        a_ok = all(k[idx['500']].is_zero() and k[idx['320']].is_zero() and k[idx['140']].is_zero()
                   and (k[idx['311']] - k[idx['131']]).is_zero()
                   and (k[idx['302']] - K(3) * k[idx['122']] + K(8 * (cx.hh + 2 * cx.ss)) * k[idx['311']]).is_zero()
                   for k in Kc)
        Sv = [S[j][0] * v[0] + S[j][1] * v[1] for j in range(len(Kc))]
        LF = [dot(Lm[j], F[:4], K) for j in range(len(Kc))]
        b_ok = all((x - y).is_zero() for x, y in zip(Sv, LF))
        # (c) Lemma 2 (iii) at a random point of the free family: the same left kernel, the same S, the same L
        fv = {n: rnd.randrange(1, p) for n in sl.free}
        J2 = cx.jet(ob, free_vals=fv, with_F=False)
        c_ok = (len(J2['Kc']) == len(Kc)
                and all((x - y).is_zero() for k1, k2 in zip(Kc, J2['Kc']) for x, y in zip(k1, k2))
                and all((x - y).is_zero() for r1, r2 in zip(S, J2['S']) for x, y in zip(r1, r2))
                and J2['rkM'] == J['rkM'])
        good = a_ok and b_ok and c_ok and J['LA_ok'] and J['rkC'] == 26 and len(Kc) == 2
        tot['orbits'] += 1; tot['jets'] += ob.deg; tot['ok'] += good
        onH = J['rkS'] < 2
        inET = all(x.is_zero() for x in Sv)
        line.append('%d%s%s' % (ob.deg, 'H' if onH else '', 'E' if inET else '') + ('' if good else '!FAIL'))
        if onH or not good:
            tot['H'] += onH; tot['ET'] += inET
            msg = ('   orbit deg %d: rank C %d, rank M %d, rank S %d, rank L %d; (a) %s; S v = L F: %s; fibre-independent: %s; F zero: %s'
                   % (ob.deg, J['rkC'], J['rkM'], J['rkS'], J['rkL'], a_ok, b_ok, c_ok,
                      ''.join('Z' if x.is_zero() else '.' for x in F)))
            if onH and J['rkS'] == 1 and ob.deg == 1:
                # a^T S = 0
                St = [list(r) for r in zip(*S)]
                ak, _ = mp.kernel_K(St, K)
                a = ak[0]
                mu = [a[0] * Lm[0][i] + a[1] * Lm[1][i] for i in range(4)]
                j1 = 0 if not (S[0][0].is_zero() and S[0][1].is_zero()) else 1
                sig = Sv[j1]
                msg += ('\n      H: mu = a^T L = (%s), mu.F = %s; sigma = (row of S).v = %s = (row of L).F = %s; '
                        'v in Pi: %s; F = (%s); g s = %s'
                        % (', '.join(L.kstr(x, p) for x in mu), L.kstr(dot(mu, F[:4], K), p), L.kstr(sig, p),
                           L.kstr(LF[j1], p), inET, ', '.join(L.kstr(x, p) for x in F), L.kstr(J['gs'], p)))
            print('slice (%d,%d,%d) p=%d' % (h, g, s, p)); print(msg, flush=True)
    print('slice (%d,%d,%d) p=%d: orbits (degree, H = rank S < 2, E = S v = 0): %s  (%.0fs)'
          % (h, g, s, p, ' '.join(line), time.time() - t0), flush=True)
print('TOTAL: %d slices (%d unusable), %d orbits, %d jets; identities (a), (b), (c) with rank C = 26 hold at %d orbits; '
      'on H: %d orbits; in E_T: %d' % (tot['slices'], tot['bad'], tot['orbits'], tot['jets'], tot['ok'], tot['H'], tot['ET']))
print('done (%.1fs)' % (time.time() - t0))
sys.exit(0 if tot['ok'] == tot['orbits'] else 3)
