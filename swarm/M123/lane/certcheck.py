"""M123: independent check of a certificate written by lane/affcert.py. Standard library only; shares no code with
affcert.py or param_system.py.

What it checks, exactly (Python integers and fractions):
  1. the residual file has the pinned sha256 (M119's ten stage-10 numerators, swarm/M119/review/gen_full.py);
  2. the generators listed in the certificate are, up to a positive integer factor each, the numerators made
     quasi-homogeneous with eps (weights 5,4,3,3,2 on A,B,C,Y,Z; 1 on h,g,s; 2 on eps) and substituted on the family
     named in the header (h, g, s, eps polynomials in the parameters), followed by the guard rows u_k * G_k - 1;
     recomputed here from the residual file by this file's own parser;
  3. sum over the certificate's rows of NUM * m * F_j == DEN * T (T the target monomial), coefficient by coefficient.
Prints CERTIFICATE OK and exits 0 only if all three hold; exit status 3 otherwise.

usage: python3 swarm/M123/lane/certcheck.py CERT RESIDUALS
"""
import hashlib
import re
import sys
sys.set_int_max_str_digits(0)
from fractions import Fraction
from math import lcm

PINNED = 'f75c7748523b1cda42d96e7c05761142d43a24e9b91af806558f1510d9db8528'
NU = {'A': 5, 'B': 4, 'C': 3, 'Y': 3, 'Z': 2}
JETS = ('A', 'B', 'C', 'Y', 'Z')


def fail(msg):
    print('CERTIFICATE FAILED:', msg)
    sys.exit(3)


# --- polynomials as {exponent tuple: Fraction} over a fixed variable list -------------------------------------------
def padd(a, b, scale=1):
    for m, c in b.items():
        v = a.get(m, 0) + scale * c
        if v:
            a[m] = v
        else:
            a.pop(m, None)
    return a


def pmul(a, b):
    out = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            v = out.get(m, 0) + c1 * c2
            if v:
                out[m] = v
            else:
                out.pop(m, None)
    return out


def ppow(a, k, one):
    r = dict(one)
    for _ in range(k):
        r = pmul(r, a)
    return r


def parse_expr(text, names):
    """a polynomial in `names` from a string with + - * / ^ ( ) and integer literals (recursive descent)."""
    toks = re.findall(r'\d+|[A-Za-z_]\w*|[-+*/^()]', text.replace(' ', ''))
    n = len(names)
    pos = [0]

    def const(c):
        return {(0,) * n: Fraction(c)} if c else {}

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def take():
        pos[0] += 1
        return toks[pos[0] - 1]

    def atom():
        t = take()
        if t == '(':
            v = expr()
            if take() != ')':
                fail(f'bad expression {text}')
            return v
        if t == '-':
            return padd({}, atom(), -1)
        if t.isdigit():
            return const(int(t))
        if t in names:
            e = [0] * n
            e[names.index(t)] = 1
            return {tuple(e): Fraction(1)}
        fail(f'unknown token {t} in {text}')

    def power():
        b = atom()
        if peek() == '^':
            take()
            k = int(take())
            b = ppow(b, k, const(1))
        return b

    def term():
        v = power()
        while peek() in ('*', '/'):
            op = take()
            w = power()
            if op == '*':
                v = pmul(v, w)
            else:
                if len(w) != 1 or any(next(iter(w))):
                    fail('division by a non-constant')
                c = next(iter(w.values()))
                v = {m: x / c for m, x in v.items()}
        return v

    def expr():
        v = term() if peek() != '-' else padd({}, (take(), term())[1], -1)
        while peek() in ('+', '-'):
            op = take()
            v = padd(v, term(), 1 if op == '+' else -1)
        return v
    out = expr()
    if pos[0] != len(toks):
        fail(f'trailing tokens in {text}')
    return out


def numerators(path):
    out = []
    for line in open(path).read().splitlines():
        num = line.split(':', 1)[1]
        terms = []
        for word in re.findall(r'[+-]?[^+-]+', num.replace(' ', '')):
            sign = -1 if word[0] == '-' else 1
            c = Fraction(sign)
            e = {}
            for f in word.lstrip('+-').split('*'):
                if f[0].isdigit():
                    c *= Fraction(f)
                else:
                    v, _, k = f.partition('^')
                    e[v] = e.get(v, 0) + int(k or 1)
            terms.append((c, e))
        out.append(terms)
    return out


