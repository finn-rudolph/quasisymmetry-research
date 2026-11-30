"""M123 referee: an independent check of a certificate written by M123's lane/affcert.py.

Written by M123's referee; shares no code with affcert.py, certcheck.py or param_system.py, and uses the standard
library only (so it runs in any Python >= 3.11).

The REFEREE names the family on the command line; the certificate's header is only printed. The check:
  1. the residual file has the pinned sha256 (M119's ten stage-10 numerators N_0..N_9 in A,B,C,Y,Z,h,g,s, written by
     swarm/M119/review/gen_full.py);
  2. the grading: with weights (5,4,3,3,2) on A,B,C,Y,Z and 1 on h,g,s, every term of N_i has weight rho_i - 2k,
     rho_i the largest weight, k >= 0 an integer;
  3. the generators: G_i(w, x) = sum_k eps(x)^k N_i^(k)(w; h(x), g(x), s(x)) with h, g, s, eps the given polynomials
     in the one family parameter x (N_i^(k) the part of N_i of weight rho_i - 2k). The i-th listed generator F_i must
     satisfy F_i * prod_l guard_l^(e_il) = c_i * G_i with c_i a non-zero rational, e_il the certificate's DIVIDED
     powers (0 when it has none), guard_l the guard polynomials given by --divide;
  4. the identity sum_rows NUM * m * F_j = DEN * T over Z, coefficient by coefficient (Python integers), DEN != 0,
     and T = c * (the --target polynomial) for a non-zero rational c.
If all hold, the F_j have no common zero at any (w, x) with T(x) != 0 and every guard_l(x) != 0; there the F_j have
the zeros of the G_j. Prints REFCHECK OK and exits 0; otherwise REFCHECK FAILED and exit 3.

usage: python3 refcheck.py CERT RESIDUALS --param x --family H G S EPS [--divide P1,P2,..] [--target T]
       polynomials in x with integers, + - * / ^ and parentheses; e.g. --family 3 6 t 1 --divide t --target 't^5'
"""
import argparse
import hashlib
import re
import sys
import time
from fractions import Fraction

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
PINNED = 'f75c7748523b1cda42d96e7c05761142d43a24e9b91af806558f1510d9db8528'
JETS = 'ABCYZ'
JW = (5, 4, 3, 3, 2)
LANE_RHO = (14, 12, 20, 18, 22, 20, 18, 26, 24, 28)      # result.md Section 5 / RAYS.md Section 1 (compared, not used)
T0 = time.time()


def say(msg):
    print(f'[{time.time() - T0:8.1f} s] {msg}', flush=True)


def die(msg):
    print('REFCHECK FAILED:', msg, flush=True)
    sys.exit(3)


# ---------- univariate polynomials in the family parameter: dict degree -> Fraction ----------
def u_add(a, b, k=1):
    r = dict(a)
    for d, c in b.items():
        v = r.get(d, 0) + k * c
        if v:
            r[d] = v
        else:
            r.pop(d, None)
    return r


def u_mul(a, b):
    r = {}
    for d1, c1 in a.items():
        for d2, c2 in b.items():
            r[d1 + d2] = r.get(d1 + d2, 0) + c1 * c2
    return {d: c for d, c in r.items() if c}


def u_pow(a, k):
    r = {0: Fraction(1)}
    for _ in range(k):
        r = u_mul(r, a)
    return r


def u_parse(text, x):
    """shunting-free recursive descent over tokens; integers, x, + - * / ^ ( )"""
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
            if nxt() != ')':
                die(f'unbalanced parentheses in {text!r}')
            return v
        if t == '-':
            return u_add({}, primary(), -1)
        if t == '+':
            return primary()
        if t.isdigit():
            return {0: Fraction(int(t))} if int(t) else {}
        if t == x:
            return {1: Fraction(1)}
        die(f'unexpected token {t!r} in {text!r} (parameter {x})')

    def factor():
        v = primary()
        if peek() == '^':
            nxt()
            v = u_pow(v, int(nxt()))
        return v

    def term():
        v = factor()
        while peek() in ('*', '/'):
            op = nxt()
            w = factor()
            if op == '*':
                v = u_mul(v, w)
            else:
                if set(w) != {0}:
                    die(f'division by a non-constant in {text!r}')
                v = {d: c / w[0] for d, c in v.items()}
        return v

    def expr():
        v = term()
        while peek() in ('+', '-'):
            op = nxt()
            v = u_add(v, term(), 1 if op == '+' else -1)
        return v
    v = expr()
    if pos != len(toks):
        die(f'trailing tokens in {text!r}')
    return v


