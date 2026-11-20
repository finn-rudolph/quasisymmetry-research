#!/usr/bin/env python3
# Referee of M55 (19 Nov 2026), third check of a cert_line.py / recon_fast.py certificate, written independently of
# M55's code (pure Python standard library: no flint, numpy, Singular, no import from the repository).
#
#   eval  CERT EXPORT --rhs c|1 [--zero a,b] [--set a=p/q] [--primes 2] [--points 2] [--seed S]
#         The rows F_i are NOT read from the line file: they are rebuilt here from the ax0_q export (EXPORT, .json or
#         .json.xz) through the certificate's labels ('E<j>' = export equation j, 'T2*gM-1' = T2 gM - 1), after setting
#         the --zero coordinates to 0 and the --set coordinates to their values; t = h.
#         Then  R = D(t0) rhs(x0) - sum_i C_i(t0, x0) F_i(t0, x0)  is evaluated modulo fresh random primes of 62 bits at
#         random points (t0, x0). A false identity passes with probability <= (deg)/p per point (Schwartz-Zippel).
#         Controls (must FAIL): +1 on the first cofactor coefficient; D(t) + t^deg/2; rows of two labels swapped.
#         The certificate is streamed through mmap (the 3-4 GB link-1 files need little memory); its content sha256
#         (sha256 of the JSON text [D, cofactors], as cert_line.content_hash) is recomputed from the raw bytes.
#   gcd   CERT1 CERT2 [--primes 2] [--seed S]
#         EXACT statement about gcd(D1, D2) over Q: v = min(ord_t D1, ord_t D2) is read exactly from the rationals;
#         D1, D2 must be monic; for random primes p (not dividing any denominator) the degree of gcd(D1 mod p, D2 mod p)
#         is computed. If it equals v for one prime, then gcd_Q(D1, D2) = t^v exactly (Gauss: the monic gcd over Q
#         lies in Z_(p)[t] and its reduction divides the gcd mod p).
import sys, os, re, json, lzma, mmap, hashlib, random, time
from fractions import Fraction

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
T0 = time.time()


def log(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, flush=True)


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):      # deterministic below 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rand_prime(rng):
    while True:
        p = rng.randrange(1 << 61, 1 << 62) | 1
        if is_prime(p):
            return p


def opt(name, default=None):
    if name in sys.argv:
        i = sys.argv.index(name)
        v = sys.argv[i + 1]
        del sys.argv[i:i + 2]
        return v
    return default


# ------------------------------------------------------------------------------------------- certificate (streamed)
class Cert:
    def __init__(self, path):
        self.f = open(path, 'rb')
        self.mm = mmap.mmap(self.f.fileno(), 0, access=mmap.ACCESS_READ)
        mm = self.mm
        head = mm[:min(len(mm), 1 << 22)]                  # system_sha256 .. labels, D are near the start
        a = head.find(b'"D":[')
        assert a > 0 and head.startswith(b'{"system_sha256":'), 'unexpected certificate layout'
        hdr = json.loads(head[:a].decode().rstrip(',') + '}')
        self.param, self.vars, self.labels = hdr['param'], hdr['vars'], hdr['labels']
        self.system_sha256 = hdr['system_sha256']
        self.d0 = a + len(b'"D":')
        self.d1 = mm.find(b']', self.d0) + 1                   # D = list of strings, no nested brackets
        assert mm[self.d1:self.d1 + len(b',"cofactors":[')] == b',"cofactors":['
        self.c0 = self.d1 + len(b',"cofactors":')
        self.c1 = mm.find(b',"primes":[', self.c0)
        assert self.c1 > 0 and mm[self.c1 - 1:self.c1] == b']'
        self.D = [Fraction(x) for x in json.loads(mm[self.d0:self.d1].decode())]

    def content_sha256(self):
        h = hashlib.sha256()
        h.update(b'[')
        h.update(self.mm[self.d0:self.d1])
        h.update(b',')
        step = 1 << 26
        for a in range(self.c0, self.c1, step):
            h.update(self.mm[a:min(a + step, self.c1)])
        h.update(b']')
        return h.hexdigest()

    def stored_sha256(self):
        tail = self.mm[max(0, len(self.mm) - 4096):]
        m = re.search(rb'"content_sha256":"([0-9a-f]{64})"', tail)
        return m.group(1).decode() if m else None

    TOK = re.compile(rb'\[(\d+),\[([0-9,]*)\],\[|\[(\d+),"(-?\d+)/(\d+)"\]')

    def entries(self):
        """yields (i, m, [(k, num, den), ...]) for every cofactor entry, in file order"""
        cur, terms = None, []
        for mt in self.TOK.finditer(self.mm, self.c0 + 1, self.c1 - 1):
            if mt.group(1) is not None:
                if cur is not None:
                    yield cur[0], cur[1], terms
                m = tuple(int(x) for x in mt.group(2).split(b',')) if mt.group(2) else ()
                cur, terms = (int(mt.group(1)), m), []
            else:
                terms.append((int(mt.group(3)), int(mt.group(4)), int(mt.group(5))))
        if cur is not None:
            yield cur[0], cur[1], terms


