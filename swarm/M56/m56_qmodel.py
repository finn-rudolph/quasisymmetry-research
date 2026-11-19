"""M56: M40's model of the invariant stage-9 jets and of the linearised odd system with (h, g, s) SYMBOLIC
(parameters ph, pg, ps), lifted to Q by CRT over 26-bit primes (rational reconstruction, one check prime).
Output runs/qmodel.pkl (not in git): names, the 28 even conditions, the odd matrix (28 x 32), q and r.
usage: m56_qmodel.py [nprimes]
"""
import sys, os, time, pickle
from fractions import Fraction
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, '..', 'M40'))
from m40_engine import Model
from m40_crt import primes_below, rat_rec

RUNS = os.path.join(_HERE, 'runs')
PARAMS = {'ph': (1, 0, 0), 'pg': (0, 1, 0), 'ps': (0, 0, 1)}


def tod(f):
    return {tuple(int(x) for x in m): int(c) for m, c in f.to_dict().items()}


def modp_data(p):
    M = Model(p, 9, verbose=False)
    B = M.build(0, 0, 0, params=PARAMS, verbose=False)
    inv = {(st, mon): tod(f) for st, mon, f in B['inv']}
    odd = {(st, mon, n): tod(f) for st, mon, row in B['odd'] for n, f in row.items()}
    ex = {k: tod(v) for k, v in B['extras'].items() if not isinstance(v, dict) and not v.is_zero()}
    return dict(names=B['names'], onames=M.onames_all, inv_labels=[(st, mon) for st, mon, f in B['inv']],
                odd_labels=[(st, mon) for st, mon, row in B['odd']], inv=inv, odd=odd, ex=ex)


def crt(dicts, ps, N, pchk, chk):
    out = {}
    for mon in set().union(*[set(d) for d in dicts]) | set(chk):
        x, m = 0, 1
        for p, dd in zip(ps, dicts):
            t = ((dd.get(mon, 0) - x) * pow(m, -1, p)) % p
            x += m * t; m *= p
        fr = rat_rec(x, N)
        if fr is None or fr.denominator % pchk == 0 or (fr.numerator * pow(fr.denominator, -1, pchk) - chk.get(mon, 0)) % pchk:
            raise ValueError('CRT failed at %s' % (mon,))
        if fr:
            out[mon] = fr
    return out


if __name__ == '__main__':
    npr = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    ps = primes_below(2 ** 26, npr + 1)
    t0 = time.time()
    data = []
    for p in ps:
        data.append(modp_data(p))
        print('p = %d done (%.0fs)' % (p, time.time() - t0), flush=True)
    d0 = data[0]
    for d in data[1:]:
        assert d['names'] == d0['names'] and d['onames'] == d0['onames']
        assert d['inv_labels'] == d0['inv_labels'] and d['odd_labels'] == d0['odd_labels']
    use, chk, pchk = data[:-1], data[-1], ps[-1]
    N = 1
    for p in ps[:-1]:
        N *= p
    inv = {k: crt([d['inv'][k] for d in use], ps[:-1], N, pchk, chk['inv'][k]) for k in d0['inv_labels']}
    keys = set().union(*[set(d['odd']) for d in data])
    odd = {k: crt([d['odd'].get(k, {}) for d in use], ps[:-1], N, pchk, chk['odd'].get(k, {})) for k in keys}
    odd = {k: v for k, v in odd.items() if v}
    ex = {k: crt([d['ex'].get(k, {}) for d in use], ps[:-1], N, pchk, chk['ex'].get(k, {})) for k in d0['ex']}
    hmax = max(max(len(str(abs(c.numerator))), len(str(c.denominator))) for f in list(inv.values()) + list(odd.values()) for c in f.values())
    out = dict(names=d0['names'], onames=d0['onames'], inv_labels=d0['inv_labels'], odd_labels=d0['odd_labels'],
               inv=inv, odd=odd, ex=ex, primes=ps)
    pickle.dump(out, open(os.path.join(RUNS, 'qmodel.pkl'), 'wb'))
    print('Q-model: %d even conditions (%d terms), %d odd entries (%d terms), extras %s; largest coefficient %d digits; '
          'modulus %d digits; %.0fs' % (len(inv), sum(len(f) for f in inv.values()), len(odd), sum(len(f) for f in odd.values()),
                                         sorted(ex), hmax, len(str(N)), time.time() - t0), flush=True)
