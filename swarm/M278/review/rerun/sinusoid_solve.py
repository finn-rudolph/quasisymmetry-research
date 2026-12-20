"""M278. Eliminate the profile constants and pair amplitudes from the sinusoid equations (sinusoid.py output).

Stage by stage (levels 2, 3, 4), greedy fraction-free linear elimination: an unknown y is solved from an equation
alpha*y + beta with alpha a polynomial in the geometry constants (c, M, n, I2) only; alpha is printed (factored),
and y = -beta/alpha is substituted in the other equations, numerators kept.  What remains are polynomial constraints
on (c, M, n, I2).

usage: sinusoid_solve.py JSON [maxlevel]
"""
import sys
import json
import time
import sympy as s

GEO = s.symbols('c M n I2')
c, M, n, I2 = GEO
ORDER = {2: 'b11 b20 b02 pp'.split(), 3: 'c21 c30 c12 I4 j2'.split(),
         4: 'e31 e13 e40 e22 e04 pp2 aC bC a3C b3C'.split()}


def load(path):
    d = json.load(open(path))
    env = {nm: s.Symbol(nm) for nm in d['names']}
    env.update(ci=1/c, Mi=1/M, ni=1/n, c=c, M=M, n=n, I2=I2)
    out = {}
    for key, txt in d['eqs'].items():
        e = s.sympify(txt.replace('^', '**'), locals=env)
        num = s.numer(s.together(e))
        out[key] = s.expand(num)
    return out


def unknowns_in(e, names):
    return [y for y in names if e.has(s.Symbol(y))]


def clean(e):
    """Drop numerical content and monomial factors in c, M, n (units on a real moving arc)."""
    if e == 0:
        return e
    cont, fac = s.factor_list(e)
    out = s.Integer(1)
    for f, mult in fac:
        if f in (c, M, n):
            continue
        out *= f**mult
    return s.expand(out)


def stage(eqs, names, log):
    names = list(names)
    solved = {}
    while True:
        best = None
        for key, e in eqs.items():
            if e == 0:
                continue
            for y in names:
                Y = s.Symbol(y)
                if not e.has(Y):
                    continue
                p = s.Poly(e, Y)
                if p.degree() != 1:
                    continue
                alpha = p.coeff_monomial(Y)
                if alpha.free_symbols - set(GEO):
                    continue
                score = (len(s.Add.make_args(alpha)), len(s.Add.make_args(e)), key, y)
                if best is None or score < best[0]:
                    best = (score, key, y, alpha, p.coeff_monomial(1))
        if best is None:
            break
        _, key, y, alpha, beta = best
        Y = s.Symbol(y)
        sol = s.cancel(-beta/alpha)
        log(f'pivot {y} from {key}: alpha = {s.factor(alpha)}')
        solved[y] = sol
        names.remove(y)
        new = {}
        for k2, e in eqs.items():
            if k2 == key:
                continue
            if e.has(Y):
                e = clean(s.numer(s.cancel(e.subs(Y, sol))))
            if e != 0:
                new[k2] = e
        eqs = new
        solved = {k: s.cancel(v.subs(Y, sol)) for k, v in solved.items()}
    return eqs, solved, names


if __name__ == '__main__':
    path = sys.argv[1]
    maxlevel = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    t0 = time.time()
    def log(msg):
        print(f'[{time.time() - t0:7.1f}s] {msg}', flush=True)
    allq = load(path)
    log(f'loaded {len(allq)} equations')
    level = lambda key: int(key.split()[0][1])
    eqs, sol = {}, {}
    for m in range(2, maxlevel + 1):
        new = {k: e for k, e in allq.items() if level(k) == m}
        for y, v in sol.items():
            Y = s.Symbol(y)
            new = {k: (clean(s.numer(s.cancel(e.subs(Y, v)))) if e.has(Y) else e) for k, e in new.items()}
        eqs.update({k: e for k, e in new.items() if e != 0})
        eqs, got, left = stage(eqs, ORDER[m], log)
        sol.update(got)
        log(f'level {m}: unsolved {left}; remaining equations {len(eqs)}')
        seen = []
        for k, e in eqs.items():
            fr = e.free_symbols - set(GEO)
            fe = s.factor(e) if not fr else e
            if fe in seen:
                continue
            seen.append(fe)
            log(f'  REM {k} free={sorted(map(str, fr))} terms={len(s.Add.make_args(s.expand(e)))} :: {str(fe)[:700]}')
        for y, v in got.items():
            log(f'  SOL {y} = {str(s.factor(v))[:500]}')
    json.dump(dict(rem={k: str(e) for k, e in eqs.items()}, sol={k: str(v) for k, v in sol.items()}),
              open(path.replace('eqs', 'solved'), 'w'))
