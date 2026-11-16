"""Self-similar solutions, step 2: real constants (ka, et, a, ga) = x*(k, h), a, x^2*g at x = 1;  mod p with i in F_p.
Lam = ka + i et, 24 G3 = (-5 ka^2 - 3 et^2 - 3 ka - 2 ga a) + i (2 ga - 6 ka et - et)   (k' = -ka, h' = -et at x = 1).
All generators of actual stage <= L and their conjugates; guard: ka * ga * a * (a^2+1) * tt = 1 (optional extra guards).
msolve Groebner basis (elimination order with G/K last would be costly; plain grevlex and read the basis)."""
import sys, os, time, pickle, argparse
from m27lib import *
from flint import nmod_mpoly_ctx, Ordering
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--maxstage', type=int, default=99)
ap.add_argument('--strain', type=int, default=0)      # 1: add guard s != 0;  -1: impose s = 0
ap.add_argument('--timeout', type=int, default=900)
ap.add_argument('--tag', default='ss2')
A = ap.parse_args()
p = A.p; I = sqrtm1(p)
d = pickle.load(open(os.path.join(RUNS, 'selfsim_L%d.pkl' % A.L), 'rb'))
cn = d['names']
ms = sorted(set(int(n[1:]) for n in cn if n[0] in 'GK'))
rn = ['ka', 'et', 'a', 'ga'] + [pre + str(m) for m in ms if m >= 5 for pre in ('G', 'K')] + ['tt']
C = nmod_mpoly_ctx.get(rn, p, Ordering.degrevlex)
g = dict(zip(rn, C.gens()))
ka, et, a, ga = g['ka'], g['et'], g['a'], g['ga']
i24 = pow(24, -1, p)
re3 = (ka * ka * (-5) + et * et * (-3) + ka * (-3) + ga * a * (-2)) * i24
im3 = (ga * 2 + ka * et * (-6) - et) * i24
img = {'Lam': ka + et * I, 'Lamb': ka + et * (p - I), 'G3': re3 + im3 * I, 'K3': re3 + im3 * (p - I)}
for m in ms:
    if m >= 5:
        img['G%d' % m] = g['G%d' % m]; img['K%d' % m] = g['K%d' % m]
swap = {'Lam': 'Lamb', 'Lamb': 'Lam'}
for m in ms:
    swap['G%d' % m] = 'K%d' % m; swap['K%d' % m] = 'G%d' % m
src = nmod_mpoly_ctx.get(cn, p, Ordering.degrevlex)
def conv(dct):
    out = {}
    for mon, co in dct.items():
        out[mon] = int(co.p) * pow(int(co.q), -1, p) % p
    return src.from_dict(out)
polys = []
names = []
stage = lambda nm: int(nm.split('_')[1]) + 4 + int(nm.split('^')[1].split('_')[0])
for nm, dct in d['polys'].items():
    if stage(nm) > A.maxstage:
        continue
    f = conv(dct)
    polys.append(f.compose(*[img[n] for n in cn], ctx=C)); names.append(nm)
    polys.append(f.compose(*[img[swap[n]] for n in cn], ctx=C)); names.append(nm + 'c')
print('%d equations in %s' % (len(polys), rn), flush=True)
# strain: 4 ka s = -2 ka a + 4 ka et - 4 (ka^2 + et^2) a - (1 + a^2) ga     (x = 1, a' = 0, (ka)' -> k' a = -ka a)
s4k = ka * a * (-2) + ka * et * 4 - (ka * ka + et * et) * a * 4 - (a * a + 1) * ga
guard = ka * ga * a * (a * a + 1)
if A.strain == 1:
    guard = guard * s4k
if A.strain == -1:
    polys.append(s4k)
polys.append(guard * g['tt'] - 1)
path = os.path.join(RUNS, '%s_L%d.ms' % (A.tag, A.L))
vs = write_msolve(path, rn, polys, p)
t0 = time.time()
rc, dt, txt = run_msolve(path, timeout=A.timeout)
print('msolve rc %d %.1fs unit=%s' % (rc, dt, ms_is_unit(txt)))
body = txt[txt.find('['):]
els = body.strip().rstrip(':').strip('[]').split(',\n')
print('basis: %d elements' % len(els))
for e in els[:25]:
    print('   ', e.strip()[:300])
