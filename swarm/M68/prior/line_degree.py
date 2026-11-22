"""M68 prior-art test, part 3: the escape and branch divisors of the stage-9 cover on one random line, by rational
reconstruction mod p.

On the line P(t) = P0 + t d (random P0, d in F_p^3) and for a fixed random linear form u of the 5 unknowns, at sample
values t: the monic eliminant R_t(u) and the parametrisation x_i = x_i(u) mod R_t (msolve -P 1).  Two rational
functions of t:
  trace(t) = sum of u over the 536 sheets   (poles exactly where a sheet escapes to infinity, as u is generic),
  normJ(t) = prod over the sheets of det(d core[0..4] / d x)  (zeros: ramification, i.e. non-reduced fibres;
             poles: escapes),
computed as -coefficient of u^535 of R_t and as resultant(R_t, det J(x(u))).  Each is reconstructed from its values
by Pade (extended Euclid on the interpolant), with M samples for a total degree < M - 1 and checked at 40 further
samples; the denominators' and numerators' degrees are the escape and branch degrees on the line.
usage: python swarm/M68/prior/line_degree.py p seed M workers WORKDIR OUT.json [trace|both]
(trace: only the trace, about 0.2 s per sample; both: also normJ, about 1.2 s per sample)
Last updated 2026-11-22 11:10 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, os, json, random, time
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m68lib as L
import flint

p, seed, M, NW, WORK, OUT = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]
MODE = sys.argv[7] if len(sys.argv) > 7 else 'both'
os.makedirs(WORK, exist_ok=True)
rnd = random.Random(seed)
P0 = [rnd.randrange(1, p) for _ in range(3)]
D = [rnd.randrange(1, p) for _ in range(3)]
LIN = [rnd.randrange(1, p) for _ in range(5)]
SIGN = None


def point(t):
    return tuple((P0[i] + t * D[i]) % p for i in range(3))


def work(t):
    pt = point(t)
    F = L.spec(pt, p)
    tag = 'ld%d_%d_%d' % (p, seed, t)
    txt, rc, dt = L.eliminant(F, p, WORK, tag, LIN)
    rr = L.parse_rur(txt, p)
    if rr is None:
        return {'t': t, 'ok': False}
    R, Ps = rr
    if R.degree() != 536 or int(R.leading_coefficient()) != 1:
        return {'t': t, 'ok': False, 'deg': R.degree()}
    if MODE == 'trace':
        return {'t': t, 'ok': True, 'trace': (-int(R.coeffs()[535])) % p, 'sign': 0}
    # sign convention: try x_i = -P_i and x_i = +P_i; keep the one that solves the equations
    for sgn in (-1, 1):
        xs = [(sgn * P) % R for P in Ps]
        cache = {}
        if all(L.eval_alg(q, xs, R, cache).is_zero() for q in F):
            break
    else:
        return {'t': t, 'ok': False, 'why': 'rur check'}
    ul = sum(((c * x) % R for c, x in zip(LIN, xs)), flint.nmod_poly([0], p)) % R
    if ul != flint.nmod_poly([0, 1], p):
        return {'t': t, 'ok': False, 'why': 'form check'}
    tr = (-int(R.coeffs()[535])) % p
    J = [[L.eval_alg(L.deriv(q, k), xs, R, cache) for k in range(5)] for q in F]
    dJ = L.det_alg(J, R)
    nrm = int(R.resultant(dJ))
    return {'t': t, 'ok': True, 'trace': tr, 'normJ': nrm, 'sign': sgn}


def pade(ts, vs, M):
    """rational function n/d with deg n + deg d <= len(ts) - 1, from values; returns (n, d) or None"""
    x = flint.nmod_poly([0, 1], p)
    m = flint.nmod_poly([1], p)
    for t in ts:
        m = m * (x - t)
    # Lagrange interpolation via Newton divided differences
    n = len(ts)
    coef = list(vs)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) * pow((ts[i] - ts[i - j]) % p, p - 2, p) % p
    P = flint.nmod_poly([coef[-1]], p)
    for i in range(n - 2, -1, -1):
        P = P * (x - ts[i]) + coef[i]
    return P, m


def reconstruct(ts, vs, check):
    """rational function num/den with deg num + deg den < len(ts) from the values: extended Euclid on (m, P) with
    P the interpolant; every intermediate pair (r_i, s_i) is a candidate num/den; return the first candidate that
    also fits the `check` points (held-out samples), or None"""
    P, m = pade(ts, vs, len(ts))
    r0, r1 = m, P % m
    s0, s1 = flint.nmod_poly([0], p), flint.nmod_poly([1], p)

    def fits(num, den):
        if den.is_zero() or num.degree() + den.degree() >= len(ts):
            return False
        for t, v in check:
            dv = int(den(t))
            if dv == 0 or int(num(t)) * pow(dv, p - 2, p) % p != v:
                return False
        return True
    while True:
        if fits(r1, s1):
            num, den = r1, s1
            break
        if r1.is_zero():
            return None
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    g = num.gcd(den)
    num, den = num // g, den // g
    c = int(den.leading_coefficient())
    ci = pow(c, p - 2, p)
    return num * ci, den * ci


if __name__ == '__main__':
    t0 = time.time()
    ts = rnd.sample(range(1, p), M + 40)
    with Pool(NW) as pool:
        res = list(pool.imap(work, ts, chunksize=4))
    good = [r for r in res if r['ok']]
    bad = [r for r in res if not r['ok']]
    out = {'p': p, 'seed': seed, 'P0': P0, 'd': D, 'lin': LIN, 'samples': len(res), 'bad': bad,
           'sec': round(time.time() - t0, 1), 'signs': sorted({r['sign'] for r in good}),
           'values': [[r['t'], r['trace'], r.get('normJ')] for r in good]}
    for key in (('trace',) if MODE == 'trace' else ('trace', 'normJ')):
        pts = [(r['t'], r[key]) for r in good]
        fit, chk = pts[:-40], pts[-40:]
        rec = reconstruct([a for a, b in fit], [b for a, b in fit], chk)
        if rec is None:
            out[key] = {'reconstructed': False, 'samples': len(fit)}
        else:
            num, den = rec
            fac = den.factor()[1]
            out[key] = {'reconstructed': True, 'samples': len(fit), 'deg_num': num.degree(), 'deg_den': den.degree(),
                        'den_factor_degrees': sorted([(f.degree(), e) for f, e in fac], reverse=True),
                        'num_factor_degrees': sorted([(f.degree(), e) for f, e in num.factor()[1]], reverse=True)
                        if num.degree() < 3000 else 'not factored',
                        'den_roots': [int(rt) for rt, e in den.roots()]}
    json.dump(out, open(OUT, 'w'), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k not in ('bad', 'values', 'P0', 'd', 'lin')}, indent=1))
    print('bad samples:', bad[:5])
