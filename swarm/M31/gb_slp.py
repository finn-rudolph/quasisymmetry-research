"""M31: Buchberger's algorithm with every reduction logged as an SLP step (see slp.py).

The point: a Bezout identity  target = sum u_j p_j  written out explicitly can have coefficients with thousands of
digits, while the same derivation as a straight-line program (S-polynomials and their reductions, with sharing of
intermediate elements) stays small.  Works on the cofactors of SLP elements that carry a common shadow.
"""
import time
from flint import fmpq


def _lm(f):
    return f.monoms()[0]


def _div(m, n):
    """m / n for exponent tuples, or None"""
    out = []
    for a, b in zip(m, n):
        if a < b:
            return None
        out.append(a - b)
    return tuple(out)


def tracked_gb(S, idxs, verbose=True, max_pairs=20000, tag='gb'):
    """Groebner basis (degrevlex of S.ctx) of the cofactors of the elements idxs.  Returns the list of element indices
    of the (not necessarily reduced) basis; every new element is an SLP step."""
    ctx = S.ctx
    t0 = time.time()
    sh = S.shadow(idxs[0])
    basis = []
    def poly(k):
        return S.cof(k)
    def mono(m, c=1):
        return ctx.from_dict({tuple(m): fmpq(c) if not isinstance(c, fmpq) else c})
    def reduce_full(f, mult):
        """top-reduce f by the basis, then tail-reduce; mult: dict index -> multiplier polynomial (accumulated: f_out = f_in - sum mult_k e_k)"""
        r = ctx.from_dict({})
        while not f.is_zero():
            m = _lm(f); c = f.leading_coefficient()
            done = False
            for k in basis:
                pk = poly(k)
                q = _div(m, _lm(pk))
                if q is not None:
                    t = mono(q, c / pk.leading_coefficient())
                    f = f - t * pk
                    mult[k] = mult[k] + t if k in mult else t
                    done = True
                    break
            if not done:
                lt = mono(m, c)
                r = r + lt
                f = f - lt
        return r
    def add(k):
        basis.append(k)
    # inter-reduce the input: process in order of increasing leading monomial degree
    pairs = []
    def lcm(a, b):
        return tuple(max(x, y) for x, y in zip(a, b))
    def push_pairs(knew):
        mn = _lm(poly(knew))
        for k in basis:
            if k == knew:
                continue
            mk = _lm(poly(k))
            L = lcm(mn, mk)
            if all(x == 0 or y == 0 for x, y in zip(mn, mk)):
                continue                      # product criterion
            pairs.append((sum(L), L, k, knew))
    inputs = sorted(idxs, key=lambda k: (sum(_lm(poly(k))), len(poly(k))))
    for k in inputs:
        f = poly(k)
        mult = {}
        r = reduce_full(f, mult)
        if r.is_zero():
            continue
        if mult:
            knew = S.step([(k, S.one)] + [(j, -m) for j, m in mult.items()])
            if not (sh - S.one).is_zero():
                S.sh[knew] = sh
        else:
            knew = k
        add(knew); push_pairs(knew)
    npair = 0
    while pairs:
        pairs.sort(key=lambda t: (t[0], t[1]))
        d, L, i, j = pairs.pop(0)
        if i not in basis or j not in basis:
            continue
        # chain criterion: some other basis element's lm divides L and both partner pairs are gone already
        skip = False
        for k in basis:
            if k in (i, j):
                continue
            if _div(L, _lm(poly(k))) is not None:
                li = lcm(_lm(poly(i)), _lm(poly(k))); lj = lcm(_lm(poly(j)), _lm(poly(k)))
                if li != L and lj != L:
                    skip = True; break
        if skip:
            continue
        npair += 1
        pi, pj = poly(i), poly(j)
        ti = mono(_div(L, _lm(pi)), 1 / pi.leading_coefficient())
        tj = mono(_div(L, _lm(pj)), 1 / pj.leading_coefficient())
        s = ti * pi - tj * pj
        mult = {}
        r = reduce_full(s, mult)
        if r.is_zero():
            continue
        terms = {i: ti, j: -tj}
        for k, m in mult.items():
            terms[k] = terms[k] - m if k in terms else -m
        knew = S.step(list(terms.items()))
        if not (sh - S.one).is_zero():
            S.sh[knew] = sh
        # remove basis elements whose leading monomial is divisible by the new one (they stay as SLP elements)
        mn = _lm(poly(knew))
        add(knew); push_pairs(knew)
        if verbose and (npair % 20 == 0 or len(poly(knew)) <= 3):
            print('   [%s] pair %d: new element %d, lm %s, %d terms, max coefficient digits %d; basis %d, pairs %d (%.1fs)'
                  % (tag, npair, knew, [e for e in mn if e] or 0, len(poly(knew)), max(len(str(c.p)) for c in poly(knew).coeffs()), len(basis), len(pairs), time.time() - t0), flush=True)
        if poly(knew).is_constant():
            break
        if npair > max_pairs:
            raise RuntimeError('too many pairs')
    return basis


def express(S, basis, target):
    """target (polynomial) = sum q_k cof(basis_k): returns the index of the element shadow * target, or None"""
    ctx = S.ctx
    f = target + S.zero
    mult = {}
    while not f.is_zero():
        m = _lm(f); c = f.leading_coefficient()
        done = False
        for k in basis:
            pk = S.cof(k)
            q = _div(m, _lm(pk))
            if q is not None:
                t = ctx.from_dict({q: c / pk.leading_coefficient()})
                f = f - t * pk
                mult[k] = mult[k] + t if k in mult else t
                done = True
                break
        if not done:
            return None
    return S.step(list(mult.items()), strip=False)
