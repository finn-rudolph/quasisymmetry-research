"""M101 prior-art check, test 2: M96's stratified Cramer rule on the face s = 0 (R11 I87), exact mod p at the Galois
orbits of invariant stage-9 jets over slices (h, g, 0), M40's engine through M63's m63lib (chart A: q != 0) and M96's
m96lib, both unchanged.

At s = 0, v(y) = q (1, -1). For kappa in the left kernel K of C (C, c_P, c_u, F1..F5 as in m96lib) this prints and
tests at every orbit of degree <= maxdeg:
  (a) kappa_500 = kappa_320 = kappa_140 = 0; d31 := kappa_311 - kappa_131 (I87's t-term is 13440 h t d31);
      r302 := kappa_302 - 3 kappa_122 + 8 h kappa_311 (M96's relation at s = 0); whether kappa_311, kappa_122 vanish;
  (b) phi := kappa^T R (R as in M96 theorem.md Sec. 0) kills every column of the stage-10 matrix A (free + level 9),
      and phi(b) = q (kappa.c_P - kappa.c_u)   [the re-centring identity read through kappa];
  (c) q (kappa.c_P - kappa.c_u) = 5 k104 F1 + 4 k113 F2 + 3 k122 F3 + 2 k311 F4 + 3 r302 G,  G = [x^3 z^3](Phi_6)
      (an identity of coefficients; with d31 = 0 it is phi(b) written in F1..F4, G), and whether the G-term vanishes;
  (d) the family: at e7_0 = t1, at e7_0 = t2 (other free coordinates 0) and at a random point of the free family:
      the same K, the same S = K [c_P, c_u], the same rank M (Pi constant on the family); the change of kappa.c_u
      against I87's prediction -13440 h (t2 - t1) d31.
Strata: rank S = 2; H (rank S = 1); E_A (S (1, -1)^T = 0).
usage (repository root): swarm/sw run M101 swarm/M101/prior/s0_cramer.py p maxdeg h g [h g ...]
Exit 0 iff (a: kappa = 0 on 500, 320, 140), (b), (c) and (d) hold, with rank C = 26 and dim K = 2, at every orbit tested.
Last updated 2026-11-26 13:05 by the prior-art checker of M101 (Claude Opus 5.5)
"""
import sys, os, time, random
sys.path.insert(0, os.path.join(os.getcwd(), 'swarm', 'M96'))
import m96lib as m  # noqa: E402
from m96lib import L, mp, dot  # noqa: E402

