"""helpers for M35: cached run of the engine, conversions"""
import os, pickle, time
from pline import *

HERE = os.path.dirname(os.path.abspath(__file__))


def run_engine(nmax=6, verbose=False, cache=True, **kw):
    """returns (B, dict of condition polynomials, dict of extra data); cached in runs/engine_L<nmax>.pkl"""
    B = make_base(**kw)
    fn = os.path.join(HERE, 'runs', 'engine_L%d.pkl' % nmax)
    if cache and os.path.exists(fn) and not kw:
        d = pickle.load(open(fn, 'rb'))
        if d['names'] == B.names:
            conv = lambda dd: B.ctx.from_dict(dd)
            return B, {k: conv(v) for k, v in d['cond'].items()}, {k: conv(v) for k, v in d['extra'].items()}
    L = LineSystem(B, verbose=verbose)
    for n in range(1, nmax + 1):
        L.solve(n)
    extra = {}
    # level-2 quantities
    ux, uc, F = L.useries(2)
    Fs = L.Fser(3)
    G = L.bx.mul(Fs.trunc(1).dx(), 2) + L.beta.conj().mul(Fs.dwb(), 2) + L.beta.mul(Fs.dw(), 2)
    kap = CP(B, B.one, -B.a0)
    G10k = G.get(1, 0) * kap
    assert B.iszero(G10k.re)
    extra['g'] = B.red(2 * G10k.im * B.Qv)
    ucx = uc.trunc(0).dx().get(0, 0)
    extra['s_u'] = B.red(ux.get(1, 0).im - ucx.im * fq(Fraction(1, 2)))
    for n, v in L.qn.items():
        extra['q%d_slaved' % n] = v
    if cache and not kw:
        os.makedirs(os.path.join(HERE, 'runs'), exist_ok=True)
        pickle.dump({'names': B.names, 'cond': {k: v.to_dict() for k, v in L.cond.items()},
                     'extra': {k: v.to_dict() for k, v in extra.items()}}, open(fn, 'wb'))
    return B, dict(L.cond), extra


def clearKI(B, f):
    """multiply by K0^deg_KI(f) and reduce: KI-free polynomial, and the exponent"""
    if f.is_zero():
        return f, 0
    e = f.degrees()[B.iKI]
    g = B.red(f * B.K0 ** e)
    assert g.is_zero() or g.degrees()[B.iKI] == 0
    return g, e


def clearQ(B, f):
    if f.is_zero():
        return f, 0
    e = f.degrees()[B.iQ]
    g = B.red(f * (1 + B.a0 ** 2) ** e)
    assert g.is_zero() or g.degrees()[B.iQ] == 0
    return g, e
