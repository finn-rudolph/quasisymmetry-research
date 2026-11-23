# Last updated 2026-11-23 19:00 by M83 (Claude Fable 5.2)
"""M83: the weighted chart at infinity of a chart-N line system (JSON of swarm/M72/prior/chart72.py --json).
chart(S, P, w, kv, t0=None): x_i = y_i tau^(-w_i), x_k = tau^(-1) (w_k = 1); every row f -> F = tau^D f (total
transform, D = its w-degree). Returns (ring variable names, list of Singular polynomial strings, labels, D list).
t0 = None keeps t as a ring variable."""
import json, subprocess, os
def chart(S, P, w, kv, t0=None, maxtau=None):
    names = S['vars']; k = names.index(kv); assert w[k] == 1
    ynames = (['t'] if t0 is None else []) + ['tau'] + ['y_' + n for i, n in enumerate(names) if i != k]
    out, labels, Ds = [], [], []
    for p_ in S['polys']:
        d = {}
        for kk, e, c in p_['terms']:
            kk = int(kk)
            if t0 is None:
                key = (kk, tuple(e)); v = int(c) % P
            else:
                key = (0, tuple(e)); v = int(c) % P * pow(t0, kk, P) % P
            d[key] = (d.get(key, 0) + v) % P
        d = {e: v for e, v in d.items() if v}
        if not d:
            continue
        D = max(sum(wi * ei for wi, ei in zip(w, e)) for _, e in d)
        terms = []
        for (kk, e), v in d.items():
            te = D - sum(wi * ei for wi, ei in zip(w, e))
            if maxtau is not None and te > maxtau:
                continue
            mono = ('*t^%d' % kk if kk else '') + ('*tau^%d' % te if te else '') + \
                ''.join('*y_%s^%d' % (n, ei) for i, (n, ei) in enumerate(zip(names, e)) if i != k and ei)
            terms.append('%d%s' % (v, mono))
        out.append('+'.join(terms)); labels.append(p_['label']); Ds.append(D)
    return ynames, out, labels, Ds
def singular(code, timeout=900, mem_kb=3000000):
    r = subprocess.run('ulimit -v %d; Singular -q' % mem_kb, shell=True, input=code, capture_output=True, text=True, timeout=timeout)
    return '\n'.join(l for l in r.stdout.split('\n') if not l.startswith('// **')) + r.stderr[-800:]
