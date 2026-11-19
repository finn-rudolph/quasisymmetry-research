"""M40 pointwise tests at the invariant stage-9 jets over a slice (h, g, s), exact mod p.

solve_points(...)   : msolve parametrisation (prime field) of a zero-dimensional system; the solutions are returned as
                      Galois orbits: for each irreducible factor phi of the eliminating polynomial w the field
                      K = F_p[theta]/phi and the coordinates of the generic point of the orbit in K.  Verified by
                      substitution into the equations.
Orbit tests         : rank of the linearised odd system M (28 x 32 at stage 9) over K, its kernel, the projection of the
                      kernel to (dP, du11), and the prescribed-velocity test v in pi(ker M) (theorem.md, statement (R)).
"""
import os, ast, time
from flint import nmod_poly, fq_default_ctx, fmpz_mod_poly_ctx, fmpz_mod_ctx
from qslib import msolve


def parse_param(txt):
    """msolve output in a prime field for a zero-dimensional system: returns dict(p, vars, lf, w, den, par) with
    polynomials as coefficient lists (low degree first); x_i = -par_i(theta) / (c_i den(theta))."""
    body = txt.strip()
    assert body.endswith(':'), 'truncated msolve output'
    body = body[:-1]
    data = ast.literal_eval(body)
    if data == [-1]:
        return dict(dim=-1)
    if data[0] == 1:
        return dict(dim=1)
    assert data[0] == 0
    p, nv, deg, vars_, lf, rest = data[1]
    assert rest[0] == 1
    lw, lwp, par = rest[1]
    pars = []
    for v in par:          # char 0: [[deg, coefs], c]; prime field: [[deg, coefs]]
        pars.append((v[0][1], v[1] if len(v) > 1 else 1))
    return dict(dim=0, p=p, vars=list(vars_), lf=lf, deg=deg, w=lw[1], den=lwp[1], par=pars)


class Orbit:
    def __init__(self, K, phi, mult, coords):
        self.K, self.phi, self.mult, self.coords = K, phi, mult, coords
        self.deg = K.degree()


def solve_points(polys, variables, p, path, timeout=600, threads=4, verify=True):
    """polys: nmod_mpoly list (zero-dimensional ideal expected); variables: names to declare.  Returns
    (status, orbits): status 'empty' | 'positive-dimensional' | 'ok' | 'no-answer'."""
    info = msolve.write_input(path, polys, p, variables=variables)
    run = msolve.run_msolve(info.path, info.path + '.sol', timeout=timeout, mode='solve', threads=threads)
    if not run.answer.ok:
        return 'no-answer: ' + run.answer.reason, []
    P = parse_param(open(info.path + '.sol').read())
    for f in (info.path, info.path + '.sol'):
        try:
            os.remove(f)
        except OSError:
            pass
    if P['dim'] == -1:
        return 'empty', []
    if P['dim'] == 1:
        return 'positive-dimensional', []
    Rp = fmpz_mod_poly_ctx(fmpz_mod_ctx(p))
    w = Rp(P['w']); den = Rp(P['den'])
    vars_ = P['vars']
    nv = len(vars_)
    orbits = []
    names = list(polys[0].context().names())
    for phi, mult in w.factor()[1]:
        K = fq_default_ctx(modulus=phi)          # degree 1: the prime field, with gen() = the root

        def ev(coefs, K=K, phi=phi):
            r = Rp([int(c) % p for c in coefs]) % phi
            return K([int(c) for c in r.coeffs()])
        theta = K.gen()
        dinv = ev(P['den'])
        if dinv.is_zero():
            orbits.append(Orbit(K, phi, mult, None))        # multiple root: the parametrisation is not valid here
            continue
        dinv = dinv.inverse()
        npar = len(P['par'])
        found = None
        for sign in (-1, 1):      # msolve's sign convention is fixed by substitution into the equations
            coords = {}
            for i in range(npar):
                v, c = P['par'][i]
                coords[vars_[i]] = K(sign) * ev(v) * dinv * K(pow(int(c) % p, -1, p))
            if npar == nv - 1:
                lf = P['lf']
                acc = theta
                for i in range(nv - 1):
                    if lf[i]:
                        acc = acc - K(int(lf[i]) % p) * coords[vars_[i]]
                coords[vars_[nv - 1]] = acc * K(pow(int(lf[nv - 1]) % p, -1, p))
            if all(eval_poly(f, names, coords, K).is_zero() for f in polys):
                found = coords
                break
        assert found is not None, 'parametrisation does not satisfy the equations with either sign'
        orbits.append(Orbit(K, phi, mult, found))
    return 'ok', orbits


