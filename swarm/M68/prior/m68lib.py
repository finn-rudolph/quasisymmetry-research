"""M68 prior-art helpers: CORE10's stage-9 core (core[0..4], sha256-pinned via swarm/M46/m46lib.py, read-only),
specialised at a parameter point mod p; msolve on the fibre (vdim; eliminant of a linear form); flint factor pattern.
Polynomials: dicts {e5: {a3: int}}, x = (s1v, s2v, nr2, nr3, ni2), parameters (h0, g0, s0).
Last updated 2026-11-22 11:10 by the M68 prior-art checker (Claude Opus 5.5)"""
import os, sys, re, subprocess, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M46'))
import m46lib
from qslib.msolve import write_input, run_msolve, UNIT
import flint

X = tuple(m46lib.X)
_CORE = None


def core():
    global _CORE
    if _CORE is None:
        _CORE = m46lib.load_core('stage10')
    return _CORE


def spec(pt, p, rows=(0, 1, 2, 3, 4)):
    """rows of CORE10 at (h0, g0, s0) = pt mod p -> list of dicts {e5: c mod p}"""
    h, g, s = (int(v) % p for v in pt)
    C = core()
    out = []
    for j in rows:
        q = {}
        for e, cp in C[j].items():
            v = 0
            for a, c in cp.items():
                v = (v + c * pow(h, a[0], p) * pow(g, a[1], p) * pow(s, a[2], p)) % p
            if v:
                q[e] = v
        out.append(q)
    return out


def vdim(F, p, work, tag):
    f = os.path.join(work, 'v_%s.ms' % tag)
    write_input(f, F, p, X, keep_unused=True)
    r = run_msolve(f, mode='g1', timeout=600, threads=1)
    for q in (f, f + '.out'):
        if os.path.exists(q):
            os.remove(q)
    if not r.answer.ok:
        return None
    if r.answer.status == UNIT:
        return 0
    return r.answer.vdim()


def eliminant(F, p, work, tag, lin):
    """Univariate eliminant of the linear form u = sum lin[i] x_i on the fibre: add the variable u (last, smallest
    in DRL) and the equation u - sum lin_i x_i; msolve -g 2 (reduced DRL basis) would not give it, so we use the
    solve mode (-P 1): msolve prints the eliminating polynomial of its separating form.  To control the form we put u
    last and ask msolve for the parametrisation; we read the polynomial and check its variable is u.
    Returns (degree, list of coefficients low->high mod p) or None."""
    f = os.path.join(work, 'e_%s.ms' % tag)
    lf = {(0,) * 5 + (1,): 1}
    for i, c in enumerate(lin):
        e = [0] * 6
        e[i] = 1
        lf[tuple(e)] = (-c) % p
    G = [{e + (0,): c for e, c in q.items()} for q in F] + [lf]
    write_input(f, G, p, X + ('u',), keep_unused=True)
    out = f + '.out'
    cmd = ['msolve', '-f', f, '-o', out, '-P', '1', '-t', '1', '-c', '0']
    env = dict(os.environ, OMP_NUM_THREADS='1')
    t0 = time.time()
    rc = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=900)
    txt = open(out).read() if os.path.exists(out) else ''
    for q in (f, out):
        if os.path.exists(q):
            os.remove(q)
    return txt, rc.returncode, time.time() - t0


_ELIM_RE = re.compile(r'\[1,\s*\[\[(\d+),\s*\[([0-9,\s]*)\]', re.S)


def parse_elim(txt, p):
    """msolve -P 1 output over F_p -> (degree, coefficient list low->high) of the eliminating polynomial, checking
    that the separating form is the last variable u alone; None if absent."""
    m = re.search(r'\[0,\s*\[(\d+),\s*(\d+),\s*(\d+),\s*\[([^\]]*)\],\s*\[([0-9,\s]*)\]', txt)
    if not m or int(m.group(1)) != p:
        return None
    form = [int(v) for v in m.group(5).replace('\n', '').split(',')]
    if form != [0, 0, 0, 0, 0, 1]:
        return ('form', form)
    m2 = _ELIM_RE.search(txt, m.end())
    if not m2:
        return None
    d = int(m2.group(1))
    co = [int(v) for v in m2.group(2).replace('\n', '').split(',') if v.strip()]
    if len(co) != d + 1:
        return None
    return d, co


def pattern(co, p):
    """factor pattern (sorted degrees with multiplicity of each irreducible factor), squarefree flag"""
    f = flint.nmod_poly(co, p)
    sq = f.gcd(f.derivative()).degree() == 0
    c, fac = f.factor()
    degs = []
    mult = []
    for g, e in fac:
        degs += [g.degree()] * e
        if e > 1:
            mult.append((g.degree(), e))
    return sorted(degs, reverse=True), sq, mult


def parse_rur(txt, p):
    """msolve -P 1 output over F_p, separating form u (last variable) -> (R, [P_1..P_5]) as flint nmod_polys, with
    the denominator printed as 1 (checked); the caller fixes the sign convention x_i = +-P_i(u) by checking the
    equations.  None if the output is not of that shape."""
    head = re.search(r'\[0,\s*\[(\d+),\s*(\d+),\s*(\d+),\s*\[([^\]]*)\],\s*\[([0-9,\s]*)\],\s*\[1,', txt, re.S)
    if not head or int(head.group(1)) != p:
        return None
    if [int(v) for v in head.group(5).replace('\n', '').split(',')] != [0, 0, 0, 0, 0, 1]:
        return None
    polys = re.findall(r'\[(\d+),\s*\[([0-9,\s]*)\]\]', txt[head.end():])
    out = []
    for d, co in polys:
        c = [int(v) for v in co.replace('\n', '').split(',') if v.strip()]
        if len(c) != int(d) + 1:
            return None
        out.append(flint.nmod_poly(c, p))
    if len(out) != 7 or out[1].degree() != 0 or int(out[1].coeffs()[0]) != 1:
        return None
    return out[0], out[2:]


def eval_alg(q, xs, R, cache):
    """value of the polynomial q = {e5: c} at x = xs (elements of F_p[u]/R), with a cache of powers"""
    p = R.modulus()
    tot = flint.nmod_poly([0], p)
    for e, c in q.items():
        m = flint.nmod_poly([c], p)
        for i, k in enumerate(e):
            if k:
                key = (i, k)
                if key not in cache:
                    cache[key] = xs[i].pow_mod(k, R)
                m = (m * cache[key]) % R
        tot = tot + m
    return tot % R


def deriv(q, i):
    out = {}
    for e, c in q.items():
        if e[i]:
            f = list(e)
            f[i] -= 1
            out[tuple(f)] = (out.get(tuple(f), 0) + c * e[i])
    return out


def det_alg(M, R):
    """determinant of a square matrix of elements of F_p[u]/R by Laplace expansion along the first row"""
    n = len(M)
    if n == 1:
        return M[0][0]
    p = R.modulus()
    tot = flint.nmod_poly([0], p)
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        term = (M[0][j] * det_alg(minor, R)) % R
        tot = tot + term if j % 2 == 0 else tot - term
    return tot % R
