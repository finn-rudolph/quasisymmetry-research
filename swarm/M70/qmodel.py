"""M70 item 1, step 0: the Q-model of M40's engine with (h, g, s) symbolic (M56's construction, re-run here).

M40's engine (swarm/M40/m40_engine.py) is built mod p with the parameters ph, pg, ps symbolic; the 28 even stage-9
conditions, the odd matrix M (28 x 32) and the level-3 extras (q = 2 u2_200, ...) are lifted to Q by CRT over 15
primes of 26 bits with a 16th prime as a check (M56's m56_qmodel.modp_data and crt, imported, unchanged).
Output: $M70_TMP/qmodel.pkl (about 4 MB, outside git) and a canonical sha256 of its content; if M56's own pickle
(swarm/M56/runs/qmodel.pkl, not in git) is present, the two are compared entry by entry.
usage: qmodel.py [nprimes] [workers]
"""
import sys, os, time, pickle, hashlib
from multiprocessing import Pool
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M56'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, ROOT)
import m56_qmodel as q56
from m40_crt import primes_below

TMP = os.environ.get('M70_TMP', '/tmp')


def canon_hash(Q):
    """sha256 of a canonical text form of the model (names, labels, every coefficient)"""
    h = hashlib.sha256()
    h.update(repr(Q['names']).encode()); h.update(repr(Q['onames']).encode())
    h.update(repr(Q['inv_labels']).encode()); h.update(repr(Q['odd_labels']).encode())
    for part in ('inv', 'odd', 'ex'):
        for k in sorted(Q[part], key=repr):
            h.update(repr(k).encode())
            for mon in sorted(Q[part][k]):
                c = Q[part][k][mon]
                h.update(('%s:%s/%s;' % (mon, c.numerator, c.denominator)).encode())
    return h.hexdigest()


if __name__ == '__main__':
    npr = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    nw = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    ps = primes_below(2 ** 26, npr + 1)
    t0 = time.time()
    with Pool(nw) as pool:
        data = pool.map(q56.modp_data, ps)
    print('%d primes built (%.0fs)' % (len(ps), time.time() - t0), flush=True)
    d0 = data[0]
    for d in data[1:]:
        assert d['names'] == d0['names'] and d['onames'] == d0['onames']
        assert d['inv_labels'] == d0['inv_labels'] and d['odd_labels'] == d0['odd_labels']
    use, chk, pchk = data[:-1], data[-1], ps[-1]
    N = 1
    for p in ps[:-1]:
        N *= p
    inv = {k: q56.crt([d['inv'][k] for d in use], ps[:-1], N, pchk, chk['inv'][k]) for k in d0['inv_labels']}
    keys = set().union(*[set(d['odd']) for d in data])
    odd = {k: q56.crt([d['odd'].get(k, {}) for d in use], ps[:-1], N, pchk, chk['odd'].get(k, {})) for k in keys}
    odd = {k: v for k, v in odd.items() if v}
    ex = {k: q56.crt([d['ex'].get(k, {}) for d in use], ps[:-1], N, pchk, chk['ex'].get(k, {})) for k in d0['ex']}
    Q = dict(names=d0['names'], onames=d0['onames'], inv_labels=d0['inv_labels'], odd_labels=d0['odd_labels'],
             inv=inv, odd=odd, ex=ex, primes=ps)
    hmax = max(max(len(str(abs(c.numerator))), len(str(c.denominator))) for f in list(inv.values()) + list(odd.values()) for c in f.values())
    dens = set()
    for f in list(inv.values()) + list(odd.values()) + list(ex.values()):
        for c in f.values():
            dens.add(c.denominator)
    from sympy import factorint
    dprimes = set()
    for dd in dens:
        dprimes |= set(factorint(dd))
    out = os.path.join(TMP, 'qmodel.pkl')
    pickle.dump(Q, open(out, 'wb'))
    print('Q-model: %d even conditions (%d terms), %d odd entries (%d terms), extras %s; largest coefficient %d digits; '
          'primes in denominators %s; check prime %d passed; %.0fs' % (
              len(inv), sum(len(f) for f in inv.values()), len(odd), sum(len(f) for f in odd.values()), sorted(ex), hmax,
              sorted(dprimes), pchk, time.time() - t0), flush=True)
    print('canonical sha256 of the Q-model:', canon_hash(Q))
    f56 = os.path.join(ROOT, 'swarm', 'M56', 'runs', 'qmodel.pkl')
    if os.path.exists(f56):
        Q56 = pickle.load(open(f56, 'rb'))
        same = all(Q56[k] == Q[k] for k in ('names', 'onames', 'inv_labels', 'odd_labels', 'inv', 'odd', 'ex'))
        print("M56's stored Q-model (swarm/M56/runs/qmodel.pkl) equal to this one, entry by entry:", same)
        print("  its canonical sha256:", canon_hash(Q56))
