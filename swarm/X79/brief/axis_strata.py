"""X79 brief writer, first test part 1: the stage-9 Jacobian at the magnetic axis, generic data and natural strata.

For each data set (normalised R0 = 1, I0 = 1) prints rank / nullity of X18's stage-L Jacobian at the axis point
(R0, 0, 0) (regular value 5L + 13), mod two primes, and the residual of the seed (must be 0).
Usage: python swarm/X79/brief/axis_strata.py [--L 9] [--primes 40009,40031] [--seed 1]
"""
import argparse, json, random, sys, time
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/X79/brief')
from axis_seed import axis_rank   # noqa: E402

DEG = 14


def rnd(rng, den=7):
    return Fr(rng.randint(-9, 9), rng.randint(1, den))


def generic(rng, updown=False, circular=False, constI=False, linP=False, F2=None):
    """random data with an elliptic axis: a = 8 F2 > 0, b = 2 G1, d = -a - I1 - P1 > 0, ad > b^2"""
    while True:
        F = [0, 0, F2 if F2 is not None else Fr(rng.randint(1, 9), rng.randint(1, 5))] + [rnd(rng) for _ in range(DEG)]
        G = [0] + ([0] * DEG if updown else [rnd(rng) for _ in range(DEG)])
        I = [1] + ([0] * 6 if constI else [rnd(rng) for _ in range(6)])
        P = [0, -Fr(rng.randint(1, 30), rng.randint(1, 3))] + ([0] * 6 if linP else [rnd(rng) for _ in range(6)])
        a = 8 * F[2]
        if circular:
            G[1] = 0
            # d = a: P1 = -2a - I1
            P[1] = -2 * a - I[1]
            if P[1] == 0:
                continue
        b = 2 * G[1]; d = -a - I[1] - P[1]
        if a > 0 and d > 0 and a * d > b * b:
            return dict(R0=1, F=F, G=G, I=I, P=P), dict(a=str(a), b=str(b), d=str(d))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--L', type=int, default=9); ap.add_argument('--primes', default='40009,40031')
    ap.add_argument('--seed', type=int, default=1); ap.add_argument('--reps', type=int, default=3)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    cases = [('solovev c=2', dict(R0=1, F=[0, 0, 1], G=[], I=[1], P=[0, -12]), {})]
    for c in ('1/3', '1', '5', '17/4'):
        cc = Fr(c)
        cases.append((f'solovev c={c}', dict(R0=1, F=[0, 0, 1], G=[], I=[1], P=[0, -(8 + 2 * cc)]), {}))
    kinds = [('generic', {}), ('up-down symmetric', dict(updown=True)), ('circular Hessian a=d, b=0', dict(circular=True)),
             ('constant I', dict(constI=True)), ('linear P', dict(linP=True)),
             ('up-down + constant I + linear P', dict(updown=True, constI=True, linP=True)),
             ('circular + up-down', dict(circular=True, updown=True)),
             ('circular + up-down + constant I + linear P', dict(circular=True, updown=True, constI=True, linP=True))]
    for name, kw in kinds:
        for r in range(a.reps):
            data, hess = generic(rng, **kw)
            cases.append((f'{name} #{r}', data, hess))
    for name, data, hess in cases:
        for p in map(int, a.primes.split(',')):
            t = time.time()
            res = axis_rank(a.L, p, **data)
            res.update(case=name, hessian=hess, sec=round(time.time() - t, 2))
            print(json.dumps(res), flush=True)


if __name__ == '__main__':
    main()
