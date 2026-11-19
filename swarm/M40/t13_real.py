"""M40 t13: the real invariant stage-9 jets over a rational slice and the sign of det M on them; then real paths.
usage: t13_real.py TAG [path h1 g1 s1 [n0]] ...     TAG = runs/<TAG>.json from m40_crt.py
Output: runs/<TAG>_real.txt (table), runs/<TAG>_paths.json"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from m40_real import Real, RUNS
tag = sys.argv[1]
R = Real(with10=True)
hgs, ev, pts = R.load(tag)
t0 = time.time()
sols = []
print('slice (h, g, s) = %s: %d real solutions from msolve; essential coordinates %s; free %s' % (hgs, len(pts), ev, R.free), flush=True)
BIG = float(os.environ.get('BIG', '1e5'))
pts = sorted(pts, key=lambda pt: max(abs(pt[n]) for n in ev))
print(' idx  max|ess|   residual        D         mu        rho       d10        q         r')
nskip = 0
for k, pt in enumerate(pts):
    size = max(abs(pt[n]) for n in ev)
    if size > BIG:
        nskip += 1
        continue
    e, res = R.complete(hgs, ev, pt)
    qn, _ = R.quantities(hgs, e)
    if qn['res'] > 1e-6 * max(1.0, size):
        print('%4d  %.1e   %.1e  (Newton completion did not converge: not used)' % (k, size, qn['res']), flush=True)
        nskip += 1
        continue
    sols.append((e, qn))
    print('%4d  %.1e   %.1e  %+.3e  %.3e  %.3e  %.3e  %+.4f  %+.4f' % (k, size, qn['res'], qn['D'], qn['mu'], qn['rho'], qn['d10'], qn['q'], qn['r']), flush=True)
print('columns of the 28 x 28 determinant:', [R.F.onames_all[j] for j in R.cols28])
print('%d real solutions not evaluated (badly scaled: largest essential coordinate > %g, or no convergence)' % (nskip, BIG))
Ds = np.array([qn['D'] for e, qn in sols])
print('real jets: %d; residual max %.1e; D > 0: %d, D < 0: %d; min |mu| %.3e; min rho %.3e; min d10 %.3e (%.0fs)'
      % (len(sols), max(qn['res'] for e, qn in sols), (Ds > 0).sum(), (Ds < 0).sum(), min(qn['mu'] for e, qn in sols),
         min(qn['rho'] for e, qn in sols), min(qn['d10'] for e, qn in sols), time.time() - t0), flush=True)
args = sys.argv[2:]
out = []
while args:
    assert args[0] == 'path'
    tgt = tuple(float(a) for a in args[1:4])
    n0 = 100
    args = args[4:]
    if args and args[0] != 'path':
        n0 = int(args[0]); args = args[1:]
    print('PATH %s -> %s' % (hgs, tgt), flush=True)
    nz = 0
    for k, (e, qn) in enumerate(sols):
        hist, status = R.track(hgs, e, tgt, n0=n0)
        Dh = np.array([h[2]['D'] for h in hist])
        ch = np.nonzero(np.sign(Dh[1:]) != np.sign(Dh[:-1]))[0]
        mus = [h[2]['mu'] for h in hist]; rhos = [h[2]['rho'] for h in hist]; d10s = [h[2]['d10'] for h in hist]
        line = '  branch %2d: %d steps, %s; sign changes of D: %d; min mu %.2e, min rho %.2e, min d10 %.2e' % (k, len(hist) - 1, status, len(ch), min(mus), min(rhos), min(d10s))
        zs = []
        for i in ch:
            ta, ea, qz = R.refine_zero(hgs, tgt, hist[i][0], hist[i][1], hist[i + 1][0], hist[i + 1][1])
            P = tuple(np.array(hgs) + ta * (np.array(tgt) - np.array(hgs)))
            zs.append(dict(tau=ta, hgs=P, D=qz['D'], mu=qz['mu'], rho=qz['rho'], d10=qz['d10'], q=qz['q'], r=qz['r'], res=qz['res'], e=ea.tolist()))
            line += '\n      ZERO of D at (h,g,s) = (%.9f, %.9f, %.9f): D %.1e, mu %.2e, rho %.3f, d10 %.3f, q %+.4f, r %+.4f, residual %.1e' % (P + (qz['D'], qz['mu'], qz['rho'], qz['d10'], qz['q'], qz['r'], qz['res']))
            nz += 1
        print(line, flush=True)
        out.append(dict(target=tgt, branch=k, status=status, steps=len(hist) - 1, zeros=zs, min_mu=min(mus), min_rho=min(rhos), min_d10=min(d10s)))
    print('PATH %s -> %s: %d zeros of D on %d real branches (%.0fs)' % (hgs, tgt, nz, len(sols), time.time() - t0), flush=True)
json.dump(out, open(os.path.join(RUNS, tag + '_paths.json'), 'w'))
