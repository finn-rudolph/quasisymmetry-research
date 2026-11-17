"""M31: straight-line certificates for ideal membership over Q.

An SLP is a list of polynomials e_0, e_1, ... in Q[names]:
  * RAW elements: the conditions of a qexp.py dump (file order), possibly followed by GEN elements (equations of a
    parameter locus, e.g. 12 h0^2 - 5 h0 g0 - 2);
  * STEP k: e_k := (sum_j m_j e_j) / d with explicit multiplier polynomials m_j, j < k, and d a product of powers of the
    declared GUARDS of the chart (exact division);
  * CLAIM k P: e_k equals the polynomial P (typically P = (product of guards) * (target variable)).
Soundness: by induction every e_k vanishes at every common zero of the RAW and GEN elements at which no guard
vanishes.  A verifier only has to (1) recompute each combination by exact multiplication and addition, (2) check the
exact division by multiplying back, (3) check that every divisor is a product of declared guards, (4) compare the
claims.  slp_verify.py does this with python-flint from the text file alone; slp2singular.py writes the same checks as a
Singular script (independent arithmetic).

This module is the GENERATOR side (heuristic elimination with bookkeeping).  File format (text):
    RING <comma separated names>
    RAW <path of the qexp dump relative to the repository root> <sha256 of the file>
    GUARD <poly>
    GEN <k> <poly>
    STEP <k> DIV <poly>
    T <j> <poly>
    CLAIM <k> <poly>
    NOTE <free text>
"""
import os, hashlib
from flint import fmpq_mpoly_ctx, fmpq, fmpz, Ordering
import qexp

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def parse_poly(s, ctx, ix):
    """expanded polynomial with rational coefficients, flint or Singular syntax (no parentheses)"""
    import re
    nv = len(ix)
    d = {}
    for t in re.findall(r'[+-]?[^+-]+', s.replace(' ', '')):
        sg = 1
        if t[0] in '+-':
            sg = -1 if t[0] == '-' else 1
            t = t[1:]
        co = fmpq(sg); mon = [0] * nv
        for fac in t.split('*'):
            if fac[0].isdigit():
                if '/' in fac:
                    a, b = fac.split('/')
                    co = co * fmpq(int(a), int(b))
                else:
                    co = co * int(fac)
            elif '^' in fac:
                v, e = fac.split('^')
                mon[ix[v]] += int(e)
            else:
                mon[ix[fac]] += 1
        mon = tuple(mon)
        d[mon] = d[mon] + co if mon in d else co
    return ctx.from_dict(d)


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        h.update(fh.read())
    return h.hexdigest()


