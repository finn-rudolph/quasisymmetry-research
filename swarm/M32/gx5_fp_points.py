"""M32 gx5: does the solution set of a reduced system (msolve file mod a SMALL prime p) have an F_p-rational point?
For all values (c1, c2) in F_p^2 of two chosen variables the specialised system is written to a temporary file and
msolve -g 2 decides whether it is the unit ideal (4 processes in parallel on cores 6-9).  Output: number of non-unit
specialisations (0 = no F_p-rational point with these two coordinates in F_p, i.e. no F_p-rational point at all).
usage: gx5_fp_points.py in.ms var1 var2 [timeout per run = 30]"""
import sys, os, subprocess, tempfile, itertools
from concurrent.futures import ThreadPoolExecutor
from flint import nmod_mpoly_ctx, Ordering
src, v1, v2 = sys.argv[1], sys.argv[2], sys.argv[3]
tmo = int(sys.argv[4]) if len(sys.argv) > 4 else 30
lines = open(src).read().strip().split('\n')
names = lines[0].split(','); p = int(lines[1])
ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
G = list(ctx.gens()); gi = {n: i for i, n in enumerate(names)}


def parse(s):
    d = {}
    for term in s.replace('-', '+-').split('+'):
        if not term:
            continue
        e = [0] * len(names); c = 1
        for fac in term.split('*'):
            if fac.lstrip('-')[0].isdigit():
                c = c * int(fac) % p
            elif '^' in fac:
                v, k = fac.split('^'); e[gi[v]] += int(k)
            else:
                e[gi[fac]] += 1
        key = tuple(e); d[key] = (d.get(key, 0) + c) % p
    return ctx.from_dict(d)


polys = [parse(l.rstrip(',')) for l in lines[2:]]
keep = [n for n in names if n not in (v1, v2)]
tmp = tempfile.mkdtemp(prefix='gx5_', dir=os.environ.get('GX5_TMP', '/tmp'))
jobs = []
for c1, c2 in itertools.product(range(p), repeat=2):
    imgs = list(G)
    imgs[gi[v1]] = ctx.from_dict({(0,) * len(names): c1}); imgs[gi[v2]] = ctx.from_dict({(0,) * len(names): c2})
    out = [f.compose(*imgs) for f in polys]
    out = [f for f in out if not f.is_zero()]
    if any(f.is_constant() for f in out):
        continue                                   # a non-zero constant: unit ideal
    path = os.path.join(tmp, 'f_%d_%d.ms' % (c1, c2))
    with open(path, 'w') as fh:
        fh.write(','.join(keep) + '\n%d\n' % p + ',\n'.join(str(f).replace(' ', '') for f in out) + '\n')
    jobs.append((c1, c2, path))


def run(job):
    c1, c2, path = job
    try:
        subprocess.run(['taskset', '-c', '6-9', 'timeout', str(tmo), 'msolve', '-g', '2', '-t', '1', '-f', path, '-o', path + '.out'],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        txt = open(path + '.out').read().replace(' ', '').replace('\n', '') if os.path.exists(path + '.out') else ''
    except Exception:
        txt = ''
    unit = txt.endswith('[1]:')
    res = 'unit' if unit else ('nonunit' if txt else 'timeout')
    for f in (path, path + '.out'):
        if os.path.exists(f):
            os.remove(f)
    return (c1, c2, res)


with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run, jobs))
os.rmdir(tmp)
non = [(c1, c2) for c1, c2, r in results if r == 'nonunit']
tout = [(c1, c2) for c1, c2, r in results if r == 'timeout']
print('%s mod %d, fixed (%s, %s): %d specialisations, %d trivially unit, %d unit by msolve, %d NON-UNIT %s, %d timeouts %s'
      % (os.path.basename(src), p, v1, v2, p * p, p * p - len(jobs), len(jobs) - len(non) - len(tout), len(non), non[:10], len(tout), tout[:5]))
