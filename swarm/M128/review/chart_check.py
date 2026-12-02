r"""M128 referee: the quotient chart (X, B, Z) = (k^2, bet^2, k gam bet) checked on the actual input FILES.

For each configuration it parses the chart-(1) and chart-(2) inputs (`_ctl.ms`: N_2..N_12, KC1..KC4, guard;
`_rab.ms`, `_main.ms`, `_kill.ms`) with qslib's strict parser and checks, as exact identities mod p:
  (1) every chart-(2) polynomial f2, pulled back by phi(k, gam, bet, rho) = (k^2, bet^2, k gam bet, rho), equals the
      chart-(1) polynomial f1 times a Laurent monomial in k, gam, bet with coefficient 1 (so on the torus k gam bet != 0:
      f1(x) = 0 <=> f2(phi(x)) = 0);
  (2) the guard rows are k*gam*bet*zg0^4 - 1 and X*B*Z*zg0^4 - 1; the target rows T*zt^4 - 1 with T = sum c_i KC_i in
      chart (1) and T2 = sum c_i KC2_i in chart (2) (c_i recomputed here from the seed as the generator does);
  (3) main = the N-part of ctl and of rab; kill = the KC-part of ctl (same polynomials, same order).
This does not use gen_jobS.to_xbz. phi: torus -> torus is onto with fibres the orbits of
G = {(e_k, e_g, e_b): e_k = e_g e_b} (kernel of the homomorphism of tori; char != 2): elementary, see REVIEW.md.
Usage: python swarm/M128/review/chart_check.py DIR   (DIR holds the 32 inputs, e.g. swarm/M128/cluster/in)
"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from flint import nmod_mpoly_ctx
from qslib import msolve

D = Path(sys.argv[1])
bad = 0


def load(path):
    P = msolve.parse_input(path.read_text(), str(path))
    assert P.report.summary() == 'OK', (path, P.report.summary())
    return P


def mp(ctx, d, p):
    return ctx.from_dict({e: v % p for e, v in d.items()})


def normal(f, ctx):
    """f divided by its largest monomial divisor (term content)."""
    c = f.term_content()
    return f // c


for seed in (7, 13):
    for p in (65537, 65521):
        t1, t2 = 's%d_p%d_K12_g4' % (seed, p), 's%d_p%d_K12_xbz_g4' % (seed, p)
        F = {(ch, kind): load(D / ('%s_%s.ms' % (t, kind))) for ch, t in ((1, t1), (2, t2))
             for kind in ('main', 'rab', 'ctl', 'kill')}
        v1, v2 = F[(1, 'ctl')].variables, F[(2, 'ctl')].variables
        assert v1 == ('k', 'gam', 'bet', 'rho', 'zg0') and v2 == ('X', 'B', 'Z', 'rho', 'zg0'), (v1, v2)
        assert F[(1, 'rab')].variables == v1 + ('zt',) and F[(2, 'rab')].variables == v2 + ('zt',)
        S1 = nmod_mpoly_ctx.get(v1, modulus=p)
        S2 = nmod_mpoly_ctx.get(v2, modulus=p)
        S4 = nmod_mpoly_ctx.get(('k', 'gam', 'bet', 'rho'), modulus=p)
        k, gam, bet, rho = S4.gens()
        z0 = S4.constant(0)
        phi = [k * k, bet * bet, k * gam * bet, rho, z0]
        c1 = [mp(S1, d, p) for d in F[(1, 'ctl')].polys]
        c2 = [mp(S2, d, p) for d in F[(2, 'ctl')].polys]
        n = len(c1)
        assert n == len(c2) == 11, n      # N_2..N_12 (6), KC1..KC4 (4), guard
        # (2) guard rows (last row of ctl)
        zg1 = S1.gens()[4]; zg2 = S2.gens()[4]
        g1 = S1.gens()[0] * S1.gens()[1] * S1.gens()[2] * zg1 ** 4 - 1
        g2 = S2.gens()[0] * S2.gens()[1] * S2.gens()[2] * zg2 ** 4 - 1
        ok_guard = c1[-1] == g1 and c2[-1] == g2
        # (1) pull-backs, rows 0..9 (they do not contain zg0)
        ok_pb = True
        info = []
        for i in range(n - 1):
            a, b = c1[i], c2[i]
            assert a.degrees()[4] == 0 and b.degrees()[4] == 0
            a4 = a.compose(k, gam, bet, rho, z0, ctx=S4)
            b4 = b.compose(*phi, ctx=S4)
            ok = normal(a4, S4) == normal(b4, S4)
            # the ratio monomial (for the record)
            ca, cb = a4.term_content().degrees(), b4.term_content().degrees()
            ok_pb &= ok
            info.append('%s%s' % ('ok' if ok else 'FAIL', '' if ok else '(row %d)' % i))
        # (3) main/kill/rab consistency
        m1 = [mp(S1, d, p) for d in F[(1, 'main')].polys]
        m2 = [mp(S2, d, p) for d in F[(2, 'main')].polys]
        k1 = [mp(S1, d, p) for d in F[(1, 'kill')].polys]
        k2 = [mp(S2, d, p) for d in F[(2, 'kill')].polys]
        ok_parts = (m1 == c1[:6] + [c1[-1]] and m2 == c2[:6] + [c2[-1]] and k1 == c1[6:10] + [c1[-1]]
                    and k2 == c2[6:10] + [c2[-1]])
        # rab: main rows, guard, target
        R1 = nmod_mpoly_ctx.get(v1 + ('zt',), modulus=p)
        R2 = nmod_mpoly_ctx.get(v2 + ('zt',), modulus=p)
        r1 = [mp(R1, d, p) for d in F[(1, 'rab')].polys]
        r2 = [mp(R2, d, p) for d in F[(2, 'rab')].polys]
        crng = random.Random(1000 * seed + 1)
        cint = [crng.randint(1, 10 ** 6) for _ in range(4)]
        def lift(f, R):
            return R.from_dict({tuple(e) + (0,): int(v) for e, v in f.to_dict().items()})
        zt1, zt2 = R1.gens()[5], R2.gens()[5]
        T1 = sum((c * lift(f, R1) for c, f in zip(cint, c1[6:10])), R1.constant(0))
        T2 = sum((c * lift(f, R2) for c, f in zip(cint, c2[6:10])), R2.constant(0))
        ok_rab = (len(r1) == 8 and len(r2) == 8 and r1[:6] == [lift(f, R1) for f in c1[:6]]
                  and r2[:6] == [lift(f, R2) for f in c2[:6]] and r1[6] == lift(c1[-1], R1) and r2[6] == lift(c2[-1], R2)
                  and r1[7] == T1 * zt1 ** 4 - 1 and r2[7] == T2 * zt2 ** 4 - 1)
        allok = ok_guard and ok_pb and ok_parts and ok_rab
        bad += not allok
        print('%s / %s: pull-back of N_2..N_12, KC1..KC4: %s; guards %s; main/kill = parts of ctl %s; rab = main + '
              'guard + (sum c_i KC_i) zt^4 - 1 with c = %s: %s  => %s'
              % (t1, t2, ' '.join(info), ok_guard, ok_parts, cint, ok_rab, 'OK' if allok else 'FAILED'))
print('VERDICT:', 'all configurations OK' if not bad else '%d configurations FAILED' % bad)
sys.exit(1 if bad else 0)
