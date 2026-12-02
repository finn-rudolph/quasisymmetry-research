"""X64 referee: feasibility measurements for the six- and seven-free-coordinate slice tests of (R4).

Builds the t = t0 slice of {X^k Xi_4 = 0, k = 1..K} at the lane's random constants (seed 64, p = 65537):
  --mode A : delta fixed (the lane's sample 19325); free a, c, d, u, v, j (+ z, z*c*d = 1)       [6 free]
  --mode B : delta free;  free a, b, c, d, u, v, j (+ z, z*c*d*(b-a) = 1)                      [7 free]
  --fix d=<val>,...      : also fix some free coordinates (smaller controls)
  --coords quot|raw      : quotient coordinates (u = Q'/Q, v = Qb'/Qb, j = J/(Q Qb)) or raw ones (U = Q', V = Qb', J)
The numerators come from the lane's Model (r4_mod.py, raw mode), checked independently by series_check.py; the
section is K = 1, Kb = 1/t, g = a, gb = b/t, Q = c t, Qb = d/t (weight-0 output, so the section is exact).
Writes an msolve input file and runs msolve (F4, grevlex) with progress output; prints the verdict line.

Usage: python feas_slice.py LANE_DIR --mode A --k 8 [--run --threads 6 --seconds 1200]
"""
import argparse, random, subprocess, sys, time, os
sys.path.insert(0, sys.argv[1])
from flint import nmod_mpoly_ctx
import r4_mod

ap = argparse.ArgumentParser()
ap.add_argument('lane')
ap.add_argument('--mode', choices=('A', 'B'), default='A')
ap.add_argument('--coords', choices=('quot', 'raw'), default='quot')
ap.add_argument('--k', type=int, default=8)
ap.add_argument('--kmin', type=int, default=1)
ap.add_argument('--fix', default='')
ap.add_argument('--slice-seed', type=int, default=4064)
ap.add_argument('--t0', type=int, default=0)
ap.add_argument('--run', action='store_true')
ap.add_argument('--threads', type=int, default=6)
ap.add_argument('--seconds', type=int, default=600)
ap.add_argument('--out', default='')
args = ap.parse_args()

m = r4_mod.Model(65537, 64, False, 'raw')
p = m.p
rng = random.Random(args.slice_seed)
t0 = args.t0 or rng.randrange(2, p)
delta = m.delta
ti = pow(t0, -1, p)
if args.mode == 'A':
    free = ['a', 'c', 'd', 'u', 'v', 'j']
else:
    free = ['a', 'b', 'c', 'd', 'u', 'v', 'j']
fixed = {}
for item in filter(None, args.fix.split(',')):
    n, v = item.split('=')
    fixed[n] = int(v) % p
    free.remove(n)
names = free + ['z']
ctx = nmod_mpoly_ctx.get(tuple(names), modulus=p)
G = dict(zip(names, ctx.gens()))


def var(n):
    return ctx.constant(fixed[n]) if n in fixed else G[n]


a, c, d, u, v, j = (var(n) for n in 'acduvj')
b = var('b') if args.mode == 'B' else a + ctx.constant(delta * t0 % p)
Q0, Qb0 = c * t0, d * ti
if args.coords == 'quot':
    Q1, Qb1, J = Q0 * u, Qb0 * v, c * d * j
else:
    Q1, Qb1, J = u, v, j
sub = [ctx.constant(1), ctx.constant(ti), a, b * ti, Q0, Qb0, Q1, Qb1, J]
torus = [n for n in ('c', 'd') if n not in fixed]


def substitute(f):
    out = ctx.constant(0)
    cache = {}
    for e, cf in f.terms():
        term = ctx.constant(int(cf))
        for idx, ex in enumerate(e):
            if ex:
                if (idx, ex) not in cache:
                    cache[idx, ex] = sub[idx] ** ex
                term *= cache[idx, ex]
        out += term
    return out


polys = []
guard = ctx.constant(1)
for n in torus:
    guard *= G[n]
if args.mode == 'B':
    guard *= (b - a)
polys.append(G['z'] * guard - 1)
num, den = m.num0, m.den0
info = []
for k in range(1, args.k + 1):
    num, den = m.prolong(num, den)
    if k < args.kmin:
        continue
    f = substitute(num)
    cont = f.term_content()
    keep = [0 if names[i] in torus else 0 for i in range(len(names))]
    rem = tuple(e if names[i] in torus else 0 for i, e in enumerate(cont.degrees()))
    f = f // ctx.term(exp_vec=rem)
    info.append((k, len(f), f.total_degree(), f.degrees()))
    polys.append(f)
print('mode', args.mode, 'coords', args.coords, 'p', p, 'params', m.params, 'delta(A)', delta, 't0', t0,
      'fixed', fixed, 'vars', names, flush=True)
for row in info:
    print('k %d terms %d degree %d multideg %s' % row, flush=True)
if args.run:
    work = args.out or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'work')
    os.makedirs(work, exist_ok=True)
    tag = 'mode%s_%s_k%d_%s' % (args.mode, args.coords, args.k, '_'.join(free))
    src = os.path.join(work, tag + '.ms')
    with open(src, 'w') as fh:
        fh.write(','.join(names) + '\n' + str(p) + '\n' + ',\n'.join(str(f).replace(' ', '') for f in polys) + '\n')
    out = os.path.join(work, tag + '.out')
    cmd = ['timeout', str(args.seconds), '/usr/bin/msolve', '-f', src, '-o', out, '-g', '1', '-v', '2',
           '-t', str(args.threads)]
    start = time.monotonic()
    logf = os.path.join(work, tag + '.log')
    with open(logf, 'w') as lf:
        proc = subprocess.Popen(cmd, stdout=lf, stderr=subprocess.STDOUT)
        peak = 0
        while proc.poll() is None:
            try:
                with open('/proc/%d/statm' % proc.pid) as fh:
                    pass
                # timeout is the parent; find msolve child rss via /proc children
                kids = open('/proc/%d/task/%d/children' % (proc.pid, proc.pid)).read().split()
                for kid in kids:
                    with open('/proc/%s/statm' % kid) as fh:
                        peak = max(peak, int(fh.read().split()[1]) * 4)
            except Exception:
                pass
            time.sleep(0.5)
    wall = time.monotonic() - start
    res = open(out).read() if os.path.exists(out) else ''
    print('msolve rc', proc.returncode, 'wall %.1f' % wall, 'sampled peak RSS KiB', peak, 'log', logf,
          'output head:', res[:400].replace('\n', ' | '), flush=True)
    os.remove(src)