# ------------------------------------------------------------------------------------------- rows from the export
def load_export(path):
    raw = lzma.open(path).read() if path.endswith('.xz') else open(path, 'rb').read()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()


def export_poly(terms, names):
    out = {}
    for k, c in terms.items():
        e = tuple(int(x) for x in k.split(','))
        out[e] = out.get(e, 0) + Fraction(c)
    return out


def ev_poly(P, val, p):
    """P: dict exps over export names -> Fraction; val: list of values mod p (None = must not occur)"""
    s = 0
    for e, c in P.items():
        v = c.numerator % p * pow(c.denominator, -1, p) % p
        for j, a in enumerate(e):
            if a:
                assert val[j] is not None, 'a variable of the row is not a certificate variable'
                v = v * pow(val[j], a, p) % p
        s = (s + v) % p
    return s


def cmd_eval():
    rhs = opt('--rhs')
    zero = [x for x in (opt('--zero', '') or '').split(',') if x]
    setv = {kv.split('=')[0]: Fraction(kv.split('=')[1]) for kv in (opt('--set', '') or '').split(',') if kv}
    npr = int(opt('--primes', '2')); npt = int(opt('--points', '2'))
    seed = opt('--seed')
    rng = random.Random(int(seed)) if seed else random.SystemRandom()
    certf, expf = sys.argv[2], sys.argv[3]
    C = Cert(certf)
    E, esha = load_export(expf)
    names = E['names']
    log('certificate %s: %d bytes, param %s, vars %s, %d rows, deg D %d' % (
        os.path.basename(certf), len(C.mm), C.param, C.vars, len(C.labels), len(C.D) - 1))
    log('export sha256 (uncompressed) %s; rhs %s; zero %s; set %s' % (esha, rhs, zero, setv))
    assert C.D and C.D[-1] == 1 and any(C.D), 'D zero or not monic'
    sh = C.content_sha256()
    log('content sha256 recomputed from the bytes: %s (stored: %s)' % (sh, C.stored_sha256()))
    jet = C.vars
    assert 'T2' in jet and set(jet) - {'T2'} <= set(names), jet
    assert not (set(jet) & set(zero)) and not (set(jet) & set(setv))
    # the rows, rebuilt from the export
    rows = []
    for lab in C.labels:
        if lab == 'T2*gM-1':
            rows.append(('G', export_poly(E['gM'], names)))
        else:
            mt = re.fullmatch(r'E(\d+)', lab)
            assert mt, 'unknown label %s' % lab
            rows.append(('E', export_poly(E['equations'][int(mt.group(1))], names)))
    tags = []
    for ip in range(npr):
        p = rand_prime(rng)
        for ipt in range(npt):
            t0 = rng.randrange(1, p)
            x0 = {n: rng.randrange(1, p) for n in jet}
            tags.append((p, t0, x0))
    # evaluation of the rows at each (p, t0, x0)
    Fv = []
    for p, t0, x0 in tags:
        val = []
        for n in names:
            if n == 'h':
                val.append(t0)
            elif n in zero:
                val.append(0)
            elif n in setv:
                val.append(setv[n].numerator % p * pow(setv[n].denominator, -1, p) % p)
            elif n in x0:
                val.append(x0[n])
            else:
                val.append(None)
        fv = []
        for kind, P in rows:
            v = ev_poly(P, val, p)
            if kind == 'G':
                v = (x0['T2'] * v - 1) % p
            fv.append(v)
        Fv.append(fv)
    # stream the cofactors: acc[a][i] = C_i(t0, x0) mod p
    acc = [[0] * len(rows) for _ in tags]
    tpw = []
    for p, t0, x0 in tags:
        pw = [1]
        for _ in range(4000):
            pw.append(pw[-1] * t0 % p)
        tpw.append(pw)
    first = None
    nent = nco = 0
    seen = set()
    for i, m, terms in C.entries():
        assert len(m) == len(jet) and 0 <= i < len(rows)
        assert (i, m) not in seen, 'duplicate cofactor entry'
        seen.add((i, m))
        nent += 1
        xm = []
        for (p, t0, x0) in tags:
            v = 1
            for n, a in zip(jet, m):
                if a:
                    v = v * pow(x0[n], a, p) % p
            xm.append(v)
        for k, num, den in terms:
            nco += 1
            if first is None:
                first = (i, m, k)
            cache = {}
            for a, (p, t0, x0) in enumerate(tags):
                if p not in cache:
                    dd = den % p
                    assert dd, 'denominator divisible by the random prime (rerun)'
                    cache[p] = num % p * pow(dd, -1, p) % p
                acc[a][i] = (acc[a][i] + cache[p] * tpw[a][k] % p * xm[a]) % p
        if nent % 500 == 0:
            log('  %d entries, %d coefficients' % (nent, nco))
    log('streamed %d cofactor entries, %d coefficients, %d cofactors' % (nent, nco, len(set(i for i, _ in seen))))
    ok = True
    ctrl = dict(cof=True, D=True, swap=True)
    rhs_idx = None if rhs in (None, '1') else jet.index(rhs)
    for a, (p, t0, x0) in enumerate(tags):
        Dv = 0
        for k, c in enumerate(C.D):
            if c:
                Dv = (Dv + c.numerator % p * pow(c.denominator, -1, p) * tpw[a][k]) % p
        rv = 1 if rhs_idx is None else x0[jet[rhs_idx]]
        S = sum(acc[a][i] * Fv[a][i] for i in range(len(rows))) % p
        R = (Dv * rv - S) % p
        # controls
        i1, m1, k1 = first
        xm1 = 1
        for n, e in zip(jet, m1):
            xm1 = xm1 * pow(x0[n], e, p) % p
        Rc = (R - tpw[a][k1] * xm1 * Fv[a][i1]) % p
        kD = (len(C.D) - 1) // 2
        RD = (R + tpw[a][kD] * rv) % p
        nz = [i for i in range(len(rows)) if acc[a][i]]
        i2, i3 = nz[0], nz[-1]
        Ss = (S - acc[a][i2] * Fv[a][i2] - acc[a][i3] * Fv[a][i3] + acc[a][i2] * Fv[a][i3] + acc[a][i3] * Fv[a][i2]) % p
        Rs = (Dv * rv - Ss) % p
        log('p = %d, t0 = %d: residual %s; controls: cofactor+1 %s, D+t^%d %s, rows %s<->%s swapped %s' % (
            p, t0, 'ZERO' if R == 0 else 'NON-ZERO', 'FAILED' if Rc else 'passed(!)', kD, 'FAILED' if RD else
            'passed(!)', C.labels[i2], C.labels[i3], 'FAILED' if Rs else 'passed(!)'))
        ok &= R == 0
        ctrl['cof'] &= Rc != 0; ctrl['D'] &= RD != 0; ctrl['swap'] &= Rs != 0
    print('REF RESULT (eval): %s at %d (prime, point) pairs; content sha256 %s; controls detected: %s' % (
        'IDENTITY HOLDS' if ok else 'IDENTITY FAILS', len(tags), sh, all(ctrl.values())))
    return ok


