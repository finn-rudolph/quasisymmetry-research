# Last updated 2026-11-27 14:43 by the prior-art checker of X51
"""Inspect M70's EC9 pickle: names, core variables, elimination order with pivots, core equations' sizes."""
import pickle
from pathlib import Path
root = Path(__file__).resolve().parents[2]
with (root / 'M79/scratch/tmp/evencore_q.pkl').open('rb') as fp:
    d = pickle.load(fp)
print(type(d), list(d.keys()) if isinstance(d, dict) else '')
names = d['names']
print('names', names)
print('core_vars', d['core_vars'])
for v, num, pv in d['elim']:
    (m, c), = pv.items()
    piv = ' '.join(f'{n}^{k}' for n, k in zip(names, m) if k)
    print('elim', v, 'pivot', c, piv, 'num terms', len(num))
for k in d:
    if k not in ('names', 'core_vars', 'elim'):
        x = d[k]
        print(k, type(x), len(x) if hasattr(x, '__len__') else x)
core = d['core']
ci = [names.index(n) for n in d['core_vars']]
gi, hi, si = names.index('pg'), names.index('ph'), names.index('ps')
for j, f in enumerate(core):
    mons = list(f.keys())
    other = set(n for m in mons for n, k in zip(names, m) if k and n not in d['core_vars'] + ['ph', 'pg', 'ps'])
    degc = max(sum(m[i] for i in ci) for m in mons)
    degg = max(m[gi] for m in mons); ming = min(m[gi] for m in mons)
    print('core eq', j, 'terms', len(mons), 'core deg', degc, 'g deg', ming, '..', degg, 'h deg', max(m[hi] for m in mons), 's deg', max(m[si] for m in mons), 'other vars', other)
    # degree in each core var
    print('   per core var max deg', [max(m[i] for m in mons) for i in ci])
print('log', d['log'][:3])
print('free', d['free'])
