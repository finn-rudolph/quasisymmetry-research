"""Differential-polynomial helpers for the normal form.
Jet symbols: p_abc = d_psi^a d_chi^b d_t^c p, m_abc (mu), F_ac = d_psi^a d_t^c F."""
import sympy as sp
from functools import lru_cache
psi, chi, t = sp.symbols('psi chi t', real=True)
pf = sp.Function('p')(psi, chi, t)
mf = sp.Function('mu')(psi, chi, t)
Ff = sp.Function('F')(psi, t)

@lru_cache(maxsize=None)
def P(a, b, c): return sp.Symbol('p_%d_%d_%d' % (a, b, c))
@lru_cache(maxsize=None)
def M(a, b, c): return sp.Symbol('m_%d_%d_%d' % (a, b, c))
@lru_cache(maxsize=None)
def FF(a, c): return sp.Symbol('F_%d_%d' % (a, c))

def idx(s):
    n = s.name.split('_')
    return n[0], tuple(int(x) for x in n[1:])

def tojet(e):
    """sympy expression with Derivative atoms of pf, mf, Ff -> jet symbols"""
    rep = {}
    for d in e.atoms(sp.Derivative):
        cnt = {psi: 0, chi: 0, t: 0}
        for v, k in d.variable_count:
            cnt[v] += k
        f = d.expr
        if f == pf: rep[d] = P(cnt[psi], cnt[chi], cnt[t])
        elif f == mf: rep[d] = M(cnt[psi], cnt[chi], cnt[t])
        elif f == Ff: rep[d] = FF(cnt[psi], cnt[t])
        else: raise ValueError(d)
    e = e.xreplace(rep)
    return e.xreplace({pf: P(0, 0, 0), mf: M(0, 0, 0), Ff: FF(0, 0)})

def shift(s, i):
    name, ix = idx(s)
    if name == 'p':
        ix = list(ix); ix[i] += 1; return P(*ix)
    if name == 'm':
        ix = list(ix); ix[i] += 1; return M(*ix)
    if name == 'F':
        if i == 1: return sp.Integer(0)
        ix = list(ix); ix[0 if i == 0 else 1] += 1; return FF(*ix)
    raise ValueError(s)

def D(e, i):
    """total derivative w.r.t. coordinate i (0 psi, 1 chi, 2 t)"""
    e = sp.sympify(e)
    out = 0
    for s in e.free_symbols:
        sh = shift(s, i)
        if sh != 0:
            out += sp.diff(e, s)*sh
    return out

def fromjet(e, pfun, mfun, Ffun):
    """substitute explicit functions of (psi, chi, t) for the jets"""
    rep = {}
    for s in e.free_symbols:
        name, ix = idx(s)
        if name == 'p': rep[s] = sp.diff(pfun, psi, ix[0], chi, ix[1], t, ix[2])
        elif name == 'm': rep[s] = sp.diff(mfun, psi, ix[0], chi, ix[1], t, ix[2])
        elif name == 'F': rep[s] = sp.diff(Ffun, psi, ix[0], t, ix[1])
    return e.xreplace(rep)
