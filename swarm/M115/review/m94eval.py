# Last updated 2026-11-28 02:04 by M115 (Claude Opus 5.5)
"""M115 check B: the experiment's equations at a genuine real stage-9 jet with h s g_1 != 0.

The jet: M94's certified real (AX0) stage-9 jet over (h, s) = (0.5268..., -0.11304...), g_1 = 0.20732... (graph
6aa2ca0d: a point where stage 9 FAILS), in STATEMENT.md's frame, as M113 wrote it (swarm/M113/runs/m94jet_52560m.txt,
170 digits; M113 checked it is in J_9(h, s, g_1) with stmt.py: residuals <= 6e-173).

1. The experiment's recurrence (astra/jet_equations.py, recurrence(8): no substitution, no units) is translated line
   by line from its Singular text into mpmath (200 digits) with the data a_n = [x^n y] chi, v_n = [x^n] u_y,
   d_n = [x^n] u_z, c_n = [x^(n-1) y] u_x, w_n^j = [x^(n-j) y^j] u_x, h, s, g read off the jet.  Checked:
   (a) every reconstructed coefficient P_{n+1} (chi) and U_n (u) equals the jet's coefficient ("the operations
       reconstruct the coefficients of any given jet");
   (b) every rel() argument (the coefficients of Delta D and the parameter equation) vanishes at the jet;
   (c) PROOF (2) and (3).
2. The five case-I polynomials p_i(V, Y, X) of PROOF Sec. 3 (verify.projection_inputs(1), from the experiment's code,
   Singular) vanish at V = v2, Y = d3 + h v2, X = d2 and the jet's (h, s, g): so this failure point of stage 9 lies
   in the exceptional set of the generic argument, as it must.
usage: swarm/sw run M115 swarm/M115/review/m94eval.py
"""
import os, re, sys
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(HERE, '..', 'astra'))
sys.dont_write_bytecode = True
import mpmath
from mpmath import mpf
mpmath.mp.dps = 200
from jet_equations import recurrence
import verify

# ---------------------------------------------------------------- the jet
chi, u = {}, [{}, {}, {}]
for line in open(os.path.join(ROOT, 'swarm', 'M113', 'runs', 'm94jet_52560m.txt')):
    if line.startswith('#'):
        continue
    name, a, b, c, val = line.split()
    m = (int(a), int(b), int(c))
    (chi if name == 'chi' else u['xyz'.index(name[1])])[m] = mpf(val)
cf = lambda P, m: P.get(m, mpf(0))
h = cf(chi, (1, 1, 0)); s = (cf(u[0], (0, 1, 0)) + cf(u[1], (1, 0, 0))) / 2
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M113'))
import stmt


class K:
    zero = mpf(0); one = mpf(1)
    c = staticmethod(lambda q: mpf(q.numerator) / q.denominator)
    iszero = staticmethod(lambda v: v == 0)


_, _, g = stmt.parameters(chi, u, K)
print('jet: h = %s, s = %s, g = %s' % (mpmath.nstr(h, 20), mpmath.nstr(s, 20), mpmath.nstr(g, 20)))
env = {'h': h, 's': s, 'g': g}
for n in range(2, 9):
    env['a%d' % n] = cf(chi, (n, 1, 0)); env['v%d' % n] = cf(u[1], (n, 0, 0)); env['d%d' % n] = cf(u[2], (n, 0, 0))
    env['c%d' % n] = cf(u[0], (n - 1, 1, 0))
    for j in range(3, n + 1, 2):
        env['w%dy%d' % (n, j)] = cf(u[0], (n - j, j, 0))
scale = max(abs(v) for v in list(chi.values()) + [x for c in u for x in c.values()])

# ---------------------------------------------------------------- 1. the recurrence, evaluated
src = recurrence(8)
num = re.compile(r'(?<![A-Za-z0-9_.])(\d+)(?![A-Za-z0-9_.])')
lines = src.splitlines()
inproc = False
rels, recon = [], []
for line in lines:
    if line.startswith('proc rel'):
        inproc = True; continue
    if inproc:
        if line == '}':
            inproc = False
        continue
    if line.startswith('poly ') and '=' in line:
        name, expr = line[5:].rstrip(';').split('=', 1)
        env[name] = eval(num.sub(r"mpf('\1')", expr.replace('^', '**')), {'mpf': mpf}, env)
        mm = re.fullmatch(r'P(\d+)j(\d+)j(\d+)j(\d+)', name)
        if mm:
            m = tuple(int(x) for x in mm.groups()[1:])
            recon.append(('chi', m, env[name], cf(chi, m)))
        mm = re.fullmatch(r'U(\d+)m(\d)j(\d+)j(\d+)j(\d+)', name)
        if mm:
            comp = int(mm.group(2)); m = tuple(int(x) for x in mm.groups()[2:])
            recon.append(('u' + 'xyz'[comp], m, env[name], cf(u[comp], m)))
    elif line.startswith('rel(') and line.endswith(');'):
        expr = line[4:-2]
        rels.append(eval(num.sub(r"mpf('\1')", expr.replace('^', '**')), {'mpf': mpf}, env))
    elif line.startswith(('ring ', 'option', 'ideal ', 'attrib', 'poly rr')) or not line.strip():
        continue
    else:
        raise SystemExit('unparsed line: ' + line[:120])
