"""Referee of M288: a small free differential algebra, written from scratch (no sympy).

Polynomials are dicts {monomial: Fraction}; a monomial is a sorted tuple of (atom, exponent) with
nonzero integer exponents (Laurent monomials). T, X, P are derivations on atoms: an atom without a
rule gets the new atom "op[atom]". P acts on non-mode atoms as T (P = T + omega D, coefficients are
rotation-invariant). Atoms derived from a mode atom are modes.
"""
from fractions import Fraction as Fr


def mono_mul(m1, m2):
    if not m1:
        return m2
    if not m2:
        return m1
    d = dict(m1)
    for a, e in m2:
        d[a] = d.get(a, 0) + e
    return tuple(sorted((a, e) for a, e in d.items() if e != 0))


def add(*ps):
    out = {}
    for p in ps:
        for m, c in p.items():
            out[m] = out.get(m, 0) + c
    return {m: c for m, c in out.items() if c != 0}


def scale(p, k):
    k = Fr(k)
    return {m: c * k for m, c in p.items()} if k != 0 else {}


def sub(p, q):
    return add(p, scale(q, -1))


def mul(p, q):
    out = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = mono_mul(m1, m2)
            out[m] = out.get(m, 0) + c1 * c2
    return {m: c for m, c in out.items() if c != 0}


def prod(*ps):
    out = {(): Fr(1)}
    for p in ps:
        out = mul(out, p)
    return out


def power(p, n):
    out = {(): Fr(1)}
    for _ in range(n):
        out = mul(out, p)
    return out


def const(k):
    return {(): Fr(k)} if k != 0 else {}


def at(name, e=1):
    return {((name, e),): Fr(1)}


def atoms(p):
    s = set()
    for m in p:
        for a, _ in m:
            s.add(a)
    return s


def coeff(p, name, e=1):
    """coefficient of name^e (exactly that power) as a polynomial"""
    out = {}
    for m, c in p.items():
        d = dict(m)
        if d.get(name, 0) == e:
            del d[name]
            mm = tuple(sorted(d.items()))
            out[mm] = out.get(mm, 0) + c
    return {m: c for m, c in out.items() if c != 0}


def without(p, names):
    """drop every monomial containing an atom of names"""
    return {m: c for m, c in p.items() if not any(a in names for a, _ in m)}


def subs(p, table):
    """substitute atoms by polynomials (positive exponents only for substituted atoms)"""
    out = {}
    for m, c in p.items():
        term = {(): c}
        for a, e in m:
            if a in table:
                assert e > 0, (a, e)
                term = mul(term, power(table[a], e))
            else:
                term = mul(term, {((a, e),): Fr(1)})
        for mm, cc in term.items():
            out[mm] = out.get(mm, 0) + cc
    return {m: c for m, c in out.items() if c != 0}


def nterms(p):
    return len(p)


def degree_in(p, name):
    return max((dict(m).get(name, 0) for m in p), default=-1)


def by_power(p, name):
    """{k: coefficient of name^k}"""
    out = {}
    for m, c in p.items():
        d = dict(m)
        k = d.pop(name, 0)
        mm = tuple(sorted(d.items()))
        out.setdefault(k, {})
        out[k][mm] = out[k].get(mm, 0) + c
    return {k: {m: c for m, c in v.items() if c != 0} for k, v in out.items()}


class Env:
    def __init__(self, modes=()):
        self.rules = {"T": {}, "X": {}, "P": {}}
        self.modes = set(modes)
        self.cache = {}

    def set(self, op, name, poly):
        self.rules[op][name] = poly
        self.cache.clear()

    def image(self, op, a):
        if op == "P" and a not in self.modes:
            op = "T"
        key = (op, a)
        if key in self.cache:
            return self.cache[key]
        if a in self.rules[op]:
            img = self.rules[op][a]
        else:
            new = "%s[%s]" % (op, a)
            if a in self.modes:
                self.modes.add(new)
            img = at(new)
        self.cache[key] = img
        return img

    def d(self, op, p):
        out = {}
        for m, c in p.items():
            for i, (a, e) in enumerate(m):
                img = self.image(op, a)
                if not img:
                    continue
                rest = list(m)
                if e == 1:
                    rest.pop(i)
                else:
                    rest[i] = (a, e - 1)
                rest = tuple(rest)
                f = c * e
                for m2, c2 in img.items():
                    mm = mono_mul(rest, m2)
                    out[mm] = out.get(mm, 0) + f * c2
        return {m: c for m, c in out.items() if c != 0}

    def T(self, p):
        return self.d("T", p)

    def X(self, p):
        return self.d("X", p)

    def P(self, p):
        return self.d("P", p)


NCHECK = [0]


def is_zero(p, what):
    if p:
        items = list(p.items())[:6]
        raise SystemExit("FAILED: %s :: %d terms, e.g. %s" % (what, len(p), items))
    NCHECK[0] += 1


def show(p, maxlen=400):
    parts = []
    for m, c in sorted(p.items(), key=lambda t: str(t[0])):
        s = "*".join(a if e == 1 else "%s^%d" % (a, e) for a, e in m) or "1"
        parts.append(("%s*" % c if c != 1 else "") + s)
    s = " + ".join(parts)
    return s if len(s) < maxlen else s[:maxlen] + " ... [%d terms]" % len(p)
