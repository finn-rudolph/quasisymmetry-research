"""X75 brief writer: which profile constants the three no-log conditions (resonances 2, 3, 4) of the alternative-2
balance depend on (mode 1), and log-free Laurent points with the polar parts of Phi along them (mode 2): O2 is
repaired by an order-1 coefficient (quadratic), O3 by an order-2 coefficient (linear), O4 by l_FF (O4 times the O3
slope is linear in l_FF; O2 does not involve l_FF).  Exact mod p = 67108837 at random constants.
From the repository root:
  PYTHONPATH=swarm/X75/brief swarm/sw run X75 swarm/X75/brief/alt2_constprobe.py 2 8            (mode 1)
  PYTHONPATH=swarm/X75/brief swarm/sw run X75 swarm/X75/brief/alt2_constprobe.py 2 22 point      (mode 2; also seed 4)
Outputs: alt2_constprobe.txt, alt2_logfree_point_{2,4}.txt"""
import random
import sys

import alt2_laurent as A


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    p = A.p
    A.TRIES = 0
    rng = random.Random(seed)
    consts = {c: rng.randrange(1, p) for c in A.CONSTS4}
    x0 = rng.randrange(1, p)
    # sequential repairs of O2 (order-1 slot) and O3 (order-2 slot), as in alt2_laurent.lognfree
    for attempt in range(40):
        choices = {}
        n, ob, _ = A.expand(consts, x0, 4, random.Random(seed + attempt), choices=choices, want_coef=True)
        assert n == 2
        slot = (1, 8)
        xs = list(range(1, 4))
        vals = []
        for x in xs:
            ch = {k: v for k, v in choices.items() if k[0] < 1 or k == (1, 5)}
            ch[slot] = x
            r = A.expand(consts, x0, 4, random.Random(seed + attempt), choices=ch, want_coef=True)
            vals.append(r[1][0])
        roots, deg = A.gf_roots(vals, xs)
        if roots:
            break
    print('O2 repaired by slot', slot, 'degree', deg, 'attempt', attempt)
    choices = {k: v for k, v in choices.items() if k[0] < 1 or k == (1, 5)}
    choices[slot] = roots[0]
    n, ob, _ = A.expand(consts, x0, 4, random.Random(seed), choices=choices, want_coef=True)
    print('after O2 repair: next obstruction at order', n, ob)
    slot3 = (2, 7)
    vals = []
    for x in (1, 2):
        ch = {k: v for k, v in choices.items() if k[0] < 2}
        for k in choices:
            if k[0] == 2:
                ch[k] = choices[k]
        ch[slot3] = x
        r = A.expand(consts, x0, 4, random.Random(seed), choices=ch, want_coef=True)
        vals.append(r[1][0] if r[0] == 3 else None)
    print('O3 at two values of slot', slot3, vals)
    a = (vals[1] - vals[0]) % p
    root = (1 - vals[0] * pow(a, -1, p)) % p
    choices = {k: v for k, v in choices.items() if k[0] <= 2}
    choices[slot3] = root
    n, ob, _ = A.expand(consts, x0, 4, random.Random(seed), choices=choices, want_coef=True)
    print('after O3 repair: next obstruction at order', n, ob)
    base = dict(choices)
    dep = {}
    for c in A.CONSTS4:
        out = []
        for val in (3, 5, 7, 11):
            cs = dict(consts)
            cs[c] = val
            r = A.expand(cs, x0, 4, random.Random(seed), choices=dict(base), want_coef=True)
            out.append((r[0], r[1][0] if r[1] else 0))
        dep[c] = out
        print('constant', c, '-> (order of first obstruction, value):', out, flush=True)
    # a constant that leaves O2, O3 satisfied and moves O4: repair O4 with it
    for c in A.CONSTS4:
        if all(o[0] == 4 for o in dep[c]) and len({o[1] for o in dep[c]}) > 1:
            xs = list(range(1, 10))
            vals = []
            for x in xs:
                cs = dict(consts)
                cs[c] = x
                r = A.expand(cs, x0, 4, random.Random(seed), choices=dict(base), want_coef=True)
                vals.append(r[1][0] if r[0] == 4 else 0)
            roots, deg = A.gf_roots(vals, xs)
            print('O4 as a polynomial in', c, 'degree', deg, 'roots', roots, flush=True)
            if roots:
                consts[c] = roots[0]
                ch = dict(base)
                n, ob, coef = A.expand(consts, x0, N, random.Random(seed), choices=ch, want_coef=True)
                print('log-free to order', N, ':', n is None, 'obstruction', n, ob, flush=True)
                if n is None:
                    A.phi_report(consts, coef, N, {'seed': seed, 'mode': 'constprobe', 'repaired_by': c})
                return
    print('no single constant repairs O4 here')