# ---------- the residual file ----------
TERM = re.compile(r'([+-]?)([^+-]+)')
FACTOR_NUM = re.compile(r'^\d+(/\d+)?$')
FACTOR_VAR = re.compile(r'^([ABCYZhgs])(?:\^(\d+))?$')
ORDER = 'ABCYZhgs'


def read_residuals(path):
    raw = open(path, 'rb').read()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != PINNED:
        die(f'residual file sha256 {sha} is not the pinned {PINNED}')
    out = []
    for line in raw.decode().splitlines():
        head, body = line.split(':', 1)
        shifts = tuple(int(x) for x in head.split())
        body = body.strip()
        if TERM.sub('', body) != '':
            die('unparsed text in a residual')
        terms = []
        for sign, word in TERM.findall(body):
            c = Fraction(-1 if sign == '-' else 1)
            e = [0] * 8
            for f in word.split('*'):
                if FACTOR_NUM.match(f):
                    c *= Fraction(f)
                    continue
                m = FACTOR_VAR.match(f)
                if not m:
                    die(f'unexpected factor {f!r}')
                e[ORDER.index(m.group(1))] += int(m.group(2) or 1)
            terms.append((c, tuple(e)))
        out.append((shifts, terms))
    if len(out) != 10:
        die(f'{len(out)} residuals, 10 expected')
    return sha, out


