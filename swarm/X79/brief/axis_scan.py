"""X79 brief writer, first test part 2: scan one-parameter families over ALL of F_p for drops of the stage-9 axis rank.

Families (R0 = I0 = 1):
  solovev: psi = (q-1)^2 + c q z^2, I = 1, P' = -(8+2c); s = c (a = 8, b = 0, d = 2c; circular at c = 4).
  updown : fixed random up-down symmetric data, F2 = s (a = 8s, b = 0, d = -8s - I1 - P1).
  generic: fixed random data with b != 0, F2 = s (never circular).
Prints every s with rank < 673 and the expected special values (a = d & b = 0; a = 0; d = 0; ad - b^2 = 0).
Usage: python swarm/X79/brief/axis_scan.py FAMILY [--prime 10007] [--workers 4]
"""
import argparse, json, random, sys, time
from multiprocessing import Pool
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/X79/brief')
from axis_seed import axis_seed, scalar   # noqa: E402
from axis_strata import generic          # noqa: E402
from linearize import jacobian           # noqa: E402
from flint import nmod_mat               # noqa: E402

FAM = None; PR = None; BASE = None


def data_for(s):
    if FAM == 'solovev':
        return dict(R0=1, F=[0, 0, 1], G=[], I=[1], P=[0, (-8 - 2 * s) % PR])
    d = dict(BASE); d['F'] = list(BASE['F']); d['F'][2] = s
    return d


def work(s):
    d = data_for(s)
    if scalar(d['P'][1], PR) == 0:
        return s, None
    S, X, _ = axis_seed(9, PR, **d)
    r = nmod_mat(jacobian(S, X).tolist(), PR).rank()
    return s, r


def init(fam, pr, base):
    global FAM, PR, BASE
    FAM, PR, BASE = fam, pr, base


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('family'); ap.add_argument('--prime', type=int, default=10007)
    ap.add_argument('--workers', type=int, default=4); ap.add_argument('--seed', type=int, default=11)
    a = ap.parse_args(); p = a.prime
    rng = random.Random(a.seed); base = None
    if a.family == 'updown':
        base = generic(rng, updown=True)[0]
    elif a.family == 'generic':
        base = generic(rng)[0]
        assert base['G'][1] != 0
    if base:
        I1, P1, G1 = (scalar(v, p) for v in (base['I'][1], base['P'][1], base['G'][1]))
        inv8, inv16 = pow(8, -1, p), pow(16, -1, p)
        special = {'a=0': 0, 'd=0': (-(I1 + P1) * inv8) % p}
        if G1 == 0:
            special['circular a=d'] = (-(I1 + P1) * inv16) % p
        else:
            # ad - b^2 = 8s(-8s - I1 - P1) - 4 G1^2 = 0: roots of 64 s^2 + 8(I1+P1) s + 4 G1^2
            special['ad-b^2=0 (quadratic)'] = 'roots of 64 s^2 + 8(I1+P1) s + 4 G1^2'
        print(json.dumps(dict(family=a.family, prime=p, base={k: [str(x) for x in v] if isinstance(v, list) else v
                                                                 for k, v in base.items()}, special=special)), flush=True)
    else:
        print(json.dumps(dict(family=a.family, prime=p, special={'circular c=4': 4, 'd=0 (c=0)': 0, 'P1=0 (skipped)': (-4) % p})), flush=True)
    t = time.time(); drops = []; counts = {}
    with Pool(a.workers, initializer=init, initargs=(a.family, p, base)) as pool:
        for s, r in pool.imap_unordered(work, range(p), chunksize=16):
            counts[r] = counts.get(r, 0) + 1
            if r is not None and r < 673:
                drops.append((s, r)); print(json.dumps(dict(s=s, rank=r)), flush=True)
    if base and 'ad-b^2=0 (quadratic)' in special:
        roots = [s for s in range(p) if (64 * s * s + 8 * (I1 + P1) * s + 4 * G1 * G1) % p == 0]
        print(json.dumps(dict(quadratic_roots=roots)))
    print(json.dumps(dict(DONE=True, family=a.family, prime=p, rank_counts={str(k): v for k, v in counts.items()},
                          drops=sorted(drops), sec=round(time.time() - t, 1))), flush=True)


if __name__ == '__main__':
    main()