if __name__ == '__main__' and not (len(sys.argv) > 3 and sys.argv[3] == 'point'):
    main()


def logfree_point(seed=2, N=8, npts=14):
    """O2 by the order-1 slot (1, 8) (quadratic), O3 by the order-2 slot (2, 7) (linear), O4 by lFF (O2 does not
    depend on lFF): F(l) = O4 after the two repairs at lFF = l, interpolated; its roots give log-free points."""
    p = A.p
    rng = random.Random(seed)
    consts = {c: rng.randrange(1, p) for c in A.CONSTS4}
    x0 = rng.randrange(1, p)
    for attempt in range(40):
        choices = {}
        A.expand(consts, x0, 4, random.Random(seed + attempt), choices=choices, want_coef=True)
        vals = []
        for x in (1, 2, 3):
            ch = {k: v for k, v in choices.items() if k == (1, 5)}
            ch[(1, 8)] = x
            vals.append(A.expand(consts, x0, 4, random.Random(seed + attempt), choices=ch, want_coef=True)[1][0])
        roots, deg = A.gf_roots(vals, [1, 2, 3])
        if roots:
            break
    base = {k: v for k, v in choices.items() if k == (1, 5)}
    base[(1, 8)] = roots[0]
    n, ob, _ = A.expand(consts, x0, 4, random.Random(seed), choices=dict(base), want_coef=True)
    assert n == 3

    def F(l, want=False, NN=4):
        cs = dict(consts)
        cs['lFF'] = l
        ch = dict(base)
        r = A.expand(cs, x0, 4, random.Random(seed), choices=ch, want_coef=True)
        assert r[0] == 3, r[0]
        ch2 = dict(ch)
        o = []
        for x in (1, 2):
            c3 = {k: v for k, v in ch.items() if k[0] <= 2}
            c3[(2, 7)] = x
            rr = A.expand(cs, x0, 4, random.Random(seed), choices=c3, want_coef=True)
            o.append(rr[1][0] if rr[0] == 3 else 0)
        a = (o[1] - o[0]) % p
        g = (1 - o[0] * pow(a, -1, p)) % p
        c3 = {k: v for k, v in ch.items() if k[0] <= 2}
        c3[(2, 7)] = g
        rr = A.expand(cs, x0, NN, random.Random(seed), choices=c3, want_coef=True)
        if want:
            return cs, c3, rr
        return (rr[1][0] if rr[0] == 4 else 0), a
    xs = list(range(1, npts + 1))
    raw = [F(x) for x in xs]
    for m in range(0, 6):
        vals = [v * pow(a, m, p) % p for v, a in raw]
        r_, d_ = A.gf_roots(vals[:npts - 2], xs[:npts - 2])
        r2, d2 = A.gf_roots(vals, xs)
        print('m =', m, 'degree with', npts - 2, 'points', d_, 'with', npts, 'points', d2, flush=True)
        if d_ == d2 and d_ is not None and d_ < npts - 3:
            break
    for d in range(1, npts - 1):
        roots, deg = A.gf_roots(vals[:d + 1], xs[:d + 1])
        # check the degree-d interpolant against the remaining points
        ok = True
        import sympy as sp
        if deg is not None and deg <= d:
            pass
        # verify by interpolating with one more point
        r2, deg2 = A.gf_roots(vals[:d + 2], xs[:d + 2])
        if deg2 == deg and r2 == roots:
            print('O4 as a polynomial in lFF: degree', deg, 'roots', roots, flush=True)
            break
    else:
        print('no polynomial of degree <', npts - 2, 'fits O4(lFF)')
        return
    for r in roots or []:
        cs, ch, rr = F(r, want=True, NN=N)
        print('lFF =', r, ': log-free to order', N, '->', rr[0] is None, rr[0], rr[1], flush=True)
        if rr[0] is None:
            A.phi_report(cs, rr[2], N, {'seed': seed, 'mode': 'logfree_point'})
            return


if __name__ == '__main__' and len(sys.argv) > 3 and sys.argv[3] == 'point':
    logfree_point(int(sys.argv[1]), int(sys.argv[2]))