# ------------------------------------------------------------------------------------------- exact gcd statement
def polymod(D, p):
    return [c.numerator % p * pow(c.denominator, -1, p) % p for c in D]


def pgcd(a, b, p):
    def trim(x):
        while x and x[-1] == 0:
            x.pop()
        return x
    a, b = trim(list(a)), trim(list(b))
    while b:
        inv = pow(b[-1], -1, p)
        while len(a) >= len(b):
            if a[-1]:
                q = a[-1] * inv % p
                s = len(a) - len(b)
                for j in range(len(b)):
                    a[s + j] = (a[s + j] - q * b[j]) % p
            a.pop()
            a = trim(a)
        a, b = b, a
    return a


def cmd_gcd():
    npr = int(opt('--primes', '2'))
    seed = opt('--seed')
    rng = random.Random(int(seed)) if seed else random.SystemRandom()
    Ds = []
    for f in sys.argv[2:4]:
        C = Cert(f)
        assert C.D[-1] == 1, 'not monic'
        v = next(k for k, c in enumerate(C.D) if c)
        Ds.append((C.D, v))
        log('%s: deg D %d, ord_t D %d (exact), monic, content sha256 %s' % (os.path.basename(f), len(C.D) - 1, v,
                                                                             C.content_sha256()))
    v = min(Ds[0][1], Ds[1][1])
    res = []
    for _ in range(npr):
        p = rand_prime(rng)
        assert all(c.denominator % p for D, _ in Ds for c in D)
        g = pgcd(polymod(Ds[0][0], p), polymod(Ds[1][0], p), p)
        res.append((p, len(g) - 1))
        log('p = %d: deg gcd(D1 mod p, D2 mod p) = %d' % (p, len(g) - 1))
    ok = any(d == v for _, d in res)
    print('REF RESULT (gcd): %s' % ('gcd over Q = t^%d EXACTLY (t^%d divides both exactly; deg gcd mod p = %d)' % (v, v, v)
                                   if ok else 'gcd over Q has degree > %d or the primes were unlucky: %s' % (v, res)))
    return ok


if __name__ == '__main__':
    c = sys.argv[1]
    ok = cmd_eval() if c == 'eval' else cmd_gcd() if c == 'gcd' else None
    if ok is None:
        print(__doc__ if __doc__ else open(__file__).read()[:3000])
    sys.exit(0 if ok else 1)
