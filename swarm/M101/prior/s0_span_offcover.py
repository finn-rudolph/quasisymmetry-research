"""M101 prior-art check, test 4 (mod p at random points of jet space, NOT on the stage-9 cover; M56's Q-model): do
e_311, e_131 and e_302 - 3 e_122 lie in the span of the odd columns of levels >= 6 at s = 0 identically in the jet (then
kappa_311 = kappa_131 = 0 and kappa_302 = 3 kappa_122 for every kappa in the left kernel of C at s = 0, without the
stage-9 equations), and not at s != 0? Rows: all 28 rows of M40's odd system. Random values of the 33 even kernel
coordinates and of (h, g) mod p = 2^31 - 1; s = 0 and, as a control, s random.
With the argument 'guard', the jets are taken on the guard of test 5b (s0_span_bareiss.py) at s = 0:
e3_1 - 3 e3_2 + 20 h e3_3 = 0 (then only the s = 0 trials are run, and the exit status only reports).
usage (repository root): swarm/sw run M101 swarm/M101/prior/s0_span_offcover.py [trials] [guard]
Last updated 2026-11-26 13:38 by the prior-art checker of M101 (Claude Opus 5.5)
"""
import pickle, sys, random, hashlib
import flint

P = 2 ** 31 - 1
trials = int(sys.argv[1]) if len(sys.argv) > 1 else 5
guard = len(sys.argv) > 2 and sys.argv[2] == 'guard'
raw = open('swarm/M56/runs/qmodel.pkl', 'rb').read()
print('Q-model swarm/M56/runs/qmodel.pkl sha256 %s; p = %d' % (hashlib.sha256(raw).hexdigest()[:16], P))
Q = pickle.loads(raw)
names, onames, odd_labels = Q['names'], Q['onames'], Q['odd_labels']
ix = {n: i for i, n in enumerate(names)}
row = {l: i for i, l in enumerate(odd_labels)}
n = len(odd_labels)
r = lambda lab: row[(9, tuple(int(c) for c in lab))]  # noqa: E731
rnd = random.Random(1011)


def ev(f, vals):
    tot = 0
    for e, c in f.items():
        t = c.numerator * pow(c.denominator, -1, P) % P
        for i, k in enumerate(e):
            if k:
                t = t * pow(vals[i], k, P) % P
        tot += t
    return tot % P


def rank(mat):
    if not mat or not mat[0]:
        return 0
    return flint.nmod_mat(mat, P).rank()


targets = {'e311': {r('311'): 1}, 'e131': {r('131'): 1}, 'e311-e131': {r('311'): 1, r('131'): P - 1},
           'e302-3e122': {r('302'): 1, r('122'): P - 3}}
ok0, ok1 = True, True
for sflag in (('s = 0',) if guard else ('s = 0', 's random')):
    for tr in range(trials):
        vals = [rnd.randrange(1, P) for _ in names]
        if sflag == 's = 0':
            vals[ix['ps']] = 0
        if guard:
            vals[ix['e3_1']] = (3 * vals[ix['e3_2']] - 20 * vals[ix['ph']] * vals[ix['e3_3']]) % P
        M = [[0] * len(onames) for _ in range(n)]
        for (st, mon, col), f in Q['odd'].items():
            M[row[(st, mon)]][onames.index(col)] = ev(f, vals)
        res = {}
        for k in (8, 7, 6, 5, 4, 3):
            sub = [j for j, c in enumerate(onames) if c.startswith('o') and int(c[1]) >= k]
            Cs = [[M[i][j] for j in sub] for i in range(n)]
            r0 = rank(Cs)
            for name, tv in targets.items():
                if name in res:
                    continue
                r1 = rank([Cs[i] + [tv.get(i, 0)] for i in range(n)])
                if r1 == r0:
                    res[name] = k
        full = rank([[M[i][j] for j, c in enumerate(onames) if c.startswith('o')] for i in range(n)])
        res = {name: res.get(name, 'never') for name in targets}
        print('%s, trial %d: rank C %d; smallest level k with target in span(o_k .. o_8): %s' % (sflag, tr, full, res),
              flush=True)
        if sflag == 's = 0':
            ok0 &= res['e311'] == 6 and res['e131'] == 6 and res['e302-3e122'] == 6 and res['e311-e131'] == 7
        else:
            ok1 &= res['e311'] == 'never' and res['e302-3e122'] == 'never'
print('s = 0: e_311, e_131, e_302 - 3 e_122 in span(o_6..o_8), e_311 - e_131 in span(o_7, o_8), at every trial: %s' % ok0)
print('s != 0 (control): e_311 and e_302 - 3 e_122 not in col C at any trial: %s' % ok1)
if guard:
    print('guard run (s = 0 on e3_1 - 3 e3_2 + 20 h e3_3 = 0): reported above, no pass/fail')
    sys.exit(0)
sys.exit(0 if ok0 and ok1 else 3)