def eval_poly(f, names, vals, K, cache=None):
    """evaluate an nmod_mpoly at a point with coordinates in K (dict name -> K element; missing names must not occur)"""
    if cache is None:
        cache = {}
    tot = K(0)
    for exps, c in f.to_dict().items():
        t = K(int(c))
        for i, e in enumerate(exps):
            if e:
                key = (i, e)
                pw = cache.get(key)
                if pw is None:
                    pw = vals[names[i]] ** e
                    cache[key] = pw
                t = t * pw
        tot = tot + t
    return tot


def full_point(B, Rd, coords, K, free_vals=None):
    """all even kernel coordinates at a point: essential ones from coords, eliminated ones through esub, free ones 0
    (or free_vals: name -> int).  Returns dict name -> K element."""
    names = B['names']
    vals = {}
    for n in Rd['ev']:
        vals[n] = coords[n]
    for n in Rd['free']:
        if n in B.get('extra_vars', ()):
            continue
        vals[n] = K(int((free_vals or {}).get(n, 0)))
    for n in B['params']:
        raise ValueError('pointwise evaluation needs numeric parameters')
    cache = {}
    out = dict(vals)
    for i, n in enumerate(names):
        if n in Rd['elim']:
            out[n] = eval_poly(Rd['esub'][i], names, vals, K, cache)
    return out


def odd_matrix_at(B, model, vals, K):
    """the linearised odd system at a point: (rows, cols, matrix as list of lists over K)"""
    names = B['names']
    cols = model.onames_all
    ci = {n: j for j, n in enumerate(cols)}
    cache = {}
    mat = []
    labels = []
    for st, mon, d in B['odd']:
        row = [K(0)] * len(cols)
        for n, f in d.items():
            row[ci[n]] = eval_poly(f, names, vals, K, cache)
        mat.append(row); labels.append((st, mon))
    return labels, cols, mat


def rref_K(mat, K, ncols=None):
    """reduced row echelon form over the field K (list of lists; copied).  Returns (rows, pivot columns)."""
    A = [list(r) for r in mat]
    m = len(A); n = len(A[0]) if m else 0
    ncols = n if ncols is None else ncols
    piv = []
    r = 0
    for c in range(ncols):
        if r >= m:
            break
        k = None
        for i in range(r, m):
            if not A[i][c].is_zero():
                k = i; break
        if k is None:
            continue
        A[r], A[k] = A[k], A[r]
        iv = A[r][c].inverse()
        A[r] = [x * iv for x in A[r]]
        for i in range(m):
            if i != r and not A[i][c].is_zero():
                fac = A[i][c]
                A[i] = [x - fac * y for x, y in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    return A[:r], piv


def kernel_K(mat, K):
    """basis of the right kernel over K"""
    n = len(mat[0])
    Rr, piv = rref_K(mat, K)
    free = [c for c in range(n) if c not in set(piv)]
    basis = []
    for f in free:
        v = [K(0)] * n
        v[f] = K(1)
        for i, c in enumerate(piv):
            v[c] = -Rr[i][f]
        basis.append(v)
    return basis, piv


def rank_K(mat, K):
    return len(rref_K(mat, K)[1])


def in_span(vecs, v, K):
    """is v in the span of vecs (lists over K)?"""
    if not vecs:
        return all(x.is_zero() for x in v)
    r0 = rank_K(vecs, K)
    r1 = rank_K(vecs + [v], K)
    return r0 == r1


def charpoly_of(elem, K, p):
    """characteristic polynomial (over F_p) of multiplication by elem on K = F_p[theta]/phi, as an fmpz_mod_poly:
    the product of (X - elem(root)) over the points of the orbit"""
    Rp = fmpz_mod_poly_ctx(fmpz_mod_ctx(p))
    d = K.degree()
    if d == 1:
        return Rp([(-int(elem.to_list()[0])) % p, 1]) if hasattr(elem, 'to_list') else None
    # minimal polynomial through the powers 1, a, a^2, ... (linear dependence), then raise to the power d / deg
    rows = []
    cur = K(1)
    for k in range(d + 1):
        rows.append([int(c) for c in (cur.to_list() + [0] * d)[:d]])
        cur = cur * elem
    from flint import nmod_mat
    A = nmod_mat(d + 1, d, [c for r in rows for c in r], p)
    # left kernel of A: find the smallest k with a^k in span(1..a^(k-1))
    At = A.transpose()
    ns = At.nullspace()
    X, nullity = ns
    # choose the kernel vector with the smallest top index
    best = None
    for j in range(nullity):
        col = [int(X[i, j]) for i in range(d + 1)]
        top = max(i for i, c in enumerate(col) if c)
        if best is None or top < best[0]:
            best = (top, col)
    # the nullspace basis is in echelon form; reduce to the minimal polynomial by gcd of all kernel polynomials
    g = None
    for j in range(nullity):
        col = [int(X[i, j]) for i in range(d + 1)]
        f = Rp(col)
        g = f if g is None else g.gcd(f)
    g = g * pow(int(g.leading_coefficient()), -1, p)
    k = d // g.degree()
    return g ** k
