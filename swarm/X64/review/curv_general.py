"""X64 referee: the constant-curvature branch of (R4) with the curvature level t and W both free, mod p.

Independent re-implementation of the lane's reduction (curvature_exact.py), generalized from (t, delta) = (1, -14i/5)
to symbolic t and e = 2*delta*t. Along a solution with t = 1/(K Kb) constant: A + B = 0, b - a = delta t = e/2,
r = (a+b)/2, x = r', y = r''; level 2 gives c = (hF - a^2 - x)/e, d = (b^2 - hF + x)/e, and in the section K = 1,
Kb = 1/t: Q^(j) = t P_j, Qb^(j) = Pb_j / t, P_0 = c, P_{j+1} = P_j' + 2A P_j, Pb_0 = d, Pb_{j+1} = Pb_j' - 2A Pb_j.
C3 = lam r''' + R; w11 is then a function of (r, x, y) after eliminating r''', r''''. f_0 = w11|, f_{k+1} = Y f_k
with Y = lam (x d_r + y d_x) - R d_y, units (x, lam, numerators of c and d, t, e) removed.
Writes msolve input for <f_0..f_K, z*guard - 1> in (r, x, y [, t] [, e]) and reports dimension / unit verdicts.

Usage: python curv_general.py LANE_DIR [--control] [--fix-t T] [--fix-e E] [--K 4] [--run]
"""
import argparse, os, re, subprocess, sys, time, random
from fractions import Fraction
sys.path.insert(0, sys.argv[1])
from flint import nmod_mpoly_ctx
from sympy import sqrt_mod

ap = argparse.ArgumentParser()
ap.add_argument('lane')
ap.add_argument('--p', type=int, default=65537)
ap.add_argument('--control', action='store_true', help="M126's rational Killing constants (else the lane's seed-64 constants)")
ap.add_argument('--fix-t', default='')
ap.add_argument('--fix-e', default='')
ap.add_argument('--K', type=int, default=4)
ap.add_argument('--run', action='store_true')
ap.add_argument('--even', action='store_true', help='all f_k are even in e: use E = e^2 as the variable e')
ap.add_argument('--threads', type=int, default=6)
ap.add_argument('--seconds', type=int, default=900)
args = ap.parse_args()
p = args.p
I = int(sqrt_mod(-1, p))
if I > p // 2:
    I = p - I
PARAM = ('hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG')
if args.control:
    vals = ('-4/5', '-616/125', '3/10', '-1/5', '-11241/700', '2/5', '1/2')
    params = {k: Fraction(v).numerator * pow(Fraction(v).denominator, -1, p) % p for k, v in zip(PARAM, vals)}
else:
    rng = random.Random(64)
    params = {k: rng.randrange(1, p) for k in PARAM}   # the lane's r4_mod.settings(seed 64)
names = ('r', 'x', 'y', 'n', 'm', 't', 'ti', 'e', 'ei')
R = nmod_mpoly_ctx.get(names, modulus=p)
r, x, y, n, m, t, ti, e, ei = R.gens()
IDX = {v: k for k, v in enumerate(names)}


def norm(f):
    """Laurent normalization: t*ti = 1, e*ei = 1."""
    out = {}
    for ex, cf in f.terms():
        ex = list(ex)
        for a_, b_ in ((5, 6), (7, 8)):
            s = ex[a_] - ex[b_]
            ex[a_], ex[b_] = (s, 0) if s >= 0 else (0, -s)
        k = tuple(ex)
        out[k] = (out.get(k, 0) + int(cf)) % p
    return R.from_dict({k: v for k, v in out.items() if v})


def D(f):
    return norm(f.derivative(0) * x + f.derivative(1) * y + f.derivative(2) * n + f.derivative(3) * m)


hF = R.constant(params['hF'])
q4 = pow(4, -1, p)
a = r - e * q4
b = r + e * q4
cn = hF - a * a - x            # c = cn / e
dn = b * b - hF + x            # d = dn / e
c = norm(cn * ei)
d = norm(dn * ei)
A = a - 2 * c
P, Pb = [c], [d]
for j in range(4):
    P.append(norm(D(P[-1]) + 2 * A * P[-1]))
    Pb.append(norm(D(Pb[-1]) - 2 * A * Pb[-1]))
env = {'K0': R.constant(1), 'Kb0': ti, 'u0': R.constant(1), 'ub0': t, 'g0': a, 'gb0': norm(b * ti),
       'I': R.constant(I), 'hFFF': R.constant(0)}
env.update({k: R.constant(v) for k, v in params.items()})
for j in range(5):
    env[f'Q{j}'] = norm(t * P[j])
    env[f'Qb{j}'] = norm(ti * Pb[j])


def load(name):
    expr = open(os.path.join(args.lane, 'polys', name + '.txt')).read().strip().replace(' - ', ' + -')
    out = R.constant(0)
    cache = {}
    for term in expr.split(' + '):
        cf = Fraction(-1 if term.startswith('-') else 1)
        val = None
        for fac in term.lstrip('-').split('*'):
            if fac[0].isdigit():
                cf *= Fraction(fac)
            else:
                v, _, ex = fac.partition('^')
                ex = int(ex or 1)
                if (v, ex) not in cache:
                    cache[v, ex] = norm(env[v] ** ex)
                val = cache[v, ex] if val is None else norm(val * cache[v, ex])
        cfm = cf.numerator * pow(cf.denominator, -1, p) % p
        out += (val if val is not None else R.constant(1)) * cfm
    return norm(out)


def clear(f):
    """Multiply by powers of t and e so that ti, ei disappear; return a polynomial without ti, ei."""
    bt = max((ex[6] for ex, _ in f.terms()), default=0)
    be = max((ex[7 + 1] for ex, _ in f.terms()), default=0)
    return norm(f * t ** bt * e ** be)


