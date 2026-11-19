"""M56 (copy of M40 m40_crt.py, output in swarm/M56/runs, 256-bit isolation): the reduced invariant system over Q at a rational slice (h, g, s), by Chinese remaindering of the mod-p
reductions (m40_engine + m40_red.reduce_even at 26-bit primes), rational reconstruction, and a check at a further
prime.  Then msolve over Q: the real invariant stage-9 jets (essential coordinates, isolating intervals).
usage: m40_crt.py h g s [nprimes]      writes runs/invQ_<h>_<g>_<s>.json
"""
import sys, os, json, re, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M40'))
from m40_engine import Model
import m40_red
from qslib import msolve
from qslib.exact import is_prime

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')


def primes_below(n, count):
    out = []
    q = n
    while len(out) < count:
        q -= 1
        if is_prime(q):
            out.append(q)
    return out


def reduced(p, h, g, s):
    M = Model(p, 9, verbose=False)
    B = M.build(h, g, s, verbose=False)
    Rd = m40_red.reduce_even(B, verbose=False)
    names = B['names']
    polys = []
    for f in Rd['inv']:
        polys.append({mon: int(c) for mon, c in f.to_dict().items()})
    # the substitution map of the eliminated coordinates, with the free coordinates set to 0 (appended after the
    # reduced equations; the first len(Rd['inv']) polynomials are the equations)
    G = list(B['ctx'].gens())
    for n in Rd['free']:
        G[names.index(n)] = B['ctx'].from_dict({})
    for n in Rd['elim']:
        f = Rd['esub'][names.index(n)].compose(*G)
        polys.append({mon: int(c) for mon, c in f.to_dict().items()})
    return names, Rd['ev'], Rd['elim'], Rd['free'], polys


def rat_rec(a, N):
    """rational reconstruction of a mod N with |num|, den <= sqrt(N/2)"""
    a %= N
    bound = int((N // 2) ** 0.5)
    r0, r1 = N, a
    s0, s1 = 0, 1
    while r1 > bound:
        qq = r0 // r1
        r0, r1 = r1, r0 - qq * r1
        s0, s1 = s1, s0 - qq * s1
    if s1 == 0 or abs(s1) > bound:
        return None
    if s1 < 0:
        r1, s1 = -r1, -s1
    return Fraction(r1, s1)


def system_over_Q(h, g, s, nprimes=14, verbose=True):
    ps = primes_below(2 ** 26, nprimes + 1)
    data = []
    for p in ps:
        data.append(reduced(p, h, g, s))
    names, ev, elim, free, _ = data[0]
    for d in data[1:]:
        assert d[1] == ev and d[2] == elim, 'the elimination differs between primes'
        assert [sorted(f) for f in d[4]] == [sorted(f) for f in data[0][4]], 'supports differ between primes'
    use = data[:-1]; chk = data[-1]; pchk = ps[-1]
    N = 1
    for p in ps[:-1]:
        N *= p
    polysQ = []
    maxh = 0
    for k in range(len(data[0][4])):
        fQ = {}
        for mon in data[0][4][k]:
            # CRT
            x, m = 0, 1
            for p, d in zip(ps[:-1], use):
                a = d[4][k][mon]
                t = ((a - x) * pow(m, -1, p)) % p
                x += m * t; m *= p
            fr = rat_rec(x, N)
            if fr is None:
                raise ValueError('reconstruction failed: use more primes')
            assert fr.denominator % pchk and (fr.numerator * pow(fr.denominator, -1, pchk) - chk[4][k][mon]) % pchk == 0, 'check prime disagrees'
            fQ[mon] = fr
            maxh = max(maxh, len(str(abs(fr.numerator))), len(str(fr.denominator)))
        polysQ.append(fQ)
    if verbose:
        print('reduced invariant system and substitution map over Q at (%s,%s,%s): %d polynomials in %s; %d primes + 1 check prime; largest coefficient %d digits (modulus %d digits)'
              % (h, g, s, len(polysQ), ev, nprimes, maxh, len(str(N))), flush=True)
    return names, ev, elim, free, polysQ


def real_roots(names, ev, polysQ, tag, precision=256, timeout=1500):
    """msolve over Q (qslib writer): the real solutions as lists of (lo, hi) Fractions in the order of ev"""
    idx = [names.index(n) for n in ev]
    polys = [{tuple(mon[i] for i in idx): c for mon, c in f.items()} for f in polysQ]
    path = os.path.join(RUNS, tag + '.ms')
    info = msolve.write_input(path, polys, 0, variables=ev)
    run = msolve.run_msolve(info.path, info.path + '.real', timeout=timeout, mode='solve', threads=4, extra_args=('-p', str(precision)))
    assert run.answer.ok, run.answer.reason
    txt = open(info.path + '.real').read().strip()
    assert txt.endswith(':')
    body = re.sub(r'(-?\d+)\s*/\s*2\^(\d+)', r'Fraction(\1, 2**\2)', txt[:-1])
    body = re.sub(r'(?<![\w(])(-?\d+)(?![\w/*])', r'Fraction(\1)', body)
    data = eval(body, {'Fraction': Fraction})
    sols = data[1][1] if int(data[0]) == 0 else []
    vars_out = None
    return [[(c[0], c[1]) for c in sol] for sol in sols], info.variables


if __name__ == '__main__':
    h, g, s = [Fraction(a) for a in sys.argv[1:4]]
    npr = int(sys.argv[4]) if len(sys.argv) > 4 else 14
    t0 = time.time()
    names, ev, elim, free, allQ = system_over_Q(h, g, s, npr)
    neq = len(allQ) - len(elim)
    polysQ, esubQ = allQ[:neq], allQ[neq:]
    tag = ('invQ_%s_%s_%s' % (h, g, s)).replace('/', 'o').replace('-', 'm')
    sols, vs = real_roots(names, ev, polysQ, tag)
    print('msolve over Q: %d real solutions; variables %s (%.0fs)' % (len(sols), vs, time.time() - t0))
    json.dump(dict(h=str(h), g=str(g), s=str(s), ev=list(vs), elim=elim, free=free,
                   polys=[{','.join(map(str, mon)): str(c) for mon, c in f.items()} for f in polysQ], names=names,
                   esub=[{','.join(map(str, mon)): str(c) for mon, c in f.items()} for f in esubQ],
                   real=[[[str(a), str(b)] for a, b in sol] for sol in sols]),
              open(os.path.join(RUNS, tag + '.json'), 'w'))
    for sol in sols[:3]:
        print('   ', [float((a + b) / 2) for a, b in sol])
