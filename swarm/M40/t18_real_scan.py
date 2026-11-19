"""M40 t18: the real invariant stage-9 jets over rational slices (h, g, s) and, at each of them, in EXACT rational
arithmetic (float64 is not accurate enough here: see NOTES, dead ends): rank C, rank M (singular values at 50
digits) and the sign of D = det of M on 28 fixed columns.  Everything over Q comes from the mod-p model by CRT
(26-bit primes, one check prime) and msolve's real root isolation (128 bits).
usage: t18_real_scan.py NPRIMES h g s [h g s ...]     appends to runs/real_scan.jsonl and prints one line per slice
"""
import sys, os, json, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mpm
from m40_engine import Model
import m40_red
import m40_crt
from m40_crt import primes_below, rat_rec
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
npr = int(sys.argv[1])
ps = primes_below(2 ** 26, npr + 1)
onames = None
PER = {}             # slice -> list over the primes of the mod-p data (one Model in memory at a time: 240 MB each)
# 26 odd kernel columns that carry the rank of C at a generic slice (chosen once, mod the first prime, at (3, 5, 7))
COLS = None


def tod(f):
    return {tuple(int(x) for x in m): int(c) for m, c in f.to_dict().items()}


def crt_lift(dicts, N):
    out = {}
    for mon in dicts[0]:
        x, m = 0, 1
        for p, dd in zip(ps[:-1], dicts[:-1]):
            t = ((dd[mon] - x) * pow(m, -1, p)) % p
            x += m * t; m *= p
        fr = rat_rec(x, N)
        if fr is None or (fr.denominator % ps[-1] == 0) or (fr.numerator * pow(fr.denominator, -1, ps[-1]) - dicts[-1][mon]) % ps[-1]:
            raise ValueError('CRT failed: more primes needed')
        out[mon] = fr
    return out


def subm(Mq, cols):
    out = mpm.zeros(Mq.rows, len(cols))
    for a, j in enumerate(cols):
        for i in range(Mq.rows):
            out[i, a] = Mq[i, j]
    return out


def evalQ(f, point, pw):
    tot = Fraction(0)
    for mon, c in f.items():
        t = c
        for i, e in enumerate(mon):
            if e:
                key = (i, e)
                if key not in pw:
                    pw[key] = point[i] ** e
                t *= pw[key]
        tot += t
    return tot


def collect(slices):
    global onames
    for p in ps:
        M = Model(p, 9, verbose=False)
        onames = M.onames_all
        for (h, g, s) in slices:
            B = M.build(h, g, s, verbose=False)
            Rd = m40_red.reduce_even(B, verbose=False)
            names = B['names']
            G = list(B['ctx'].gens())
            for n in Rd['free']:
                G[names.index(n)] = B['ctx'].from_dict({})
            PER.setdefault((h, g, s), []).append(dict(names=names, ev=Rd['ev'], elim=Rd['elim'], free=Rd['free'], inv=[tod(f) for f in Rd['inv']],
                        esub=[tod(Rd['esub'][names.index(n)].compose(*G)) for n in Rd['elim']],
                        odd={(st, mon, n): tod(f) for st, mon, row in B['odd'] for n, f in row.items()},
                        even={(st, mon): tod(f) for st, mon, f in B['inv']}))
        del M


