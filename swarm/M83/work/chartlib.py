# Last updated 2026-11-24 10:15 by M83 (Claude Fable 5.2)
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
    # M83_SING_KB / M83_SING_TMO (environment) raise the limits, e.g. for cluster jobs
    mem_kb = max(mem_kb, int(os.environ.get('M83_SING_KB', 0))); timeout = max(timeout, float(os.environ.get('M83_SING_TMO', 0)))
    r = subprocess.run('ulimit -v %d; Singular -q' % mem_kb, shell=True, input=code, capture_output=True, text=True, timeout=timeout)
    return '\n'.join(l for l in r.stdout.split('\n') if not l.startswith('// **')) + r.stderr[-800:]


def chart5(S, P, w, cv, t0=None, maxtau=None, mintau=0):
    """The chart cv of the w-closure for the five jet unknowns (the inverse row is dropped): x_c = tau^(-w_c),
    x_i = y_i tau^(-w_i) (i != c); for w_c > 1 this is the mu_{w_c}-cover of the chart. Rows as dicts
    {(t-exponent, tau-exponent, e_1..e_4 for the y in the order of names without c): coefficient mod P}; with t0
    the t-exponent is 0. Returns (y names, list of dicts, labels, degrees)."""
    names = S['vars'][:5]; c = names.index(cv)
    yn = ['y_' + n for i, n in enumerate(names) if i != c]
    out, labels, Ds = [], [], []
    for p_ in S['polys']:
        if p_['label'] == 'inv':
            continue
        d = {}
        for kk, e, co in p_['terms']:
            kk = int(kk); e = tuple(e[:5])
            if t0 is None:
                key = (kk, e); v = int(co) % P
            else:
                key = (0, e); v = int(co) % P * pow(t0, kk, P) % P
            d[key] = (d.get(key, 0) + v) % P
        d = {a: v for a, v in d.items() if v}
        if not d:
            continue
        D = max(sum(wi * ei for wi, ei in zip(w, e)) for _, e in d)
        r = {}
        for (kk, e), v in d.items():
            te = D - sum(wi * ei for wi, ei in zip(w, e))
            if (maxtau is not None and te > maxtau) or te < mintau:
                continue
            r[(kk, te) + tuple(x for i, x in enumerate(e) if i != c)] = v
        out.append(r); labels.append(p_['label']); Ds.append(D)
    return yn, out, labels, Ds


def pstr5(r, yn, with_t=True):
    """Singular / msolve string of a chart5 row; variables t, tau, yn."""
    vs = ['t', 'tau'] + list(yn)
    return '+'.join('%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(vs, key) if a)) for key, v in r.items()) or '0'


def toric_setup(spec):
    """spec: 'vars=T,U,V,R,m;bd=T,U;a2v=T^-2;a3v=V*T^-3;...' -> (V, bd, A) with A[i] the exponent vector of the image
    of the i-th jet unknown (a2v, a3v, s1v, nr2, nr3)."""
    d = dict(item.split('=', 1) for item in spec.split(';'))
    V = d['vars'].split(','); bd = d['bd'].split(',')
    def mono(s):
        e = [0] * len(V)
        if s.strip() in ('1', ''):
            return e
        for f in s.split('*'):
            n, _, a = f.partition('^'); e[V.index(n)] += int(a) if a else 1
        return e
    return V, bd, [mono(d[n]) for n in ('a2v', 'a3v', 's1v', 'nr2', 'nr3')]


def toric_transform(rows, V, bd, A, k=None, tv=None, mins=None, ret_mins=False):
    """rows: list of dicts {(t-exponent, e5 tuple): coefficient}. Each term goes to the Laurent monomial of the chart;
    per row the boundary variables are shifted so that the row is a polynomial without a monomial factor in them.
    The shifts are the minima over the FULL row; for truncated rows pass them as mins (list, one vector per row,
    from a full-row call with ret_mins=True; they depend on the supports only). With k, the terms divisible by
    theta^k are dropped (theta = the product of the variables tv, default all boundary variables): the generators
    of J_k = I + theta^k. Returns list of dicts {(t-exponent,) + exponents in V: coefficient} (and the minima)."""
    bi = [V.index(b) for b in bd]
    ti = [V.index(b) for b in (tv or bd)]
    out, allm = [], []
    for n, r in enumerate(rows):
        tr = {}
        for (kt, e), c in r.items():
            u = tuple(sum(A[i][j] * e[i] for i in range(5)) for j in range(len(V)))
            tr[(kt, u)] = c
        if mins is not None:
            mn = list(mins[n])
        else:
            mn = [min(u[j] for _, u in tr) for j in range(len(V))]
            for j in range(len(V)):
                if j not in bi:
                    assert mn[j] >= 0, 'negative exponent of the affine variable %s' % V[j]
                    mn[j] = 0
        allm.append(mn)
        res = {}
        for (kt, u), c in tr.items():
            uu = tuple(u[j] - mn[j] for j in range(len(V)))
            assert min(uu) >= 0
            if k is not None and all(uu[j] >= k for j in ti):
                continue
            res[(kt,) + uu] = c
        out.append(res)
    return (out, allm) if ret_mins else out
