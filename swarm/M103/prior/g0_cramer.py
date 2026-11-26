"""M103 prior-art check (R11 I85): M96's stratified Cramer rule on the wall g = 0, exact mod p at the (AX0) stage-9 jets
over F_p-rational points (h, s) of M48's exceptional curve, M40's engine at (h, 0, s) through M63's m63lib and M96's
m96lib (both unchanged; the slice is built here because m63lib.Slice has no kappa_6 guard).

The slice: M40's stage-9 model at (h, 0, s), m40_red.reduce_even (constant pivots), the guard kappa_6 != 0
(zz kappa_6 = 1; 68342c39: kappa_6 = 30 g'(x0), (AX0)'s simple zero), msolve. Free coordinates as reduce_even finds
them (at g = 0 they include e7_1, the chain direction k0 of 68342c39).

At g = 0, v(y) = w (1, -1) with w = q + 4hs (= -2 e3_3, 176699ef). For kappa in the left kernel K of C (C, c_P, c_u,
F1..F5 as in m96lib) at every orbit:
  (a) kappa_500 = kappa_320 = kappa_140 = 0; kappa_311 = kappa_131; kappa_302 = 3 kappa_122 - 8 (h + 2s) kappa_311;
  (b) phi := kappa^T R kills every column of the stage-10 matrix A (free + level 9), and phi(b) = w (kappa.c_P - kappa.c_u)
      [the re-centring identity read through kappa];
  (c) w (kappa.c_P - kappa.c_u) = 5 k104 F1 + 4 k113 F2 + 3 k122 F3 + 2 k311 F4   [I85's identity];
  (d) the family: K, S = K [c_P, c_u] and rank M are the same at e7_1 = t (other free 0), at e7_4 = t if e7_4 is free,
      and at a random point of the free family;
  (e) (LK) at g = 0: dim of the left kernel of A (12 x #columns); which of l1..l5 and of e_[x^5 z] lie in it; whether it
      equals span(l1..l5) or span(l1..l5, e_[x^5 z]);
  (f) w = -2 e3_3; rank S, rank L; (1, -1) in Pi (S (1, -1)^T = 0); F1..F4 zero pattern.
usage (repository root): swarm/sw run M103 swarm/M103/prior/g0_cramer.py p h:s[,h:s...]
Exit 0 iff (a)-(d) hold with rank C = 26 and dim K = 2 at every orbit tested and at least one orbit was tested.
Last updated 2026-11-26 14:18 by the prior-art checker of M103 (Claude Opus 5.5)
"""
import sys, os, time, random
from fractions import Fraction
sys.path.insert(0, os.path.join(os.getcwd(), 'swarm', 'M96'))
import m96lib as m  # noqa: E402
from m96lib import L, mp, dot  # noqa: E402

p = int(sys.argv[1])
PTS = [tuple(int(x) for x in t.split(':')) for t in sys.argv[2].split(',')]
M9 = L.Model(p, 9, verbose=False)
M10 = L.Model(p, 10, verbose=False)


class Slice0(L.Slice):
    """L.Slice at (h, 0, s) with the guard kappa_6 != 0 (models built once per prime)"""

    def __init__(self, p, h, s):
        self.p = p
        self.hgs = (Fraction(h), Fraction(0), Fraction(s))
        h, g, s = self.hgs
        self.M9, self.M10 = M9, M10
        self.B = M9.build(h, g, s, verbose=False, extra_vars=['zz'])
        self.B10 = M10.build(h, g, s, verbose=False)
        assert M10.validate(self.B10, verbose=False)
        self.Rd = L.m40_red.reduce_even(self.B, verbose=False)
        G = self.B['gens']
        esub = self.Rd['esub']
        self.q = 2 * L.m40_red.compose(self.B['extras']['u2_200'], esub)
        self.r = 2 * L.m40_red.compose(self.B['extras']['u1_200'], esub)
        e3 = {n: L.m40_red.compose(G[n], esub) for n in ('e3_0', 'e3_2', 'e3_3')}
        hp, sp_ = int(L.modp(h, p)), int(L.modp(s, p))
        kap = -120 * (3 * e3['e3_0'] - e3['e3_2'] + 2 * (hp - sp_) * e3['e3_3'] + hp * hp * (hp - sp_))
        self.e33 = e3['e3_3']
        self.chart = 'kappa6'
        polys, vs = list(self.Rd['inv']) + [G['zz'] * kap - 1], self.Rd['ev'] + ['zz']
        path = os.path.join(L.WORK, 'g0_%d.ms' % os.getpid())
        self.status, self.orbits = mp.solve_points(polys, vs, p, path, threads=2)
        for x in os.listdir(L.WORK):
            if x.startswith('g0_%d.' % os.getpid()):
                os.remove(os.path.join(L.WORK, x))
        self.free = list(self.Rd['free'])
        self.e9 = [n for n in M10.enames if n.startswith('e9_')]
        self.names9 = [n for n in self.B['names'] if n.startswith('e')]
        self.names10 = self.B10['names']
        self.eqs10 = [(tuple(int(x) for x in mon), f) for stg, mon, f in self.B10['inv'] if stg == 10]
        self.mons10 = [mm for mm, f in self.eqs10]