def slice_real(h, g, s):
    t0 = time.time()
    N = 1
    for p in ps[:-1]:
        N *= p
    per = PER[(h, g, s)]
    names = per[0]['names']
    ev, elim = per[0]['ev'], per[0]['elim']
    assert all(d['ev'] == ev and d['elim'] == elim for d in per)
    invQ = [crt_lift([d['inv'][k] for d in per], N) for k in range(len(per[0]['inv']))]
    esubQ = [crt_lift([d['esub'][k] for d in per], N) for k in range(len(elim))]
    oddQ = {k: crt_lift([d['odd'][k] for d in per], N) for k in per[0]['odd']}
    evenQ = {k: crt_lift([d['even'][k] for d in per], N) for k in per[0]['even']}
    tag = ('scan_%s_%s_%s' % (h, g, s)).replace('/', 'o').replace('-', 'm')
    sols, vs = m40_crt.real_roots(names, ev, invQ, tag)
    for f in (tag + '.ms', tag + '.ms.real'):
        try:
            os.remove(os.path.join(RUNS, f))
        except OSError:
            pass
    labels = sorted({(st, mon) for st, mon, n in oddQ})
    no = len(onames) - 2
    recs = []
    mpm.mp.dps = 60
    for sol in sols:
        point = [Fraction(0)] * len(names)
        for n, (a, b) in zip(vs, sol):
            point[names.index(n)] = (a + b) / 2
        pw = {}
        ess = list(point)
        for n, f in zip(elim, esubQ):
            point[names.index(n)] = evalQ(f, ess, pw)
        pw = {}
        resid = max(abs(evalQ(f, point, pw)) for f in evenQ.values())
        Mq = mpm.zeros(len(labels), len(onames))
        for (st, mon, n), f in oddQ.items():
            v = evalQ(f, point, pw)
            Mq[labels.index((st, mon)), onames.index(n)] = mpm.mpf(v.numerator) / mpm.mpf(v.denominator)
        for _ in range(4):                  # row and column scalings by powers of two: ranks and signs unchanged
            for i in range(Mq.rows):
                m = max(abs(Mq[i, j]) for j in range(Mq.cols))
                if m:
                    f2 = mpm.mpf(2) ** (-mpm.floor(mpm.log(m, 2)))
                    for j in range(Mq.cols):
                        Mq[i, j] *= f2
            for j in range(Mq.cols):
                m = max(abs(Mq[i, j]) for i in range(Mq.rows))
                if m:
                    f2 = mpm.mpf(2) ** (-mpm.floor(mpm.log(m, 2)))
                    for i in range(Mq.rows):
                        Mq[i, j] *= f2
        svC = sorted([abs(x) for x in mpm.svd_r(Mq[:, :no], compute_uv=False)], reverse=True)
        svM = sorted([abs(x) for x in mpm.svd_r(Mq, compute_uv=False)], reverse=True)
        D = mpm.det(subm(Mq, COLS))
        scale = max(abs(float(x)) for x in point)
        ie = names.index('e3_3'); i1 = names.index('e3_1')
        q = float(-2 * point[ie] - 4 * s); r = float(2 * point[i1])
        recs.append(dict(scale=scale, resid=float(resid), sC=[float(x / svC[0]) for x in svC[-3:]], sM=[float(x / svM[0]) for x in svM[-2:]],
                         signD=int(mpm.sign(D)), logD=float(mpm.log(abs(D))) if D != 0 else None, q=q, r=r))
    rec = dict(h=str(h), g=str(g), s=str(s), nreal=len(sols), cols=[onames[j] for j in COLS] if COLS else None, points=recs, seconds=round(time.time() - t0))
    with open(os.path.join(RUNS, 'real_scan.jsonl'), 'a') as fh:
        fh.write(json.dumps(rec) + '\n')
    rk26 = sum(1 for r_ in recs if r_['sC'][1] < 1e-30 and r_['sC'][0] > 1e-12)
    print('(%s,%s,%s): %d real jets; rank C = 26 at %d; D > 0: %d, D < 0: %d; min sigma_28(M)/sigma_1: %.2e; max |even condition| %.1e (%.0fs)'
          % (h, g, s, len(sols), rk26, sum(1 for r_ in recs if r_['signD'] > 0), sum(1 for r_ in recs if r_['signD'] < 0),
             min([r_['sM'][1] for r_ in recs] + [9.9]), max([r_['resid'] for r_ in recs] + [0.0]), time.time() - t0), flush=True)


args = sys.argv[2:]
SL = [tuple(Fraction(a) for a in args[k:k + 3]) for k in range(0, len(args), 3)]
t00 = time.time()
import pickle
cache = os.path.join(RUNS, 'real_scan_cache_%d.pkl' % npr)
if os.path.exists(cache):
    onames, PER = pickle.load(open(cache, 'rb'))
todo = [sl for sl in SL if sl not in PER]
if todo:
    collect(todo)
    pickle.dump((onames, PER), open(cache, 'wb'))
print('mod-p data for %d slices at %d primes collected (%.0fs)' % (len(SL), len(ps), time.time() - t00), flush=True)
import m40_norm
COLS = m40_norm.fixed_columns(Model(ps[0], 9, verbose=False))      # 26 odd columns independent at a random point, dP, du11
assert len(COLS) == 28
for sl in SL:
    try:
        slice_real(*sl)
    except Exception as e:
        print('(%s): ERROR %r' % (','.join(str(x) for x in sl), e), flush=True)