def main():
    cert, res = sys.argv[1:3]
    data = open(res, 'rb').read()
    if hashlib.sha256(data).hexdigest() != PINNED:
        fail('the residual file is not the pinned one')
    lines = open(cert).read().splitlines()
    hdr = lines[0] + ' ' + lines[1]
    mv = re.search(r'variables ([\w,]+);', lines[0])
    names = mv.group(1).split(',')
    fam = re.search(r'params ([\w,]+); h = (.*); g = (.*); s = (.*); eps = (.*); guards (.*?)(?:; divided (.*))?$', lines[1])
    params = fam.group(1).split(',')
    hgse = [fam.group(k) for k in (2, 3, 4, 5)]
    guards = [] if fam.group(6) == 'none' else fam.group(6).split(',')
    dguards = [] if fam.group(7) in (None, 'none') else fam.group(7).split(',')
    n = len(names)
    if tuple(names[:5]) != JETS or names[5:5 + len(params)] != params or \
            names[5 + len(params):] != [f'u{k}' for k in range(len(guards))]:
        fail(f'unexpected variables {names}')
    one = {(0,) * n: Fraction(1)}
    sub = [parse_expr(x, names) for x in hgse]
    # 2. the generators, recomputed
    expected = []
    for terms in numerators(res):
        wt = [sum(NU.get(v, 0) * k for v, k in e.items()) + sum(k for v, k in e.items() if v in 'hgs') for _, e in terms]
        rho = max(wt)
        poly = {}
        cache = {}
        for (c, e), w in zip(terms, wt):
            if (rho - w) % 2:
                fail('a term of odd weight defect: the grading does not hold')
            key = (e.get('h', 0), e.get('g', 0), e.get('s', 0), (rho - w) // 2)
            if key not in cache:
                acc = dict(one)
                for k, x in zip(key, sub):
                    acc = pmul(acc, ppow(x, k, one))
                cache[key] = acc
            jet = tuple(e.get(v, 0) for v in JETS) + (0,) * (n - 5)
            padd(poly, {tuple(a + b for a, b in zip(jet, m)): c * x for m, x in cache[key].items()})
        expected.append(poly)
    for k, g in enumerate(guards):
        gp = parse_expr(g, names)
        e = [0] * n
        e[5 + len(params) + k] = 1
        expected.append(padd(pmul(gp, {tuple(e): Fraction(1)}), one, -1))
    i = 2
    while not lines[i].startswith('generators '):
        i += 1
    ng = int(lines[i].split()[1])
    if ng != len(expected):
        fail(f'{ng} generators listed, {len(expected)} expected')
    gens = []
    for k in range(ng):
        g = {}
        for tok in lines[i + 1 + k].split():
            c, _, m = tok.partition(':')
            g[tuple(int(x) for x in m.split(','))] = int(c)
        gens.append(g)
    i += 1 + ng
    powers = [[0] * len(dguards) for _ in range(ng)]
    if lines[i].startswith('DIVIDED '):
        for k, part in enumerate(lines[i].split()[1].split(';')):
            powers[k] = [int(x) for x in part.split(',')]
        i += 1
    dpolys = [parse_expr(x, names) for x in dguards]
    for k in range(ng):
        g = {m: Fraction(c) for m, c in gens[k].items()}
        if k < len(expected) - len(guards):                 # a residual: (listed) * prod guard^power = c * recomputed
            for dp, e in zip(dpolys, powers[k]):
                g = pmul(g, ppow(dp, e, one))
        f = expected[k]
        if set(g) != set(f):
            fail(f'generator {k}: monomials differ from the recomputed one (times the guard powers {powers[k]})')
        ratios = {g[m] / f[m] for m in f}
        if len(ratios) != 1 or next(iter(ratios)) <= 0:
            fail(f'generator {k} is not a positive multiple of the recomputed one')
    T = {(0,) * n: 1}                                   # the target polynomial (default: the constant 1)
    if lines[i].startswith('TARGET '):
        T = {}
        for tok in lines[i].split()[1:]:
            if ':' in tok:
                c, _, m = tok.partition(':')
                T[tuple(int(x) for x in m.split(','))] = int(c)
            else:
                T[tuple(int(x) for x in tok.split(','))] = 1
        i += 1
    den = int(lines[i].split()[1], 0)
    nrows = int(lines[i + 1].split()[1])
    # 3. the identity, in integers
    acc = {}
    for ln in lines[i + 2:i + 2 + nrows]:
        j, mu, num = ln.split()
        j, num = int(j), int(num, 0)
        mu = tuple(int(x) for x in mu.split(','))
        for m, c in gens[j].items():
            key = tuple(a + b for a, b in zip(m, mu))
            v = acc.get(key, 0) + num * c
            if v:
                acc[key] = v
            else:
                acc.pop(key, None)
    want = {m: den * c for m, c in T.items() if c}
    if den == 0 or not want or acc != want:
        bad = sum(1 for m in set(acc) | set(want) if acc.get(m) != want.get(m))
        fail(f'the identity does not hold ({bad} monomials differ)')
    tdesc = ' + '.join(f'{c}*{m}' for m, c in sorted(T.items()))
    print(f'CERTIFICATE OK: sum NUM * m * F_j = DEN * ({tdesc}) over Z with {nrows} rows; DEN has {den.bit_length()} bits; '
          f'generators recomputed from the residual file (sha256 {PINNED[:16]}...); family: {hdr[hdr.find("params"):]}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