nchi = sum(1 for r in recon if r[0] == 'chi'); nu = len(recon) - nchi
dmax = max(abs(a - b) for _, _, a, b in recon)
jet_monos = sum(1 for m in chi if 2 <= sum(m) <= 9) + sum(1 for c in u for m in c if 1 <= sum(m) <= 8)
print('1a. reconstructed coefficients: %d of chi (degrees 2..9), %d of u (degrees 1..8); jet has %d such monomials;'
      ' max |reconstructed - jet| = %s (jet scale %s)' % (nchi, nu, jet_monos, mpmath.nstr(dmax, 3),
                                                          mpmath.nstr(scale, 3)))
seen = {(r[0], r[1]) for r in recon}
rest = [abs(v) for m, v in chi.items() if 2 <= sum(m) <= 9 and ('chi', m) not in seen] + \
       [abs(v) for c in range(3) for m, v in u[c].items() if 1 <= sum(m) <= 8 and ('u' + 'xyz'[c], m) not in seen]
print('1a. the jet\'s other %d coefficients in these degrees (sigma-parity zeros): max |value| = %s'
      % (len(rest), mpmath.nstr(max(rest), 3)))
ok0 = max(rest) == 0
rmax = max(abs(r) for r in rels)
print('1b. %d rel() equations (Delta D coefficients, n = 2..8, and the parameter equation): max |value| = %s'
      % (len(rels), mpmath.nstr(rmax, 3)))
a2, c2, d2, v2, d3 = env['a2'], env['c2'], env['d2'], env['v2'], env['d3']
e2 = g - (-2 * c2 + 8 * (h - s) * d2 + 4 * a2 - 16 * s**2 * h + 20 * s * h**2 - 4 * h**3 - 4 * h)
e3 = 8*h*c2 - 32*d2**2 + (32*h**2 - 96*s*h - 4)*d2 - 64*s**2*h**2 + 48*s*h**3 - 8*s*h - 2*s*g
print('1c. PROOF (2): %s;  PROOF (3): %s' % (mpmath.nstr(e2, 3), mpmath.nstr(e3, 3)))
ok1 = ok0 and dmax < mpf('1e-150') and rmax < mpf('1e-150') and abs(e2) < mpf('1e-150') and abs(e3) < mpf('1e-150')
# control: a perturbed datum must break (b)
# ---------------------------------------------------------------- 2. the case-I polynomials
polys = verify.projection_inputs(1)
pt = {'v': v2, 'y': d3 + h * v2, 'x': d2}
worst = mpf(0)
for i, p in enumerate(polys, 1):
    val = mpf(0); size = mpf(0)
    for (v, y, x, eh, es, eg), q in p.items():
        term = mpf(q.numerator) / q.denominator * pt['v']**v * pt['y']**y * pt['x']**x * h**eh * s**es * g**eg
        val += term; size += abs(term)
    rel = abs(val) / size
    worst = max(worst, rel)
    print('2. p_%d: %d terms, |p_%d(jet)| / sum|terms| = %s' % (i, len(p), i, mpmath.nstr(rel, 3)))
ok2 = worst < mpf('1e-140')
# control: the same polynomials at a perturbed point do not vanish
pt2 = {'v': v2 * (1 + mpf('1e-6')), 'y': pt['y'], 'x': pt['x']}
ctl = []
for p in polys:
    val = sum(mpf(q.numerator) / q.denominator * pt2['v']**v * pt2['y']**y * pt2['x']**x * h**eh * s**es * g**eg
              for (v, y, x, eh, es, eg), q in p.items())
    ctl.append(abs(val))
print('2. control (V perturbed by 1e-6 relative): |p_i| = %s' % ', '.join(mpmath.nstr(c, 3) for c in ctl))
ok3 = all(c > mpf('1e-12') for c in ctl)
print('RESULT: recurrence reproduces the jet and its equations vanish: %s; the five case-I polynomials vanish at the '
      'jet: %s; control: %s' % (ok1, ok2, ok3))
sys.exit(0 if (ok1 and ok2 and ok3) else 3)