p = int(sys.argv[1])
maxdeg = int(sys.argv[2])
hg = [int(x) % p for x in sys.argv[3:]]
pts = [(hg[2 * i], hg[2 * i + 1]) for i in range(len(hg) // 2)]
t0 = time.time()
rnd = random.Random(101)
tot = dict(slices=0, orbits=0, jets=0, ok=0, H=0, EA=0, d31=0, r302=0, k311=0, k122=0, Gterm=0)
for (h, g) in pts:
    try:
        sl = L.Slice(p, str(h), str(g), '0', verbose=True)
    except Exception as ex:                                   # noqa: BLE001
        print('slice (%d,%d,0) p=%d: no slice (%s)' % (h, g, p, str(ex)[:80]), flush=True)
        continue
    if sl.status != 'ok':
        print('slice (%d,%d,0) p=%d: %s' % (h, g, p, sl.status), flush=True)
        continue
    assert 'e7_0' in sl.free, sl.free
    cx = m.Ctx(sl)
    tot['slices'] += 1
    for ob in sorted(sl.orbits, key=lambda o: o.deg):
        if ob.deg > maxdeg or ob.coords is None:
            continue
        K = ob.K
        hh = K(cx.hh)
        J = cx.jet(ob)
        F, S, Lm, Kc, idx, q = J['F'], J['S'], J['Lm'], J['Kc'], J['idx'], J['q']
        A, b, n10, row10 = J['A'], J['b'], cx.n10, cx.row10
        G = b[row10[(3, 0, 3)]]
        a0 = d31 = r302 = k311z = k122z = True
        b_ok = c_ok = True
        gterm = []
        for k in Kc:
            a0 &= k[idx['500']].is_zero() and k[idx['320']].is_zero() and k[idx['140']].is_zero()
            x31 = k[idx['311']] - k[idx['131']]
            x302 = k[idx['302']] - K(3) * k[idx['122']] + K(8) * hh * k[idx['311']]
            d31 &= x31.is_zero(); r302 &= x302.is_zero()
            k311z &= k[idx['311']].is_zero(); k122z &= k[idx['122']].is_zero()
            # phi = kappa^T R on the 12 rows of Phi_6: (R Phi)_(9:abc) = (c+1) [Phi]_(a,b,c+1)
            phi = [K(0)] * n10
            for lab9, i in idx.items():
                a_, b_, c_ = (int(t) for t in lab9)
                if (a_, b_, c_ + 1) in row10:
                    phi[row10[(a_, b_, c_ + 1)]] += K(c_ + 1) * k[i]
            kP = dot(k, [r[J['iP']] for r in J['mat']], K)
            ku = dot(k, [r[J['iu']] for r in J['mat']], K)
            lhs = q * (kP - ku)
            b_ok &= all(dot(phi, [A[r][j] for r in range(n10)], K).is_zero() for j in range(len(A[0])))
            b_ok &= (dot(phi, b, K) - lhs).is_zero()
            rhs = (K(5) * k[idx['104']] * F[0] + K(4) * k[idx['113']] * F[1] + K(3) * k[idx['122']] * F[2]
                   + K(2) * k[idx['311']] * F[3] + K(3) * x302 * G)
            c_ok &= (lhs - rhs).is_zero()
            gterm.append((K(3) * x302 * G).is_zero())
        # (d) the family
        t1, t2 = rnd.randrange(1, p), rnd.randrange(1, p)
        fams = [{'e7_0': t1}, {'e7_0': t2}, {n: rnd.randrange(1, p) for n in sl.free}]
        Js = [cx.jet(ob, free_vals=fv, with_F=False) for fv in fams]
        d_ok = all(len(J2['Kc']) == len(Kc)
                   and all((x - y).is_zero() for k1, k2 in zip(Kc, J2['Kc']) for x, y in zip(k1, k2))
                   and all((x - y).is_zero() for r1, r2 in zip(S, J2['S']) for x, y in zip(r1, r2))
                   and J2['rkM'] == J['rkM'] for J2 in Js)
        dku = [(Js[1]['S'][j][1] - Js[0]['S'][j][1]) for j in range(len(Kc))]
        pred = [K(-13440) * hh * K(t2 - t1) * (k[idx['311']] - k[idx['131']]) for k in Kc]
        i87 = all((x - y).is_zero() for x, y in zip(dku, pred))
        onH = J['rkS'] < 2
        Sv1 = [S[j][0] - S[j][1] for j in range(len(Kc))]
        inEA = all(x.is_zero() for x in Sv1)
        good = a0 and b_ok and c_ok and d_ok and J['LA_ok'] and J['rkC'] == 26 and len(Kc) == 2
        tot['orbits'] += 1; tot['jets'] += ob.deg; tot['ok'] += good
        tot['H'] += onH; tot['EA'] += inEA
        tot['d31'] += d31; tot['r302'] += r302; tot['k311'] += k311z; tot['k122'] += k122z; tot['Gterm'] += all(gterm)
        print('  orbit deg %3d: rank C %d, dim K %d, rank M %d, rank S %d, rank L %d%s%s | (a) kappa_500,320,140 = 0: %s; '
              'kappa_311 = kappa_131: %s; kappa_302 = 3 kappa_122 - 8h kappa_311: %s; kappa_311 = 0: %s; kappa_122 = 0: %s'
              ' | (b) phi A = 0, phi b = q(kc_P - kc_u): %s | (c) F-form: %s, G-term zero: %s | (d) K, S, rank M constant '
              'on the family (e7_0 = %d, %d, random): %s; I87 prediction for d(kappa.c_u): %s | LA_ok %s; F zero: %s; '
              'G zero: %s'
              % (ob.deg, J['rkC'], len(Kc), J['rkM'], J['rkS'], J['rkL'], ' H' if onH else '', ' E_A' if inEA else '',
                 a0, d31, r302, k311z, k122z, b_ok, c_ok, all(gterm), t1, t2, d_ok, i87, J['LA_ok'],
                 ''.join('Z' if x.is_zero() else '.' for x in F), G.is_zero()), flush=True)
    print('slice (%d,%d,0) p=%d done (%.0fs)' % (h, g, p, time.time() - t0), flush=True)
print('TOTAL: %d slices, %d orbits, %d jets; all checks with rank C = 26, dim K = 2 hold at %d orbits; on H %d, in E_A %d; '
      'kappa_311 = kappa_131 at %d, the kappa_302 relation at %d, kappa_311 = 0 at %d, kappa_122 = 0 at %d, '
      'G-term zero at %d orbits' % (tot['slices'], tot['orbits'], tot['jets'], tot['ok'], tot['H'], tot['EA'],
                                    tot['d31'], tot['r302'], tot['k311'], tot['k122'], tot['Gterm']))
print('done (%.1fs)' % (time.time() - t0))
sys.exit(0 if tot['ok'] == tot['orbits'] and tot['orbits'] > 0 else 3)
