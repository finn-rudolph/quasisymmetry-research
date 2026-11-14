"""Check up-down (stellarator) symmetry of an axisymmetric base / seed of P_N (M3's pickles).
Up-down symmetry of an axisymmetric base: theta -> -theta, z -> -z. So B_k has no sin(m theta) terms, beta_k no
cos terms (beta odd), x_k: x_rot even in theta, y_rot and z odd (stellarator symmetry = rotation by pi about the x axis).
usage: symcheck.py seed.pkl"""
import sys, pickle, numpy as np
raw = pickle.load(open(sys.argv[1], 'rb'))
z0 = raw['z0'] if 'z0' in raw else raw
def split(a, n):     # a: [n+1, ...] coefficients cos(m th) m = n%2..n, then sin
    ms = list(range(n % 2, n + 1, 2)); nc = len(ms)
    return a[:nc], a[nc:]
odd = []
for n, b in enumerate(z0['B'], start=1):
    c, s = split(np.array(b)[:, 0], n); odd.append(('B_%d sin' % n, np.abs(s).max() if s.size else 0, np.abs(c).max()))
for n, x in enumerate(z0['x']):
    x = np.array(x)[:, 0, :]; c, s = split(x, n)
    # even part: cos for x,y; sin for z. odd part: sin for x,y; cos for z
    ev = max(np.abs(c[:, 0]).max(initial=0), np.abs(s[:, 1:]).max(initial=0))   # x_rot cos; y_rot, z sin
    od = max(np.abs(s[:, 0]).max(initial=0), np.abs(c[:, 1:]).max(initial=0))
    odd.append(('x_%d' % n, od, ev))
for n, b in enumerate(z0['beta']):
    c, s = split(np.array(b)[:, 0], n); odd.append(('beta_%d cos' % n, np.abs(c).max(), np.abs(s).max(initial=0)))
for lab, od, ev in odd: print("%-12s odd %.1e   even %.1e" % (lab, od, ev))
print("G", np.round(np.array(z0['G']), 5), "I", np.round(np.array(z0['I']), 5), "iota", np.round(np.array(z0['iota']), 5), "pp", np.round(np.array(z0['pp']), 5))