start = time.time()
C3 = clear(load('C3'))
W = clear(load('w11'))
lam = C3.derivative(IDX['n'])
rem = C3 - lam * n
assert not rem.derivative(IDX['n']) and not lam.derivative(IDX['n'])
assert all(lam.degrees()[IDX[v]] == 0 for v in ('y', 'n', 'm', 'ti', 'ei'))
# lam is a multiple of (c - d)*e = cn - dn up to units t, e
g = lam.gcd(cn - dn)
print('constants', 'control' if args.control else 'seed-64', params, 'p', p, 'i', I)
print('C3 terms', len(C3), 'lam', lam if len(lam) < 12 else len(lam), 'gcd(lam, cn-dn) =', g if len(g) < 12 else len(g))
# c = d branch: x = H = hF - (a^2+b^2)/2; y = H_r H; n = (H_r H)_r H
H = hF - (a * a + b * b) * pow(2, -1, p)
Hy = H.derivative(0) * H
Hn = Hy.derivative(0) * H
Csym = C3.compose(r, H, Hy, Hn, R.constant(0), t, ti, e, ei)
print('c = d branch: C3 restricted, degrees (r,..,t,ti,e,ei):', Csym.degrees(), 'terms', len(Csym))

# Open branch in (r, x, y, t, e)
S = nmod_mpoly_ctx.get(('r', 'x', 'y', 't', 'e'), modulus=p)


def proj(f):
    out = {}
    for ex, cf in f.terms():
        assert ex[3] == ex[4] == ex[6] == ex[8] == 0, ex
        out[(ex[0], ex[1], ex[2], ex[5], ex[7])] = int(cf)
    return S.from_dict(out)


lam_s, rem_s = proj(lam), proj(rem)
rs, xs, ys, ts, es = S.gens()


def Y(f):
    return f.derivative(0) * lam_s * xs + f.derivative(1) * lam_s * ys - f.derivative(2) * rem_s


n4 = rem_s * Y(lam_s) - lam_s * Y(rem_s)
wden = max(ex[3] + 3 * ex[4] for ex, _ in W.terms())
w = S.constant(0)
pw_rem, pw_n4, pw_lam = {}, {}, {}


def pw(cache, base, k):
    if k not in cache:
        cache[k] = base ** k
    return cache[k]


for ex, cf in W.terms():
    er, exx, ey, en, em, et, eti, ee, eei = ex
    assert eti == 0 and eei == 0
    w += S.term(coeff=int(cf), exp_vec=(er, exx, ey, et, ee)) * pw(pw_rem, -rem_s, en) * pw(pw_n4, n4, em) * \
        pw(pw_lam, lam_s, wden - en - 3 * em)
units = [lam_s, xs, proj(cn), proj(dn), ts, es]


def strip(f):
    for u in units:
        while True:
            q, rr = divmod(f, u)
            if rr or not f:
                break
            f = q
    return f


fs = [strip(w)]
for k in range(args.K):
    fs.append(strip(Y(fs[-1])))
print('f_k: (terms, total degree, degrees r,x,y,t,e):', [(len(f), f.total_degree(), f.degrees()) for f in fs],
      'build %.1fs' % (time.time() - start), flush=True)

fix = {}
if args.fix_t:
    fix['t'] = int(args.fix_t) % p
if args.fix_e:
    fix['e'] = int(args.fix_e) % p
keep = [v for v in ('r', 'x', 'y', 't', 'e') if v not in fix]
T = nmod_mpoly_ctx.get(tuple(keep) + ('z',), modulus=p)


def to_T(f):
    out = {}
    for ex, cf in f.terms():
        val = int(cf)
        new = []
        for v, k in zip(('r', 'x', 'y', 't', 'e'), ex):
            if v == 'e' and args.even:
                assert k % 2 == 0
                k //= 2
            if v in fix:
                val = val * pow(fix[v], k, p) % p
            else:
                new.append(k)
        key = tuple(new) + (0,)
        out[key] = (out.get(key, 0) + val) % p
    return T.from_dict({k: v for k, v in out.items() if v})


guard = to_T(xs * lam_s * proj(cn) * proj(dn) * ts * (es * es if args.even else es))
polys = [to_T(f) for f in fs] + [T.gen(len(keep)) * guard - 1]
print('fixed', fix, 'variables', keep + ['z'], 'guard terms', len(guard), flush=True)
if args.run:
    work = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'work')
    os.makedirs(work, exist_ok=True)
    tag = 'curv_%s%s_%s_K%d' % ('even_' if args.even else '', 'ctl' if args.control else 's64', '_'.join(keep), args.K)
    src, out = os.path.join(work, tag + '.ms'), os.path.join(work, tag + '.out')
    with open(src, 'w') as fh:
        fh.write(','.join(keep + ['z']) + '\n' + str(p) + '\n' + ',\n'.join(str(f).replace(' ', '') for f in polys) + '\n')
    st = time.time()
    proc = subprocess.run(['timeout', str(args.seconds), '/usr/bin/msolve', '-f', src, '-o', out, '-g', '1', '-v', '1',
                           '-t', str(args.threads)], capture_output=True, text=True)
    res = open(out).read() if os.path.exists(out) else ''
    print(proc.stdout[-2500:], proc.stderr[-1000:])
    print('msolve rc', proc.returncode, 'wall %.1f' % (time.time() - st), 'output:', res[:600].replace('\n', ' | '))
    os.remove(src)

if os.environ.get('CURV_PARITY'):
    for k, f in enumerate(fs):
        odd = sum(1 for ex, _ in f.terms() if ex[4] % 2)
        print('f_%d: terms with odd e-power: %d of %d' % (k, odd, len(f)))