class SLP:
    def __init__(self, raw_path, guards, extra_names=()):
        self.raw_path = os.path.relpath(os.path.abspath(raw_path), ROOT)
        self.ctx, self.names, conds, self.meta = qexp.load(raw_path, extra_names=extra_names)
        self.gen = dict(zip(self.names, self.ctx.gens()))
        self.ix = {n: i for i, n in enumerate(self.names)}
        self.zero = self.ctx.from_dict({})
        self.one = self.zero + 1
        self.el = [f for st, lab, f in conds]
        self.stage = [st for st, lab, f in conds]
        self.nraw = len(self.el)
        self.lines = ['RING ' + ','.join(self.names), 'RAW %s %s' % (self.raw_path, sha256(raw_path))]
        self.guards = []
        for u in guards:
            self.add_guard(u)
        self.sh = {}                 # element index -> "shadow" divisor (a polynomial known to divide it), default 1

    # ---------------------------------------------------------------- basic
    def P(self, s):
        """polynomial from a string in flint / Singular syntax"""
        if not isinstance(s, str):
            return s
        return parse_poly(s, self.ctx, self.ix)

    def add_guard(self, u):
        u = self.P(u)
        self.guards.append(u)
        self.lines.append('GUARD ' + str(u))

    def add_gen(self, f, note=None):
        f = self.P(f)
        self.el.append(f); self.stage.append(0)
        k = len(self.el) - 1
        self.lines.append('GEN %d %s' % (k, f))
        if note:
            self.lines.append('NOTE ' + note)
        return k

    def note(self, text):
        self.lines.append('NOTE ' + text)

    def strip(self, f):
        """(d, q): d = (rational content) * (maximal product of guard powers dividing f), f = d q"""
        if f.is_zero():
            return self.one, f
        d = self.one
        for u in self.guards:
            while True:
                q, r = divmod(f, u)
                if r.is_zero():
                    f = q; d = d * u
                else:
                    break
        den = fmpz(1); num = fmpz(0)
        cs = f.coeffs()
        for co in cs:
            den = den.lcm(co.q)
        for co in cs:
            num = num.gcd(co.p * (den // co.q))
        c = fmpq(num, den)
        if f.leading_coefficient() < 0:
            c = -c
        return d * c, f * fmpq(c.q, c.p)

    def step(self, terms, div=None, strip=True, stage=0):
        """new element (sum m_j e_j)/d; with strip, d = guard and rational content of the combination"""
        C = self.zero
        tt = []
        for j, m in terms:
            m = self.P(m) if isinstance(m, str) else (m + self.zero)
            if m.is_zero():
                continue
            C = C + m * self.el[j]
            tt.append((j, m))
        if C.is_zero():
            return None
        if div is not None:
            d = self.P(div)
            q, r = divmod(C, d)
            assert r.is_zero(), 'division not exact'
        elif strip:
            d, q = self.strip(C)
        else:
            d, q = self.one, C
        assert (q * d - C).is_zero()
        self.el.append(q); self.stage.append(stage)
        k = len(self.el) - 1
        self.lines.append('STEP %d DIV %s' % (k, d))
        for j, m in tt:
            self.lines.append('T %d %s' % (j, m))
        return k

    def claim(self, k, f):
        f = self.P(f)
        assert (self.el[k] - f).is_zero(), 'claim does not hold'
        self.lines.append('CLAIM %d %s' % (k, f))

    def write(self, path):
        with open(path, 'w') as fh:
            fh.write('\n'.join(self.lines) + '\n')
        return os.path.getsize(path)

    # ---------------------------------------------------------------- polynomial helpers
    def coef(self, f, v, k):
        iv = self.ix[v]
        return self.ctx.from_dict({tuple(m[:iv] + (0,) + m[iv + 1:]): c for m, c in f.to_dict().items() if m[iv] == k})

    def deg(self, f, v):
        return 0 if f.is_zero() else f.degrees()[self.ix[v]]

    def shadow(self, k):
        return self.sh.get(k, self.one)

    def cof(self, k):
        s = self.shadow(k)
        if (s - self.one).is_zero():
            return self.el[k]
        q, r = divmod(self.el[k], s)
        assert r.is_zero()
        return q

    def set_shadow(self, k, s):
        s = self.P(s)
        q, r = divmod(self.el[k], s)
        assert r.is_zero()
        self.sh[k] = s

    def psub(self, kf, kp, v):
        """pseudo-substitution: the pivot element kp is cf v + rest (degree 1 in v, on cofactors if both elements carry
        the same shadow); returns the index of  cf^d f - q p  (v eliminated from f), or kf if v does not occur in f"""
        same = (self.shadow(kf) - self.shadow(kp)).is_zero()
        f = self.cof(kf) if same else self.el[kf]
        p = self.cof(kp) if same else self.el[kp]
        if not same:
            assert (self.shadow(kp) - self.one).is_zero(), 'pivot with a shadow applied to an element without it'
        d = self.deg(f, v)
        if d == 0:
            return kf
        assert self.deg(p, v) == 1
        cf = self.coef(p, v, 1); rest = self.coef(p, v, 0)
        V = self.gen[v]
        # q = sum_k c_k cf^(d-k) sum_{i<k} (cf v)^i (-rest)^(k-1-i)
        q = self.zero
        cfp = [self.one]
        for i in range(d):
            cfp.append(cfp[-1] * cf)
        for k in range(1, d + 1):
            ck = self.coef(f, v, k)
            if ck.is_zero():
                continue
            inner = self.zero
            for i in range(k):
                inner = inner + (cf * V) ** i * (-rest) ** (k - 1 - i)
            q = q + ck * cfp[d - k] * inner
        knew = self.step([(kf, cfp[d]), (kp, -q)], stage=max(self.stage[kf], self.stage[kp]))
        if knew is not None:
            sh = self.shadow(kf)
            if not (sh - self.one).is_zero():
                qq, rr = divmod(self.el[knew], sh)
                if rr.is_zero():
                    self.sh[knew] = sh
            assert self.deg(self.cof(knew) if same else self.el[knew], v) == 0
        return knew

    def kill(self, k, v, kz):
        """el[kz] = G * v with G free of v; returns the index of (G * el[k] restricted to v = 0) / guards"""
        f = self.el[k]
        if self.deg(f, v) == 0:
            return k
        V = self.gen[v]
        G, r = divmod(self.el[kz], V)
        assert r.is_zero() and self.deg(G, v) == 0
        f0 = self.coef(f, v, 0)
        A, r = divmod(f - f0, V)
        assert r.is_zero()
        return self.step([(k, G), (kz, -A)], stage=self.stage[k])
