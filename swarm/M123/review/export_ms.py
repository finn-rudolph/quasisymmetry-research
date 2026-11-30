"""M123 referee: my own exporter of M119's stage-10 numerators on a polynomial family of the weighted parameter space,
to msolve input (qslib.msolve.write_input), and optionally an msolve run. Shares no code with M123's param_system.py;
the residual parser and the grading are refcheck.py's (the referee's).

  G_i(w; params) = sum_k eps^k N_i^(k)(w; h, g, s),  h, g, s, eps polynomials in the parameters.

usage: export_ms.py RESIDUALS PARAMS H G S EPS OUT.ms PRIME [--guards G1,G2] [--run] [--threads N] [--timeout S]
  (PARAMS 'a,c'; polynomials with integers, + - * / ^ ( ) in the parameters)
Prints the sha256 of OUT.ms; with --run, msolve -g 2 -l 44 and the answer.
"""
import argparse
import hashlib
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refcheck import read_residuals, grading, JW                     # noqa: E402

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')))
from qslib import msolve as qm                                       # noqa: E402


def m_add(a, b, k=1):
    r = dict(a)
    for m, c in b.items():
        v = r.get(m, 0) + k * c
        if v:
            r[m] = v
        else:
            r.pop(m, None)
    return r


def m_mul(a, b):
    r = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            r[m] = r.get(m, 0) + c1 * c2
    return {m: c for m, c in r.items() if c}


def m_parse(text, params):
    n = len(params)
    toks = re.findall(r'\d+|[A-Za-z_]\w*|\S', text)
    pos = 0

    def peek():
        return toks[pos] if pos < len(toks) else None

    def nxt():
        nonlocal pos
        pos += 1
        return toks[pos - 1]

    def primary():
        t = nxt()
        if t == '(':
            v = expr()
            assert nxt() == ')', text
            return v
        if t == '-':
            return m_add({}, primary(), -1)
        if t.isdigit():
            return {(0,) * n: Fraction(int(t))} if int(t) else {}
        if t in params:
            e = [0] * n
            e[params.index(t)] = 1
            return {tuple(e): Fraction(1)}
        raise SystemExit(f'bad token {t!r} in {text!r}')

    def factor():
        v = primary()
        if peek() == '^':
            nxt()
            k = int(nxt())
            r = {(0,) * n: Fraction(1)}
            for _ in range(k):
                r = m_mul(r, v)
            v = r
        return v

    def term():
        v = factor()
        while peek() in ('*', '/'):
            op = nxt()
            w = factor()
            if op == '*':
                v = m_mul(v, w)
            else:
                assert set(w) == {(0,) * n}, text
                c = w[(0,) * n]
                v = {m: x / c for m, x in v.items()}
        return v

    def expr():
        v = term()
        while peek() in ('+', '-'):
            op = nxt()
            v = m_add(v, term(), 1 if op == '+' else -1)
        return v
    v = expr()
    assert pos == len(toks), text
    return v


def build(res, rhos, params, fam):
    n = len(params)
    one = {(0,) * n: Fraction(1)}
    pc = {}

    def pw(i, k):
        if (i, k) not in pc:
            r = one
            for _ in range(k):
                r = m_mul(r, fam[i])
            pc[(i, k)] = r
        return pc[(i, k)]
    out = []
    for (_, terms), rho in zip(res, rhos):
        groups = {}
        for c, e in terms:
            k = (rho - (sum(a * b for a, b in zip(JW, e[:5])) + e[5] + e[6] + e[7])) // 2
            groups.setdefault((e[5], e[6], e[7], k), []).append((c, e[:5]))
        G = {}
        for (a, b, cc, k), lst in groups.items():
            u = m_mul(m_mul(pw(0, a), pw(1, b)), m_mul(pw(2, cc), pw(3, k)))
            for c, jet in lst:
                for m, x in u.items():
                    key = jet + m
                    v = G.get(key, 0) + c * x
                    if v:
                        G[key] = v
                    else:
                        G.pop(key, None)
        out.append(G)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('residuals')
    ap.add_argument('params')
    ap.add_argument('h')
    ap.add_argument('g')
    ap.add_argument('s')
    ap.add_argument('eps')
    ap.add_argument('out')
    ap.add_argument('prime', type=int)
    ap.add_argument('--guards', default='')
    ap.add_argument('--run', action='store_true')
    ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--timeout', type=float, default=900)
    a = ap.parse_args()
    params = a.params.split(',')
    sha, res = read_residuals(a.residuals)
    rhos, _ = grading(res)
    fam = [m_parse(t, params) for t in (a.h, a.g, a.s, a.eps)]
    gens = build(res, rhos, params, fam)
    guards = [m_parse(t, params) for t in a.guards.split(',') if t]
    names = ('A', 'B', 'C', 'Y', 'Z') + tuple(params)
    pad = (0,) * 5
    gdicts = [{pad + m: c for m, c in g.items()} for g in guards]
    qm.write_input(a.out, gens, a.prime, variables=names, guards=gdicts)
    rep = qm.lint_file(a.out)
    print(f'family ({a.h}, {a.g}, {a.s}, {a.eps}) in {a.params}, guards {a.guards or "none"}, p = {a.prime}: '
          f'terms {[len(g) for g in gens]}; wrote {a.out} sha256 {hashlib.sha256(open(a.out, "rb").read()).hexdigest()}'
          f'; lint {"OK" if rep.ok else rep.summary()}', flush=True)
    if a.run:
        r = qm.run_msolve(a.out, a.out + '.answer', timeout=a.timeout, mode='g2', threads=a.threads, linalg=44)
        print(f'msolve -g 2 -l 44: {r.summary() if hasattr(r, "summary") else r}', flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