t0 = time.time()
rnd = random.Random(103)
tot = dict(slices=0, orbits=0, jets=0, ok=0, H=0, P=0, V=0, LK=0)
lk_summary = {}
for (h, s) in PTS:
    sl = Slice0(p, h, s)
    if sl.status != 'ok':
        print('slice (%d,0,%d) p=%d: %s' % (h, s, p, sl.status), flush=True)
        continue
    cx = m.Ctx(sl)
    tot['slices'] += 1
    print('slice (%d,0,%d) p=%d: %d orbits (degrees %s); free %s; ev %d' % (h, s, p, len(sl.orbits),
          sorted(o.deg for o in sl.orbits), sl.free, len(sl.Rd['ev'])), flush=True)
    for ob in sorted(sl.orbits, key=lambda o: o.deg):
        if ob.coords is None:
            print('  orbit deg %d: multiple root, skipped' % ob.deg)
            continue
        K = ob.K
        hh, ss = K(cx.hh), K(cx.ss)
        J = cx.jet(ob)
        F, S, Lm, Kc, idx, q = J['F'], J['S'], J['Lm'], J['Kc'], J['idx'], J['q']
        A, b, n10, row10 = J['A'], J['b'], cx.n10, cx.row10
        w = q + K(4) * hh * ss
        e33 = mp.eval_poly(sl.e33, sl.B['names'], {**J['v0'], 'zz': K(0)}, K)
        w_ok = (w + K(2) * e33).is_zero()
        a_ok = b_ok = c_ok = True
        k311z = all(k[idx['311']].is_zero() for k in Kc)
        tot['k311'] = tot.get('k311', 0) + k311z
        for k in Kc:
            a_ok &= (k[idx['500']].is_zero() and k[idx['320']].is_zero() and k[idx['140']].is_zero()
                     and (k[idx['311']] - k[idx['131']]).is_zero()
                     and (k[idx['302']] - K(3) * k[idx['122']] + K(8) * (hh + K(2) * ss) * k[idx['311']]).is_zero())
            phi = [K(0)] * n10
            for lab9, i in idx.items():
                a_, b_, c_ = (int(t) for t in lab9)
                if (a_, b_, c_ + 1) in row10:
                    phi[row10[(a_, b_, c_ + 1)]] += K(c_ + 1) * k[i]
            kP = dot(k, [r[J['iP']] for r in J['mat']], K)
            ku = dot(k, [r[J['iu']] for r in J['mat']], K)
            lhs = w * (kP - ku)
            b_ok &= all(dot(phi, [A[r][j] for r in range(n10)], K).is_zero() for j in range(len(A[0])))
            b_ok &= (dot(phi, b, K) - lhs).is_zero()
            rhs = (K(5) * k[idx['104']] * F[0] + K(4) * k[idx['113']] * F[1] + K(3) * k[idx['122']] * F[2]
                   + K(2) * k[idx['311']] * F[3])
            c_ok &= (lhs - rhs).is_zero()
        # (d) the family
        fams = []
        if 'e7_1' in sl.free:
            fams.append(('e7_1', {'e7_1': rnd.randrange(1, p)}))
        if 'e7_4' in sl.free:
            fams.append(('e7_4', {'e7_4': rnd.randrange(1, p)}))
        fams.append(('random', {n: rnd.randrange(1, p) for n in sl.free}))
        d_ok = True
        for nm, fv in fams:
            J2 = cx.jet(ob, free_vals=fv, with_F=False)
            d_ok &= (len(J2['Kc']) == len(Kc)
                     and all((x - y).is_zero() for k1, k2 in zip(Kc, J2['Kc']) for x, y in zip(k1, k2))
                     and all((x - y).is_zero() for r1, r2 in zip(S, J2['S']) for x, y in zip(r1, r2))
                     and J2['rkM'] == J['rkM'])
        # (e) (LK) at g = 0
        ncol = len(A[0])
        At = [[A[r][j] for r in range(n10)] for j in range(ncol)]
        LKer, _ = mp.kernel_K(At, K)
        Ls = J['Ls']
        e500 = [K(0)] * n10
        e500[row10[(5, 0, 1)]] = K(1)
        kills = [all(dot(Li, [A[r][j] for r in range(n10)], K).is_zero() for j in range(ncol)) for Li in Ls]
        kill500 = all(A[row10[(5, 0, 1)]][j].is_zero() for j in range(ncol))
        rk5 = mp.rank_K(Ls, K)
        rk6 = mp.rank_K(Ls + [e500], K)
        rkall = mp.rank_K(LKer + Ls, K) if LKer else rk5
        rkall6 = mp.rank_K(LKer + Ls + [e500], K) if LKer else rk6
        lk_desc = ('dim %d; l1..l5 kill A: %s; e_[x^5 z] kills A: %s; left kernel = span(l1..l5): %s; '
                   '= span(l1..l5, e_[x^5 z]): %s' % (len(LKer), ''.join('y' if x else 'n' for x in kills), kill500,
                                                      len(LKer) == rk5 and rkall == rk5,
                                                      len(LKer) == rk6 and rkall6 == rk6))
        lk_summary[lk_desc] = lk_summary.get(lk_desc, 0) + 1
        # (f)
        S1 = [S[j][0] - S[j][1] for j in range(len(Kc))]
        inP = all(x.is_zero() for x in S1)
        onH = J['rkS'] < 2
        good = a_ok and b_ok and c_ok and d_ok and w_ok and J['rkC'] == 26 and len(Kc) == 2
        tot['orbits'] += 1; tot['jets'] += ob.deg; tot['ok'] += good
        tot['H'] += onH; tot['P'] += inP; tot['V'] += w.is_zero()
        print('  orbit deg %d: rank C %d, dim K %d, rank M %d, rank S %d, rank L %d%s | w = q+4hs = %s (= -2 e3_3: %s) | '
              '(a) %s | (b) phi A = 0, phi b = w(kc_P - kc_u): %s | (c) w S(1,-1) = L F: %s | (d) K, S, rank M constant '
              'on the family (%s): %s | (e) LK: %s | (1,-1) in Pi: %s | F zero: %s | kappa_311 = 0 on K: %s'
              % (ob.deg, J['rkC'], len(Kc), J['rkM'], J['rkS'], J['rkL'], ' H' if onH else '',
                 L.kstr(w, p), w_ok, a_ok, b_ok, c_ok, ', '.join(nm for nm, _ in fams), d_ok, lk_desc, inP,
                 ''.join('Z' if x.is_zero() else '.' for x in F), k311z), flush=True)
    print('slice (%d,0,%d) p=%d done (%.0fs)' % (h, s, p, time.time() - t0), flush=True)
print('TOTAL p=%d: %d slices, %d orbits, %d jets; (a)-(d), w = -2 e3_3, rank C = 26, dim K = 2 hold at %d orbits; '
      'on H %d; (1,-1) in Pi %d; w = 0 at %d; kappa_311 = 0 on all of K at %d' % (p, tot['slices'], tot['orbits'],
      tot['jets'], tot['ok'], tot['H'], tot['P'], tot['V'], tot.get('k311', 0)))
print('LK patterns: %s' % lk_summary)
print('done (%.1fs)' % (time.time() - t0))
sys.exit(0 if tot['ok'] == tot['orbits'] and tot['orbits'] > 0 else 3)