def grading(res):
    rhos, kmax = [], []
    for i, (_, terms) in enumerate(res):
        wts = [sum(a * b for a, b in zip(JW, e[:5])) + e[5] + e[6] + e[7] for _, e in terms]
        rho = max(wts)
        if any((rho - w) % 2 for w in wts):
            die(f'residual {i}: a term of odd weight defect; no grading with eps of weight 2')
        rhos.append(rho)
        kmax.append(max((rho - w) // 2 for w in wts))
    return rhos, kmax


def generators(res, rhos, fam):
    """G_i as dict: jet exponent 5-tuple -> univariate poly in the parameter (dict deg -> Fraction)"""
    hp, gp, sp, ep = fam
    cache = {}

    def pw(poly, k, tag):
        key = (tag, k)
        if key not in cache:
            cache[key] = u_pow(poly, k)
        return cache[key]
    gens = []
    for (shifts, terms), rho in zip(res, rhos):
        # group by (h, g, s, k) exponents: jet part with rational coefficients
        groups = {}
        for c, e in terms:
            k = (rho - (sum(a * b for a, b in zip(JW, e[:5])) + e[5] + e[6] + e[7])) // 2
            key = (e[5], e[6], e[7], k)
            jet = e[:5]
            g = groups.setdefault(key, {})
            g[jet] = g.get(jet, 0) + c
        G = {}
        for (a, b, cc, k), jets in groups.items():
            u = u_mul(u_mul(pw(hp, a, 'h'), pw(gp, b, 'g')), u_mul(pw(sp, cc, 's'), pw(ep, k, 'e')))
            if not u:
                continue
            for jet, c in jets.items():
                if not c:
                    continue
                cur = G.get(jet, {})
                cur = u_add(cur, {d: c * x for d, x in u.items()})
                if cur:
                    G[jet] = cur
                else:
                    G.pop(jet, None)
        gens.append(G)
    return gens


def guard_power(G, gpoly):
    """the largest e with gpoly^e dividing every coefficient polynomial of G (gpoly of degree >= 1)"""
    def divides(p, q):                      # does q divide p (univariate, rationals)? exact long division
        p = dict(p)
        dq = max(q)
        lc = q[dq]
        while p:
            dp = max(p)
            if dp < dq:
                return False, None
            f = p[dp] / lc
            for d, c in q.items():
                v = p.get(d + dp - dq, 0) - f * c
                if v:
                    p[d + dp - dq] = v
                else:
                    p.pop(d + dp - dq, None)
        return True, None
    e = 0
    cur = {0: Fraction(1)}
    while True:
        nxtp = u_mul(cur, gpoly)
        if all(divides(c, nxtp)[0] for c in G.values()):
            cur, e = nxtp, e + 1
        else:
            return e


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cert')
    ap.add_argument('residuals')
    ap.add_argument('--param', required=True)
    ap.add_argument('--family', nargs=4, required=True, metavar=('H', 'G', 'S', 'EPS'))
    ap.add_argument('--divide', default='')
    ap.add_argument('--target', default='1')
    a = ap.parse_args()
    x = a.param
    fam = [u_parse(t, x) for t in a.family]
    dguards = [u_parse(t, x) for t in a.divide.split(',') if t.strip()]
    for gq in dguards:
        if not gq or max(gq) < 1:
            die('a divided guard must have degree >= 1')
    tmine = u_parse(a.target, x)

    sha, res = read_residuals(a.residuals)
    rhos, kmax = grading(res)
    say(f'residuals sha256 {sha[:16]}..: 10 numerators, {sum(len(t) for _, t in res)} terms; grading OK with eps of '
        f'weight 2: rho = {tuple(rhos)} (lane: {"same" if tuple(rhos) == LANE_RHO else LANE_RHO}), max eps power '
        f'{tuple(kmax)}')
    G = generators(res, rhos, fam)
    say(f'generators recomputed on the family h = {a.family[0]}, g = {a.family[1]}, s = {a.family[2]}, '
        f'eps = {a.family[3]} (parameter {x}): terms {[sum(len(u) for u in g.values()) for g in G]}')

    # ---- read the certificate header
    fh = open(a.cert)
    hdr = [fh.readline().rstrip('\n') for _ in range(3)]
    for ln in hdr:
        say('cert header: ' + ln[:300])
    names = re.search(r'variables ([\w,]+);', hdr[0]).group(1).split(',')
    if names[:5] != list(JETS) or len(names) != 6 or names[5] != x:
        die(f'certificate variables {names}; expected A,B,C,Y,Z,{x}')
    ln = fh.readline().split()
    if ln[0] != 'generators' or int(ln[1]) != 10:
        die(f'unexpected generator line {ln[:2]}')
    listed = []
    for _ in range(10):
        F = {}
        for tok in fh.readline().split():
            c, m = tok.split(':')
            e = tuple(int(v) for v in m.split(','))
            if len(e) != 6:
                die('a generator monomial of the wrong length')
            u = F.setdefault(e[:5], {})
            if e[5] in u:
                die('a repeated monomial in a listed generator')
            if int(c) == 0:
                die('a zero coefficient in a listed generator')
            u[e[5]] = Fraction(int(c))
        listed.append(F)
    ln = fh.readline().rstrip('\n')
    powers = [[0] * len(dguards) for _ in range(10)]
    if ln.startswith('DIVIDED '):
        parts = ln.split()[1].split(';')
        if len(parts) != 10:
            die('DIVIDED line with a wrong number of entries')
        powers = [[int(v) for v in p.split(',')] for p in parts]
        if any(len(p) != len(dguards) for p in powers):
            die('DIVIDED powers do not match the number of --divide guards')
        ln = fh.readline().rstrip('\n')
    elif dguards:
        say('note: --divide given but the certificate divides nothing')

    # ---- 3. the listed generators against the recomputed ones
    scal = []
    for i in range(10):
        F = listed[i]
        for gq, e in zip(dguards, powers[i]):
            q = u_pow(gq, e)
            F = {jet: u_mul(u, q) for jet, u in F.items()}
        if set(F) != set(G[i]):
            die(f'generator {i}: its jet monomials differ from the recomputed generator')
        c = None
        for jet, u in G[i].items():
            v = F[jet]
            if set(v) != set(u):
                die(f'generator {i}: parameter degrees differ at the jet monomial {jet}')
            for d, cu in u.items():
                r = v[d] / cu
                if c is None:
                    c = r
                elif r != c:
                    die(f'generator {i} is not a constant multiple of the recomputed one')
        if not c:
            die(f'generator {i}: zero multiple')
        mx = [guard_power(G[i], gq) for gq in dguards]
        scal.append((c, powers[i], mx))
    say('generators: listed * guard^e = c * recomputed for all ten; (c, e, largest e possible): '
        + '; '.join(f'{c.numerator}/{c.denominator} {e} {m}' if c.denominator != 1 else f'{c} {e} {m}'
                    for c, e, m in scal))

    # ---- 4. target and DEN
    if not ln.startswith('TARGET '):
        die('no TARGET line')
    T = {}
    for tok in ln.split()[1:]:
        c, m = tok.split(':')
        e = tuple(int(v) for v in m.split(','))
        if any(e[:5]):
            die('the target involves the jets')
        T[e[5]] = T.get(e[5], 0) + int(c)
    T = {d: c for d, c in T.items() if c}
    if set(T) != set(tmine) or len({Fraction(T[d]) / tmine[d] for d in T}) != 1:
        die(f'the certificate target {T} is not a multiple of the given target {a.target}')
    ln = fh.readline().split()
    if ln[0] != 'DEN':
        die('no DEN line')
    den = int(ln[1], 0)
    if den == 0:
        die('DEN = 0')
    ln = fh.readline().split()
    if ln[0] != 'rows':
        die('no rows line')
    nrows = int(ln[1])
    say(f'target {a.target} (certificate: {T}); DEN {den.bit_length()} bits; {nrows} rows')

    # ---- the identity: monomials packed into one integer, 7 bits per exponent (exponents stay below 128)
    B = 128

    def pack(e):
        k = 0
        for v in reversed(e):
            if not 0 <= v < B:
                die('an exponent outside [0, 128)')
            k = k * B + v
        return k
    gl = []
    for F in listed:
        terms = []
        for jet, u in F.items():
            for d, c in u.items():
                terms.append((pack(jet + (d,)), int(c)))
        gl.append(terms)
    byj = [[] for _ in range(10)]
    seen = set()
    maxbits = 0
    mumax = [0] * 6
    for r in range(nrows):
        parts = fh.readline().split()
        if len(parts) != 3:
            die(f'row {r}: malformed')
        j = int(parts[0])
        mu = tuple(int(v) for v in parts[1].split(','))
        if len(mu) != 6 or not 0 <= j < 10:
            die(f'row {r}: bad generator index or monomial')
        if (j, mu) in seen:
            die(f'row {r}: repeated (generator, multiplier)')
        seen.add((j, mu))
        num = int(parts[2], 0)
        if num == 0:
            die(f'row {r}: zero numerator listed')
        mumax = [max(u, v) for u, v in zip(mumax, mu)]
        maxbits = max(maxbits, num.bit_length())
        byj[j].append((pack(mu), num))
    if fh.readline().strip():
        die('text after the last row')
    del seen
    say(f'rows read: per generator {[len(b) for b in byj]}; numerators up to {maxbits} bits')
    # packed addition is injective only if no exponent of a product reaches 128: check before multiplying
    maxexp = [0] * 6
    for F in listed:
        for jet, u in F.items():
            for i2, v in enumerate(jet + (max(u),)):
                maxexp[i2] = max(maxexp[i2], v)
    if any(u + v >= B for u, v in zip(maxexp, mumax)):
        die(f'exponents too large for the packing: {maxexp} + {mumax}')
    acc = {}
    for j in range(10):
        for m, c in gl[j]:
            for mu, num in byj[j]:
                k = m + mu
                acc[k] = acc.get(k, 0) + c * num
        byj[j] = None
        say(f'generator {j} done; {len(acc)} monomials so far')
    want = {pack((0, 0, 0, 0, 0, d)): den * c for d, c in T.items()}
    bad = 0
    for k, v in acc.items():
        if v != want.get(k, 0):
            bad += 1
    for k, v in want.items():
        if acc.get(k, 0) != v:
            bad += 1
    if bad:
        die(f'the identity does not hold: {bad} coefficients differ')
    say(f'largest exponents: generators {maxexp}, multipliers {mumax}')
    print(f'REFCHECK OK: sum NUM * m * F_j = DEN * ({a.target}) * c over Z, {nrows} rows, DEN {den.bit_length()} bits; '
          f'F_j = c_j * G_j / guards^e_j with G_j recomputed from the residual file (sha256 {sha[:16]}..) on the family '
          f'(h, g, s, eps) = ({", ".join(a.family)}) in {x}', flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
