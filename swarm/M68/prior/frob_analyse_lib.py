"""M68: the group-theoretic reading of a list of Frobenius cycle types (shared by frob_analyse.py and
m40_census_cycles.py).  Last updated 2026-11-22 11:05 by the M68 prior-art checker (Claude Opus 5.5)"""


def isprime(q):
    if q < 2:
        return False
    i = 2
    while i * i <= q:
        if q % i == 0:
            return False
        i += 1
    return True


def subset_sums(lengths, n):
    s = 1
    for l in lengths:
        s |= s << l
    return {a for a in range(1, n) if (s >> a) & 1}


def analyse(use, n):
    inter = set(range(1, n))
    for r in use:
        inter &= subset_sums(r['pattern'], n)
    full = [r for r in use if r['pattern'] == [n]]
    print('   transitivity: orbit sizes compatible with every element: %s; full %d-cycles: %d'
          % (sorted(inter) if len(inter) < 30 else '%d values' % len(inter), n, len(full)))
    jordan = [([q for q in r['pattern'] if isprime(q) and n / 2 < q <= n - 3][0], r['pt']) for r in use
              if any(isprime(q) and n / 2 < q <= n - 3 for q in r['pattern'])]
    print('   elements with a prime cycle q, n/2 < q <= n-3: %d, e.g. %s' % (len(jordan), jordan[:3]))
    ev = sum(1 for r in use if (n - len(r['pattern'])) % 2 == 0)
    print('   signs: even %d, odd %d' % (ev, len(use) - ev))
    fix = sum(1 for r in use if 1 in r['pattern'])
    ncyc = sum(len(r['pattern']) for r in use) / len(use)
    nfix = sum(r['pattern'].count(1) for r in use) / len(use)
    print('   share with a fixed point: %.3f (S_n: 0.632); mean #fixed points %.2f (S_n: 1); mean #cycles %.2f '
          '(S_n: %.2f)' % (fix / len(use), nfix, ncyc, sum(1 / k for k in range(1, n + 1))))
    verdict = (not inter) and bool(jordan) and 0 < ev < len(use)
    print('   => %s' % ('G = S_%d (transitive, contains a prime cycle > n/2 hence A_n by Jordan, both signs)' % n
                        if verdict else 'not decided by these elements'))
    return verdict
