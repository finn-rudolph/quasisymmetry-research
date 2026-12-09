#!/usr/bin/env python3
"""M152: the independent checker of leaf certificates (format "M152/1", see FORMAT.md).

It reads only the canonical rows (swarm/M146/attach/rows/*.txt, verified by sha256) and the certificate files.  It
shares no code with the generators in gen/ (its own parser, its own series arithmetic).  It does no search: it
substitutes, expands, multiplies and compares.  The only recomputations are those a certificate names explicitly
(op "resultant", "gcd"), and they are counted separately.  Any failed comparison, unknown key, malformed input or
other error raises, and the run exits with status 1 ("FAIL").  The header is checked too (after review M152, verdict
2 and its addendum): the 14 constants are fixed (no fix_constants), residuals come from a whitelist (sum of multiples
of rows and field residuals), D(y) - D_y is a field check wherever the chart gives D(y) outright (at least t, c, d,
u), every other field component enters a residual with a nonzero multiplier and a range reaching its valuation,
the coefficient derivation is the jet shift, inverse pairs join a chart symbol to a fresh symbol, hypotheses are
nonzero polynomials, static substitutions are changes of coordinates, inverse symbols are fresh and distinct, gcd only
in one common variable.  Every PASS line prints the statement's assumptions.  See FORMAT.md, "Header rules".

Usage:  python check.py CERT.json [CERT.json ...]        (from anywhere; paths in a certificate are relative to it)
        python check.py --mutate-row NAME:TERM CERT.json negative control: the monomial TERM (canonical syntax, e.g.
                                                         "R3_H04:u^5") is added to the canonical polynomial NAME in
                                                         memory; the check must fail
"""
import hashlib
import json
import re
import sys
import time
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx, fmpz

INF = 10 ** 9
MUTATE_ROW = False
# fixed by the canonical system, not by the certificate (review M152, verdict 2)
CONSTANTS = ("dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG")
ROWS = ("R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40")
COORDS = ("t", "c", "d", "a", "u", "v", "e")       # the seven coordinates; D_y are the field components


class CheckError(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise CheckError(msg)


# ---------------------------------------------------------------- canonical files: a parser of their own
_TERM = re.compile(r"([+-]?)([^+-]+)")


def parse_poly_file(path):
    """{name: [(Fraction, {var: exp}), ...]} from lines 'poly NAME = t1+t2-...;' (no parentheses in these files)."""
    return parse_poly_file_text(Path(path).read_text(), path)


def parse_poly_file_text(text, path="<text>"):
    out = {}
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("poly "):
            continue
        name, _, body = line[5:].partition("=")
        body = body.strip()
        need(body.endswith(";"), f"{path}: unterminated line {name}")
        body = body[:-1].replace(" ", "")
        terms = []
        pos = 0
        while pos < len(body):
            m = _TERM.match(body, pos)
            need(m and m.end() > pos, f"{path}: cannot parse near {body[pos:pos+30]}")
            sign, txt = m.group(1), m.group(2)
            co = Fraction(-1 if sign == "-" else 1)
            mono = {}
            for fac in txt.split("*"):
                if re.fullmatch(r"\d+(/\d+)?", fac):
                    co *= Fraction(fac)
                else:
                    mm = re.fullmatch(r"([A-Za-z][A-Za-z0-9_]*)(\^(\d+))?", fac)
                    need(mm, f"{path}: bad factor {fac}")
                    v = mm.group(1)
                    mono[v] = mono.get(v, 0) + int(mm.group(3) or 1)
            terms.append((co, mono))
            pos = m.end()
        out[name.strip()] = terms
    return out


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


# ---------------------------------------------------------------- truncated Laurent series with precision
class Ser:
    """sum_{j} c[j] p^(v+j) + O(p^pr).  v is a lower bound of the valuation (leading zeros stripped);
    coefficients beyond v+len(c) and below pr are zero; pr = INF means exact."""
    __slots__ = ("v", "c", "pr")
    ctx = None          # the coefficient ring (fmpq_mpoly_ctx)
    cder = None         # derivation of the coefficient ring (None: zero), for D-regular congruences
    Dp = None           # the series D(p)
    cap = 40            # relative precision for inverses of exact non-monomials
    norm = None         # Laurent normalization of coefficients (congruence charts with inverse symbols)

    def __init__(self, v, c, pr):
        zero = Ser.ctx.constant(0)
        c = list(c) if Ser.norm is None else [Ser.norm(x) for x in c]
        if pr < INF:
            c = c[: max(0, pr - v)]
        k = 0
        while k < len(c) and c[k] == zero:
            k += 1
        v += k
        c = c[k:]
        while c and c[-1] == zero:
            c.pop()
        if not c:
            v = pr if pr < INF else 0
        self.v, self.c, self.pr = v, c, pr

    @staticmethod
    def scalar(x):
        if isinstance(x, (int, fmpq)):
            x = Ser.ctx.constant(x)     # a number as a constant polynomial (Laurent normalization needs one)
        return Ser(0, [x], INF)

    def __add__(self, o):
        if not isinstance(o, Ser):
            o = Ser.scalar(o)
        if not self.c:
            return Ser(o.v, o.c, min(o.pr, self.pr))
        if not o.c:
            return Ser(self.v, self.c, min(o.pr, self.pr))
        v = min(self.v, o.v)
        pr = min(self.pr, o.pr)
        top = max(self.v + len(self.c), o.v + len(o.c))
        if pr < INF:
            top = min(top, pr)
        c = [Ser.ctx.constant(0)] * max(0, top - v)
        for s in (self, o):
            for j, x in enumerate(s.c):
                k = s.v + j - v
                if k < len(c):
                    c[k] = c[k] + x
        return Ser(v, c, pr)

    __radd__ = __add__

    def __neg__(self):
        return Ser(self.v, [-x for x in self.c], self.pr)

    def __sub__(self, o):
        return self + (-o if isinstance(o, Ser) else -o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, Ser):
            return Ser(self.v, [x * o for x in self.c], self.pr)
        v = self.v + o.v
        pr = min(self.pr + o.v if self.pr < INF else INF, o.pr + self.v if o.pr < INF else INF)
        if not self.c or not o.c:
            return Ser(v, [], pr)
        n = len(self.c) + len(o.c) - 1
        if pr < INF:
            n = min(n, pr - v)
        c = [Ser.ctx.constant(0)] * max(0, n)
        for i, x in enumerate(self.c):
            if i >= n:
                break
            for j in range(min(len(o.c), n - i)):
                c[i + j] = c[i + j] + x * o.c[j]
        return Ser(v, c, pr)

    __rmul__ = __mul__

    def inv(self):
        need(self.c, "inverse of a series with no known nonzero coefficient")
        a0 = self.c[0]
        need(a0.is_constant() and a0 != 0, f"inverse: leading coefficient {a0} is not a nonzero number")
        a0i = fmpq(1) / a0.leading_coefficient()
        if self.pr >= INF and len(self.c) == 1:
            return Ser(-self.v, [Ser.ctx.constant(a0i)], INF)
        rel = (self.pr - self.v) if self.pr < INF else Ser.cap
        out = [Ser.ctx.constant(a0i)]
        for k in range(1, rel):
            s = Ser.ctx.constant(0)
            for j in range(1, min(k, len(self.c) - 1) + 1):
                s = s + self.c[j] * out[k - j]
            out.append(-s * a0i)
        return Ser(-self.v, out, -self.v + rel)

    def __truediv__(self, o):
        if not isinstance(o, Ser):
            return self * (fmpq(1) / o)
        return self * o.inv()

    def dp(self):  # d/dp
        return Ser(self.v - 1, [x * (self.v + j) for j, x in enumerate(self.c)],
                   self.pr - 1 if self.pr < INF else INF)

    def D(self):
        out = self.dp() * Ser.Dp
        if Ser.cder is not None:
            out = out + Ser(self.v, [Ser.cder(x) for x in self.c], self.pr)
        return out

    def coeff(self, e):
        need(e < self.pr, f"coefficient p^{e} requested beyond the precision {self.pr}")
        k = e - self.v
        return self.c[k] if 0 <= k < len(self.c) else Ser.ctx.constant(0)

    def __pow__(self, n):
        need(isinstance(n, int), "non-integer power")
        if n < 0:
            return self.inv() ** (-n)
        r = Ser.scalar(Ser.ctx.constant(1))
        b = self
        while n:
            if n & 1:
                r = r * b
            n >>= 1
            if n:
                b = b * b
        return r


# ---------------------------------------------------------------- certificate expressions
_TOK = re.compile(r"\s*(?:(\d+)|([A-Za-z_][A-Za-z0-9_]*)|(\*\*|[-+*/^(),\[\]]))")


def tokenize(s):
    toks, pos = [], 0
    s = s.strip()
    while pos < len(s):
        m = _TOK.match(s, pos)
        need(m and m.end() > pos, f"cannot tokenize {s[pos:pos+30]!r}")
        if m.group(1):
            toks.append(("num", int(m.group(1))))
        elif m.group(2):
            toks.append(("id", m.group(2)))
        else:
            toks.append(("op", "^" if m.group(3) == "**" else m.group(3)))
        pos = m.end()
        while pos < len(s) and s[pos].isspace():
            pos += 1
    return toks


class Expr:
    """Recursive-descent evaluation: + - * / ^ (integer exponents), parentheses, D(...), numbers, names.
    env(name) returns a value; values support + - * and, if divisible, /; numbers are fmpq."""

    def __init__(self, text, env, D=None):
        self.t = tokenize(text)
        self.i = 0
        self.env, self.Dfun, self.text = env, D, text

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else (None, None)

    def take(self, kind=None, val=None):
        tok = self.peek()
        need(tok[0] is not None and (kind is None or tok[0] == kind) and (val is None or tok[1] == val),
             f"syntax error in {self.text!r} at token {self.i}")
        self.i += 1
        return tok

    def run(self):
        x = self.sum()
        need(self.i == len(self.t), f"trailing tokens in {self.text!r}")
        return x

    def sum(self):
        if self.peek() == ("op", "-"):
            self.take()
            x = -self.prod()
        else:
            if self.peek() == ("op", "+"):
                self.take()
            x = self.prod()
        while self.peek() in (("op", "+"), ("op", "-")):
            op = self.take()[1]
            y = self.prod()
            x = x + y if op == "+" else x - y
        return x

    def prod(self):
        x = self.power()
        while self.peek() in (("op", "*"), ("op", "/")):
            op = self.take()[1]
            y = self.power()
            if op == "*":
                x = x * y
            else:
                x = divide(x, y)
        return x

    def power(self):
        x = self.atom()
        if self.peek() == ("op", "^"):
            self.take()
            neg = False
            if self.peek() == ("op", "-"):
                self.take()
                neg = True
            n = self.take("num")[1]
            x = x ** (-n if neg else n)
        return x

    def atom(self):
        tok = self.take()
        if tok[0] == "num":
            return fmpq(tok[1])
        if tok == ("op", "("):
            x = self.sum()
            self.take("op", ")")
            return x
        if tok == ("op", "-"):
            return -self.power()
        if tok[0] == "id":
            if tok[1] == "D" and self.peek() == ("op", "("):
                need(self.Dfun is not None, "D(...) not available here")
                self.take()
                x = self.sum()
                self.take("op", ")")
                return self.Dfun(x)
            return self.env(tok[1])
        raise CheckError(f"syntax error in {self.text!r}")


def field_tokens(toks):
    """replace each occurrence of the field residual D(y) - D_y (y a coordinate) by one token ("res", y), but only
    where it is a complete summand: preceded by the start, '(' or '+', and followed by the end, ')', '+' or '-'"""
    out, i = [], 0
    while i < len(toks):
        w = toks[i:i + 6]
        if (len(w) == 6 and w[0] == ("id", "D") and w[1] == ("op", "(") and w[2][0] == "id" and w[2][1] in COORDS
                and w[3] == ("op", ")") and w[4] == ("op", "-") and w[5] == ("id", "D_" + w[2][1])
                and (not out or out[-1] in (("op", "("), ("op", "+")))
                and (i + 6 == len(toks) or toks[i + 6] in (("op", ")"), ("op", "+"), ("op", "-")))):
            out.append(("res", w[2][1]))
            i += 6
        else:
            out.append(toks[i])
            i += 1
    return out


class Shape:
    """Whitelist of residual expressions (fails closed).  A residual must be a sum of terms, each a product of
    exactly one basic residual (a canonical row R0..R7, or a field residual D(y) - D_y written as a complete
    summand) with multipliers; a multiplier contains no row, no field residual, no D(...) and no other canonical
    name.  Basic residuals may not be divided by, raised to a power, or added to a multiplier.  So the residual is
    an element of the ideal of S times functions: sum_i m_i B_i."""

    def __init__(self, text, multiplier_ok):
        self.t = field_tokens(tokenize(text))
        self.i, self.text, self.ok_name = 0, text, multiplier_ok
        self.fields = set()

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else (None, None)

    def take(self):
        need(self.i < len(self.t), f"residual {self.text!r}: unexpected end")
        self.i += 1
        return self.t[self.i - 1]

    def run(self):
        sh = self.sum()
        need(self.i == len(self.t), f"residual {self.text!r}: trailing tokens")
        need(sh == "R", f"residual {self.text!r} is not a combination sum_i m_i B_i of rows and field residuals")
        return self.fields

    def sum(self):
        shapes = []
        if self.peek() in (("op", "-"), ("op", "+")):
            self.take()
        shapes.append(self.prod())
        while self.peek() in (("op", "+"), ("op", "-")):
            self.take()
            shapes.append(self.prod())
        need(len(set(shapes)) == 1, f"residual {self.text!r}: a basic residual added to a non-residual term")
        return shapes[0]

    def prod(self):
        shapes = [self.power()]
        while self.peek() in (("op", "*"), ("op", "/")):
            op = self.take()[1]
            sh = self.power()
            need(not (op == "/" and sh == "R"), f"residual {self.text!r}: division by a residual")
            shapes.append(sh)
        need(shapes.count("R") <= 1, f"residual {self.text!r}: a product of two residuals")
        return "R" if "R" in shapes else "M"

    def power(self):
        sh = self.atom()
        if self.peek() == ("op", "^"):
            need(sh == "M", f"residual {self.text!r}: a power of a residual")
            self.take()
            if self.peek() == ("op", "-"):
                self.take()
            tok = self.take()
            need(tok[0] == "num", f"residual {self.text!r}: non-integer exponent")
        return sh

    def atom(self):
        tok = self.take()
        if tok[0] == "num":
            return "M"
        if tok[0] == "res":
            self.fields.add(tok[1])
            return "R"
        if tok == ("op", "("):
            sh = self.sum()
            need(self.take() == ("op", ")"), f"residual {self.text!r}: missing )")
            return sh
        if tok == ("op", "-"):
            return self.power()
        if tok[0] == "id":
            need(tok[1] != "D", f"residual {self.text!r}: D(...) outside a field residual D(y) - D_y")
            if tok[1] in ROWS:
                return "R"
            need(self.ok_name(tok[1]), f"residual {self.text!r}: {tok[1]} is not allowed in a multiplier")
            return "M"
        raise CheckError(f"residual {self.text!r}: syntax")


def divide(x, y):
    if isinstance(y, fmpq):
        return x * (fmpq(1) / y)
    if isinstance(y, Ser):
        if not isinstance(x, Ser):
            x = Ser.scalar(x if not isinstance(x, fmpq) else Ser.ctx.constant(x))
        return x / y
    # polynomial division: only by a nonzero constant
    need(y.is_constant() and y != 0, f"division by the non-constant {y}")
    return x * (fmpq(1) / y.leading_coefficient())


# ---------------------------------------------------------------- the checker
class Checker:
    def __init__(self, cert_path):
        self.path = Path(cert_path).resolve()
        self.base = self.path.parent
        self.cert = json.loads(self.path.read_text())
        self.stats = {"identities": 0, "identity_terms": 0, "pivots": 0, "recomputations": 0, "branches": 0,
                      "expectations": 0, "splits": 0}
        self.log = []

    def say(self, *a):
        msg = " ".join(str(x) for x in a)
        self.log.append(msg)
        print("  " + msg, flush=True)

    # -- input
    def load_inputs(self):
        cert = self.cert
        need(cert.get("format") == "M152/1", "unknown format")
        root = (self.base / cert["input"]["dir"]).resolve()
        self.files = {}
        for fname, digest in cert["input"]["sha256"].items():
            p = root / fname
            got = sha256(p)
            need(got == digest, f"sha256 of {fname}: {got} != {digest}")
            self.files[fname] = parse_poly_file(p)
        self.say("inputs: " + ", ".join(f"{k} sha256 {v[:8]}.. OK" for k, v in cert["input"]["sha256"].items()))
        self.canon = {}
        for fname in self.files:
            for name, terms in self.files[fname].items():
                need(name not in self.canon, f"duplicate canonical name {name}")
                self.canon[name] = terms
        if MUTATE_ROW:
            name, _, term = MUTATE_ROW.partition(":")
            need(name in self.canon, f"mutation target {name} unknown")
            extra = parse_poly_file_text(f"poly X = {term};")["X"]
            self.canon[name] = self.canon[name] + extra
            self.say(f"NEGATIVE CONTROL: the term {term} added to {name}")

    # -- ring
    def make_ring(self):
        ring = self.cert["ring"]
        self.vars = list(ring["vars"])
        need(len(set(self.vars)) == len(self.vars), "repeated ring variable")
        self.ctx = fmpq_mpoly_ctx.get(tuple(self.vars), "degrevlex")
        Ser.ctx = self.ctx
        self.gen = dict(zip(self.vars, self.ctx.gens()))

    def poly(self, text, extra=None):
        if extra is None and "(" not in text and len(text) > 200:
            return self.fast_poly(text)
        def env(n):
            if extra and n in extra:
                return extra[n]
            need(n in self.gen, f"unknown name {n} in {text!r}")
            return self.gen[n]
        x = Expr(text, env).run()
        if isinstance(x, fmpq):
            x = self.ctx.constant(x)
        return x

    def fast_poly(self, text):
        """a sum of monomials 'c*x^2*y - 3/4*z + ...' (no parentheses): the canonical-file term parser"""
        terms = parse_poly_file_text(f"poly X = {text};")["X"]
        idx = {v: i for i, v in enumerate(self.vars)}
        out = {}
        for co, mono in terms:
            ex = [0] * len(self.vars)
            for v, e in mono.items():
                need(v in idx, f"unknown name {v}")
                ex[idx[v]] += e
            ex = tuple(ex)
            out[ex] = out.get(ex, 0) + co
        return self.ctx.from_dict({k: fmpq(v.numerator, v.denominator) for k, v in out.items() if v != 0})

    # -- evaluation of a canonical polynomial at an environment of values (series or polynomials)
    def evaluate(self, name, value_of, one):
        terms = self.canon[name]
        groups = {}
        for co, mono in terms:
            key = tuple(sorted((v, e) for v, e in mono.items() if v not in self.const_names))
            sc = self.ctx.constant(fmpq(co.numerator, co.denominator))
            for v, e in mono.items():
                if v in self.const_names:
                    sc = sc * self.const_value(v) ** e
            groups[key] = groups.get(key, self.ctx.constant(0)) + sc
        cache = {(): one}

        def prod(key):
            if key in cache:
                return cache[key]
            head, (v, e) = key[:-1], key[-1]
            r = prod(head) * self.power(v, e, value_of)
            cache[key] = r
            return r

        total = None
        for key in sorted(groups):
            sc = groups[key]
            if sc == 0:
                continue
            term = prod(key) * sc
            total = term if total is None else total + term
        return total if total is not None else one * self.ctx.constant(0)

    def power(self, v, e, value_of):
        k = (v, e)
        if k not in self._pow:
            self._pow[k] = value_of(v) if e == 1 else self.power(v, e - 1, value_of) * value_of(v)
        return self._pow[k]

    def const_value(self, name):
        if name in self.fixed_consts:
            return self.fixed_consts[name]
        need(name in self.gen, f"constant {name} is neither fixed nor a ring variable")
        return self.gen[name]

    # -- charts
    def setup_constants(self, chart):
        need(sorted(self.cert["ring"].get("constants", [])) == sorted(CONSTANTS),
             "ring.constants must be exactly the 14 constants of the canonical system")
        self.const_names = set(CONSTANTS)
        self.fixed_consts = {}
        # a fixed constant restricts the statement to a special system; no certificate uses it (addendum, item 4)
        need(not chart.get("fix_constants"), "chart.fix_constants is not allowed (it restricts the statement)")

    def chart_laurent(self, chart):
        """Curve places (lemma clause C) and D-regular congruences (clause R): series in the uniformizer."""
        self.setup_constants(chart)
        p = chart["uniformizer"]
        Ser.cap = int(chart.get("inverse_precision", 40))
        env = {}
        self.chart_symbols = set()
        series_of = {}      # coefficient symbol -> (series name, its spec)
        reserved = set(CONSTANTS) | set(self.canon)
        need(p not in reserved and p not in self.gen, f"uniformizer {p} is a constant, canonical name or ring variable")
        self.normalizations = []
        for name, spec in chart["series"].items():
            need(name not in reserved and name != p, f"series name {name} is a constant or a canonical name")
            # a Laurent chart (a place on a curve) has no exact series: an exact tail would silently restrict it
            need(chart["kind"] == "congruence" or spec.get("tail", "unknown") == "unknown",
                 f"series {name}: an exact series in a Laurent chart")
            co = [self.poly(x) for x in spec["coeffs"]]
            for k, (x, f) in enumerate(zip(spec["coeffs"], co)):
                if f.is_constant():
                    self.normalizations.append(f"{name}[{spec['val'] + k}] = {x}")
                    continue
                need(len(f) == 1 and f.leading_coefficient() == 1 and f.total_degree() == 1,
                     f"series {name}: coefficient {x} is neither a number nor a single symbol")
                need(x not in CONSTANTS, f"series {name}: coefficient {x} is a constant")
                need(x not in self.chart_symbols, f"series {name}: symbol {x} used twice")
                self.chart_symbols.add(x)
                series_of[x] = (name, spec)
            pr = spec["val"] + len(co) if spec.get("tail", "unknown") == "unknown" else INF
            env[name] = Ser(spec["val"], co, pr)
        env[p] = Ser(1, [self.ctx.constant(1)], INF)

        Ser.norm = None
        self.inverse_pairs, self.inverse_symbols = [], set()
        if chart["kind"] != "congruence":
            # a Laurent chart has no clause R(iii) guard: it may not declare inverse symbols (addendum, item 4)
            need("inverse_pairs" not in chart, "inverse_pairs are allowed only in congruence charts")
        else:
            # inverse symbols of the coefficient ring (c0*ci0 = 1): coefficients are kept Laurent-normalized.
            # A pair joins a series coefficient x to a fresh symbol xi: xi is no constant, in no other pair, no
            # coefficient-derivation image, and occurs at most as the only coefficient of one exact series.
            self.inverse_pairs = [tuple(x) for x in chart.get("inverse_pairs", [])]
            seen = set()
            for pr in self.inverse_pairs:
                need(len(pr) == 2 and pr[0] != pr[1], f"inverse pair {pr}: not a pair of two symbols")
                x, xi = pr
                need(x in series_of, f"inverse pair ({x}, {xi}): {x} is not a series coefficient of the chart")
                need(xi in self.gen and xi not in CONSTANTS, f"inverse pair ({x}, {xi}): {xi} is a constant or unknown")
                need(x not in seen and xi not in seen, f"inverse pair ({x}, {xi}): a symbol in two pairs")
                seen |= {x, xi}
                if xi in series_of:
                    sname, sspec = series_of[xi]
                    need(sspec.get("tail") == "exact" and sspec["coeffs"] == [xi],
                         f"inverse pair ({x}, {xi}): {xi} is not fresh (a coefficient of series {sname})")
            for x, xi in self.inverse_pairs:
                need(xi not in {a for a, _ in self.inverse_pairs},
                     f"inverse pair ({x}, {xi}): {xi} is itself inverted")
            self.inverse_symbols = {b for _, b in self.inverse_pairs}
            self.chart_symbols |= {x for pr in self.inverse_pairs for x in pr}
            if self.inverse_pairs:
                Ser.norm = self.laurent_normalize
        if "coefficient_derivation" in chart:
            cd = chart["coefficient_derivation"]
            images = {k: self.poly(v) for k, v in cd.items()}

            dconst = set(CONSTANTS)
            need(not (set(cd) & dconst), "coefficient derivation of a constant (constants have D = 0)")
            # each image is the next jet symbol (x_k -> x_{k+1}, fresh: no constant, no inverse symbol, the image
            # of one key only), or -xi^2 * D(x) for an inverse pair (x, xi) (addendum, item 3)
            inv_of = {b: a for a, b in self.inverse_pairs}
            used = set()
            for k, txt in cd.items():
                need(k in self.gen, f"coefficient derivation: {k} is not a ring variable")
                if k in inv_of:
                    x = inv_of[k]
                    need(x in images and images[k] == -self.gen[k] ** 2 * images[x],
                         f"coefficient derivation: D({k}) must be -{k}^2*D({x}) for the inverse pair ({x}, {k})")
                    continue
                m = re.fullmatch(r"([A-Za-z_]*[A-Za-z_])(\d+)", k)
                need(m is not None, f"coefficient derivation: {k} is not a jet symbol <name><index>")
                nxt = f"{m.group(1)}{int(m.group(2)) + 1}"
                need(txt.strip() == nxt and nxt in self.gen and images[k] == self.gen[nxt],
                     f"coefficient derivation: D({k}) = {txt} is not the next jet symbol {nxt}")
                need(nxt not in CONSTANTS and nxt not in self.inverse_symbols and nxt not in used,
                     f"coefficient derivation: image {nxt} is a constant, an inverse symbol or used twice")
                need(nxt not in series_of, f"coefficient derivation: image {nxt} is a series coefficient (not fresh)")
                used.add(nxt)
            self.chart_symbols |= set(cd)

            def cder(x):
                for v, e in zip(self.vars, x.degrees()):
                    need(e <= 0 or v in images or v in dconst,
                         f"coefficient derivation: no image for {v} (and it is not a constant)")
                out = self.ctx.constant(0)
                for k, img in images.items():
                    out = out + x.derivative(k) * img
                return out
            Ser.cder = cder
        else:
            Ser.cder = None

        def look(n):
            if n in env:
                return env[n]
            if n in self.canon:
                need(n in self.allowed_canon, f"{n} not allowed in a chart definition")
                return self.eval_canon(n)
            if n in self.const_names:
                return Ser.scalar(self.const_value(n))
            need(n in self.gen, f"unknown name {n}")
            return Ser.scalar(self.gen[n])

        def D(x):
            if not isinstance(x, Ser):
                return Ser(0, [], INF)
            return x.D()

        self._pow = {}
        self.env = env
        self.allowed_canon = set()
        Ser.Dp = Expr(chart["D_uniformizer"], look, D).run()
        need(isinstance(Ser.Dp, Ser), "D(p) must be a series")
        self.say(f"chart: uniformizer {p}, D({p}) = series of valuation {Ser.Dp.v}, precision {Ser.Dp.pr}")
        self.allowed_canon = set(chart.get("canonical_in_definitions", []))
        need(self.allowed_canon <= {"A"}, "canonical_in_definitions: only A is allowed")
        for name, text in chart["define"]:
            need(name not in env, f"redefinition of {name}")
            need(name not in reserved and name not in self.gen and name != p,
                 f"define {name}: a constant, canonical name, ring variable or the uniformizer")
            val = Expr(text, look, D).run()
            if not isinstance(val, Ser):
                val = Ser.scalar(val if not isinstance(val, fmpq) else self.ctx.constant(val))
            env[name] = val
        self.look, self.Dfun = look, D
        # coordinates whose derivation the chart gives outright (addendum, item 2): the uniformizer's coordinate
        # (defined from the uniformizer, numbers and constants only), and every y with D(y) in a definition.  For
        # these D(y) - D_y must be a field check, not a residual.
        # at least t, c, d, u: in the lemma's charts (clauses C and R) t is a function of the uniformizer, and u, v, e
        # are defined from D(c), D(d), D(u); the scan below adds any other coordinate y with D(y) in a definition
        self.given_D = {"t", "c", "d", "u"} | (set(COORDS) & {p})
        for name, text in chart["define"]:
            toks = tokenize(text)
            ids = {v for k, v in toks if k == "id"}
            if name in COORDS and ids <= {p} | set(CONSTANTS):
                self.given_D.add(name)
            for i in range(len(toks) - 3):
                if toks[i] == ("id", "D") and toks[i + 1] == ("op", "(") and toks[i + 3] == ("op", ")") \
                        and toks[i + 2][0] == "id" and toks[i + 2][1] in COORDS:
                    self.given_D.add(toks[i + 2][1])
        self.say(f"chart gives D(y) outright for y in {sorted(self.given_D)}: these must be field checks")

    def eval_canon(self, name):
        one = Ser.scalar(self.ctx.constant(1))

        def value_of(v):
            need(v in self.env, f"chart gives no value to {v} (needed by {name})")
            return self.env[v]
        return self.evaluate(name, value_of, one)

    def chart_static(self, chart):
        """Static clause S: polynomial substitution, weights, leading forms."""
        self.setup_constants(chart)
        self.inverse_pairs = [tuple(x) for x in chart.get("inverse_pairs", [])]
        seen = set()
        for pr in self.inverse_pairs:
            # a pair joins a coordinate y to a fresh symbol yi (no coordinate, no constant, in no other pair)
            need(len(pr) == 2 and pr[0] in COORDS and pr[1] in self.gen and pr[1] not in set(COORDS) | set(CONSTANTS)
                 and not ({pr[0], pr[1]} & seen), f"inverse pair {pr}: not a coordinate and a fresh symbol")
            seen |= set(pr)
        self._pow = {}
        self.subs = {}
        one = self.ctx.constant(1)

        def value_of(v):
            need(v in self.subs, f"substitution: canonical value needs {v}, not yet substituted (order matters)")
            return self.subs[v]

        def env(n):
            # a canonical name (e.g. A) in a substitution: evaluated at the substitution made so far
            if n in self.canon:
                return self.laurent_normalize(self.evaluate(n, value_of, one))
            if n in self.const_names:
                return self.const_value(n)
            need(n in self.gen, f"substitution: unknown name {n}")
            return self.gen[n]
        for k, v in chart["substitution"].items():
            x = Expr(v, env).run()
            self.subs[k] = x if not isinstance(x, fmpq) else self.ctx.constant(x)
        self._pow = {}
        self.static_invertible()

    def static_invertible(self):
        """the substitution must be a change of coordinates (review verdict 2, item 5): every coordinate is
        substituted; for each inverse pair (y, yi) both are substituted and their images multiply to 1; the images of
        the seven coordinates involve exactly seven non-constant ring variables (inverse-pair symbols counted with
        their partner), and the Jacobian determinant in them (with d(yi)/dy = -yi^2) is a nonzero number."""
        pairs = [tuple(x) for x in self.inverse_pairs]
        for y in COORDS:
            need(y in self.subs, f"substitution: coordinate {y} not substituted")
        for a, b in pairs:
            need(a in self.subs and b in self.subs, f"substitution: inverse pair ({a}, {b}) not substituted")
            need(self.laurent_normalize(self.subs[a] * self.subs[b]) == 1,
                 f"substitution: the images of {a} and {b} are not inverse")
        need(set(self.subs) <= set(COORDS) | {b for a, b in pairs if a in COORDS},
             "substitution: unknown coordinate")
        partner = {b: a for a, b in pairs}
        imgs = [self.subs[y] for y in COORDS]
        new = sorted({v for f in imgs for v, e in zip(self.vars, f.degrees()) if e > 0} - set(CONSTANTS) - set(partner))
        need(len(new) == 7, f"substitution: the coordinates are expressed in {len(new)} variables {new}, not 7")

        def tder(f, v):
            g = f.derivative(v)
            for a, b in pairs:
                if a == v and f.degrees()[self.vars.index(b)] > 0:
                    g = g - f.derivative(b) * self.gen[b] ** 2
            return self.laurent_normalize(g)

        def det(m):
            if len(m) == 1:
                return m[0][0]
            r = max(range(len(m)), key=lambda i: sum(1 for x in m[i] if x == 0))
            tot = self.ctx.constant(0)
            for j, x in enumerate(m[r]):
                if x == 0:
                    continue
                minor = [row[:j] + row[j + 1:] for k, row in enumerate(m) if k != r]
                term = x * det(minor)
                tot = tot + term if (r + j) % 2 == 0 else tot - term
            return tot
        jac = self.laurent_normalize(det([[tder(f, v) for v in new] for f in imgs]))
        need(jac.is_constant() and jac != 0, f"substitution: Jacobian determinant {str(jac)[:80]} is not a nonzero number")
        self.say(f"substitution: a change of coordinates to {', '.join(new)} (Jacobian {jac})")

    def laurent_normalize(self, f):
        """Cancel x*xi for declared inverse pairs (x, xi): the Laurent normal form."""
        if not self.inverse_pairs:
            return f
        idx = [(self.vars.index(a), self.vars.index(b)) for a, b in self.inverse_pairs]
        out = {}
        for ex, co in f.to_dict().items():
            ex = list(ex)
            for i, j in idx:
                m = min(ex[i], ex[j])
                ex[i] -= m
                ex[j] -= m
            ex = tuple(ex)
            out[ex] = out.get(ex, 0) + co
        return self.ctx.from_dict({k: v for k, v in out.items() if v != 0})

    # -- residual equations
    def multiplier_name(self, n):
        if n in self.canon:
            return False
        if n in CONSTANTS or n in self.gen:
            return True
        return self.cert["chart"]["kind"] != "static" and n in self.env

    def residuals(self):
        eqs = {}
        mode = self.cert["chart"]["kind"]
        self.field_residuals = set()
        for item in self.cert["residuals"]:
            name, text = item["name"], item["expr"]
            need(name not in eqs and not any(k.startswith(name + "[") for k in eqs), f"residual name {name} repeated")
            fields = Shape(text, self.multiplier_name).run()
            if mode == "static":
                one = self.ctx.constant(1)

                def value_of(v):
                    need(v in self.subs, f"no substitution for {v}")
                    return self.subs[v]
                val = self.laurent_normalize(self.evaluate_text(text, value_of, one))
                if "weights" in item:
                    w = {k: fmpq(Fraction(x).numerator, Fraction(x).denominator) for k, x in item["weights"].items()}
                    top, form = self.top_form(val, w)
                    need(top == fmpq(Fraction(item["top_weight"]).numerator, Fraction(item["top_weight"]).denominator),
                         f"{name}: top weight {top} != {item['top_weight']}")
                    eqs[name] = form
                    self.say(f"{name}: {len(val)} terms, weighted leading form of weight {top}: {len(form)} terms")
                else:
                    eqs[name] = val
            else:
                t0 = time.time()
                s = Expr(text, self.look_res, self.Dfun).run()
                need(isinstance(s, Ser), f"{name} is not a series")
                lo, hi = item["orders"]
                if mode == "congruence":
                    # lemma R(iii): the residual must lie in A[T^-1] (no inverse symbols in ANY coefficient, exact
                    # series), and only its lowest coefficient is an equation of the residue field
                    need(s.pr >= INF, f"{name}: congruence residuals must be exact series")
                    need(lo == hi, f"{name}: clause R(iii) allows only the lowest coefficient")
                    iv = [self.vars.index(x) for x in getattr(self, "inverse_symbols", set())]
                    for x in s.c:
                        ds = x.degrees()
                        need(all(ds[i] <= 0 for i in iv),
                             f"{name}: a coefficient contains an inverse symbol (not in A[T^-1]; multiply first)")
                need(hi < s.pr, f"{name}: order {hi} requested, precision only {s.pr} (exclusive)")
                need(lo <= s.v or all(s.coeff(e) == 0 for e in range(lo, s.v)), "internal")
                for e in range(min(s.v, lo), lo):
                    need(s.coeff(e) == 0, f"{name}: nonzero coefficient at p^{e} below the declared range")
                for e in range(lo, hi + 1):
                    eqs[f"{name}[{e}]"] = s.coeff(e)
                # coverage (addendum, item 1): D(y) - D_y counts only with a nonzero multiplier and a declared range
                # that reaches the valuation: the lowest nonzero coefficient is a declared one (declared orders below
                # it are zero equations, harmless; a range wholly below it, or a zero residual, does not count)
                # and the term m_y (D(y) - D_y) itself has a nonzero coefficient at a declared order (so that
                # R0_Xi + p^50*(D(e) - D_e) does not cover e)
                for y in sorted(fields):
                    m = self.field_multiplier(text, y)
                    nz = bool(m.c) if isinstance(m, Ser) else m != 0
                    ty = self.field_multiplier(text, y, keep=True) if nz else None
                    reach = isinstance(ty, Ser) and any(e < ty.pr and ty.coeff(e) != 0 for e in range(lo, hi + 1))
                    if nz and reach and s.c and lo <= s.v <= hi and s.coeff(s.v) != 0:
                        self.field_residuals.add(y)
                    else:
                        self.say(f"{name}: D({y}) - D_{y} not counted for coverage (zero multiplier, or the range "
                                 f"does not reach the valuation)")
                self.say(f"{name}: valuation >= {s.v}, precision {s.pr}; coefficients p^{lo}..p^{hi} "
                         f"({time.time()-t0:.1f} s)")
        return eqs

    def field_multiplier(self, text, y, keep=False):
        """the multiplier m_y of D(y) - D_y in sum_i m_i B_i: the residual with D(y) - D_y replaced by 1 and every
        other basic residual by 0 (the Shape whitelist makes the residual linear in the basic residuals); with keep,
        the term m_y (D(y) - D_y) itself"""
        out = []
        for tok in field_tokens(tokenize(text)):
            if tok[0] == "res" or (tok[0] == "id" and tok[1] in ROWS):
                one = f"D({y}) - D_{y}" if keep else "1"
                out += ["(", one if tok == ("res", y) else "0", ")"]
            else:
                out.append(str(tok[1]))
        return Expr(" ".join(out), self.look_res, self.Dfun).run()

    def look_res(self, n):
        if n in self.canon:
            return self.eval_canon(n)
        return self.look(n)

    def evaluate_text(self, text, value_of, one):
        """A residual expression of the static clause: canonical names combined with + - * and polynomials."""
        def env(n):
            if n in self.canon:
                return self.evaluate(n, value_of, one)
            if n in self.const_names:
                return self.const_value(n)
            need(n in self.gen, f"unknown name {n}")
            return self.gen[n]
        x = Expr(text, env).run()
        return x if not isinstance(x, fmpq) else self.ctx.constant(x)

    def top_form(self, f, w):
        best, terms = None, []
        for ex, co in f.to_dict().items():
            wt = sum((w.get(v, fmpq(0)) * e for v, e in zip(self.vars, ex)), fmpq(0))
            if best is None or wt > best:
                best, terms = wt, [(ex, co)]
            elif wt == best:
                terms.append((ex, co))
        return best, self.ctx.from_dict(dict(terms))

    # -- the steps
    def run_steps(self, steps, eqs, nonzero, label):
        eqs = dict(eqs)
        nonzero = dict(nonzero)
        for st in steps:
            op = st["op"]
            if op == "expect":
                got = eqs[st["eq"]]
                want = self.poly(st["value"])
                need(got == want, f"[{label}] expect {st['eq']}: got {got}")
                self.stats["expectations"] += 1
            elif op == "expect_zero":
                for n in st["eqs"]:
                    need(eqs[n] == 0, f"[{label}] {n} is not zero: {eqs[n]}")
                    self.stats["expectations"] += 1
            elif op == "drop_zero":
                for n in [n for n, f in eqs.items() if f == 0]:
                    del eqs[n]
            elif op == "keep":
                keep = set(st["eqs"])
                need(keep <= set(eqs), f"[{label}] keep: unknown equations {keep - set(eqs)}")
                eqs = {n: f for n, f in eqs.items() if n in keep}
            elif op == "pivot":
                # eq = c*m*x + rest, c a nonzero rational, m a monomial in unit variables (default 1);
                # every f of degree d in x becomes m^d f(x = -rest/(c m)) = sum_i f_i (-rest/c)^i m^(d-i)
                units = self.units(nonzero)
                f = eqs.pop(st["eq"])
                x = st["var"]
                i = self.vars.index(x)
                need(x not in {v for _, v in nonzero.values()}, f"[{label}] pivot on {x}, an inverse symbol in use")
                need(f.degrees()[i] == 1, f"[{label}] pivot {st['eq']} not linear in {x}")
                m = self.poly(st.get("unit", "1"))
                need(len(m) == 1 and m.leading_coefficient() == 1, f"[{label}] pivot unit {m} is not a monomial")
                for v, e in zip(self.vars, m.degrees()):
                    need(e == 0 or v in units, f"[{label}] pivot unit contains {v}, not a declared unit")
                # a hypothesis h keeps its inverse symbol i_h; at the point the transformed h is m^d h, so h i_h - 1
                # stays valid only if m = 1 or no hypothesis contains x (X93 REVIEW, "For other lanes", item 1)
                need(m == 1 or all(h.degrees()[i] <= 0 for h, _ in nonzero.values()),
                     f"[{label}] pivot {st['eq']} on {x} with unit {m} != 1 would change a hypothesis containing {x}")
                slope = f.derivative(x)
                q, r = divmod(slope, m)
                need(r == 0 and q.is_constant() and q != 0,
                     f"[{label}] pivot {st['eq']}: coefficient of {x} is not a nonzero number times {m}: {slope}")
                c = q.leading_coefficient()
                rest = f - slope * self.gen[x]
                roc = rest * (fmpq(1) / c)
                strip = st.get("strip_units", False)
                new = {}
                for n, h in eqs.items():
                    g = self.transform(h, i, roc, m)
                    if strip:
                        g = self.strip(g, units)
                    new[n] = g
                eqs = new
                nonzero = {n: (self.transform(h, i, roc, m), iv) for n, (h, iv) in nonzero.items()}
                self.stats["pivots"] += 1
            elif op == "define":
                x = st["var"]
                i = self.vars.index(x)
                need(x not in {v for _, v in nonzero.values()}, f"[{label}] define: {x} is an inverse symbol in use")
                need(f"def:{x}" not in eqs, f"[{label}] define: def:{x} exists")
                need(all(h.degrees()[i] <= 0 for h in eqs.values()) and
                     all(h.degrees()[i] <= 0 for h, _ in nonzero.values()), f"[{label}] define: {x} is not fresh")
                m = self.ctx.constant(1)
                if "unit" in st:
                    need(st["unit"] in self.units(nonzero), f"[{label}] define: {st['unit']} is not a unit")
                    m = self.gen[st["unit"]]
                eqs[f"def:{x}"] = m * self.gen[x] - self.poly(st["expr"])
            elif op == "nonzero_divisor":
                h, _ = nonzero[st["from"]]
                g = self.poly(st["poly"])
                q, r = divmod(h, g)
                need(r == 0, f"[{label}] {st['poly']} does not divide the nonzero {h}")
                iv = st["inverse"]
                need(st["poly"] not in nonzero, f"[{label}] {st['poly']} is already a hypothesis")
                self.inverse_ok(st["poly"], iv, eqs, [f for f, _ in nonzero.values()] + [g],
                                {v for _, v in nonzero.values()}, label, g)
                nonzero[st["poly"]] = (g, iv)
            elif op == "normalize":
                # dilation: all equations and nonzero polynomials weighted homogeneous, var a unit of nonzero weight
                x = st["var"]
                w = {k: fmpq(Fraction(v).numerator, Fraction(v).denominator) for k, v in st["weights"].items()}
                need(w.get(x, 0) != 0, f"[{label}] normalize: {x} has weight 0")
                need(x in self.units(nonzero), f"[{label}] normalize: {x} is not a declared unit")
                need(x not in {v for _, v in nonzero.values()}, f"[{label}] normalize: {x} is an inverse symbol")
                for n, h in list(eqs.items()) + [(k, v[0]) for k, v in nonzero.items()]:
                    self.homogeneous(h, w, f"[{label}] {n}")
                self.inverse_weights(eqs, nonzero, w, label)
                one = self.ctx.constant(1)
                eqs = {n: self.substitute(h, x, one) for n, h in eqs.items()}
                nz = {}
                for k, (h, iv) in nonzero.items():
                    if k == x:
                        continue
                    h1 = self.substitute(h, x, one)
                    if h1.is_constant():
                        need(h1 != 0, f"[{label}] normalize makes the nonzero {k} zero")
                        continue
                    nz[k] = (h1, iv)
                nonzero = nz
                self.stats["splits"] += 1
            elif op == "lincomb":
                acc = self.ctx.constant(0)
                for n, co in st["terms"]:
                    acc = acc + eqs[n] * self.poly(co)
                eqs[st["name"]] = acc
                if "expect" in st:
                    need(acc == self.poly(st["expect"]), f"[{label}] lincomb {st['name']}: got {acc}")
                    self.stats["expectations"] += 1
            elif op == "divide" and "by_nonzero" in st:
                # divide by a product of hypothesis polynomials (h != 0 at every point of the branch), exactness checked
                f = eqs[st["eq"]]
                m = self.ctx.constant(1)
                for key, e in st["by_nonzero"]:
                    need(key in nonzero, f"[{label}] divide by {key}, which is not a hypothesis of this branch")
                    need(isinstance(e, int) and e > 0, f"[{label}] divide: bad power {e}")
                    m = m * nonzero[key][0] ** e
                q, r = divmod(f, m)
                need(r == 0, f"[{label}] divide {st['eq']} by hypotheses {st['by_nonzero']}: not exact")
                eqs[st["eq"]] = q
            elif op == "divide":
                f = eqs[st["eq"]]
                m = self.poly(st["by"])
                for v, e in zip(self.vars, m.degrees()):
                    if e:
                        need(v in nonzero, f"[{label}] divide by {v}, which is not declared nonzero")
                need(len(m) == 1, f"[{label}] divide: {st['by']} is not a monomial")
                q, r = divmod(f, m)
                need(r == 0, f"[{label}] divide {st['eq']} by {st['by']}: not exact")
                eqs[st["eq"]] = q
            elif op == "split":
                self.stats["splits"] += 1
                self.split(st, eqs, nonzero, label)
                return
            elif op == "open":
                self.stats["open_branches"] = self.stats.get("open_branches", 0) + 1
                self.say(f"[{label}] OPEN: branch not closed ({len(eqs)} equations)")
                for n, f in sorted(eqs.items()):
                    used = [v for v, e in zip(self.vars, f.degrees()) if e > 0]
                    fp = hashlib.sha256(str(f).encode()).hexdigest()[:16]
                    self.say(f"    {n}: {len(f)} terms in {','.join(used)}; sha256(str) {fp}")
                if "scope" in st:
                    self.say(f"    scope (generator's note, not checked): {st['scope']}")
                return
            elif op in ("unit", "identity"):
                self.unit(st, eqs, nonzero, label)
                return
            elif op == "resultant":
                a, b = eqs[st["a"]], eqs[st["b"]]
                r = a.resultant(b, st["var"])
                self.stats["recomputations"] += 1
                if "degree" in st:
                    d = r.degrees()[self.vars.index(st["in"])]
                    need(d == st["degree"], f"[{label}] resultant degree {d} != {st['degree']}")
                eqs[st["name"]] = r
            elif op == "gcd":
                # gcd of polynomials in ONE variable lies in the ideal (Bezout in a PID)
                g = None
                used = set()
                for n in st["eqs"]:
                    f = eqs[n]
                    used |= {i for i, e in enumerate(f.degrees()) if e > 0}
                    need(len(used) <= 1, f"[{label}] gcd: {n} is not univariate in the common variable")
                    g = f if g is None else g.gcd(f)
                need(g is not None, f"[{label}] gcd of nothing")
                self.stats["recomputations"] += 1
                eqs[st["name"]] = g
            elif op == "reduce":
                # replace each listed f by r with f - r divisible by the generator h (so (f,h) = (r,h))
                h = eqs[st["mod"]]
                for n, rtxt in st["remainders"].items():
                    r = self.poly(rtxt)
                    q, rem = divmod(eqs[n] - r, h)
                    need(rem == 0, f"[{label}] reduce {n} mod {st['mod']}: not divisible")
                    eqs[n] = r
            else:
                raise CheckError(f"[{label}] unknown op {op}")
        raise CheckError(f"[{label}] branch ends without a closing step (unit or split)")

    def inverse_ok(self, key, iv, eqs, hyp_polys, in_use, label, h=None):
        """a new hypothesis key != 0 with inverse symbol iv: iv must be a ring variable, distinct from every inverse
        symbol in use, and fresh (in no equation and no hypothesis polynomial), or else the chart's own Laurent
        inverse of the variable key (an inverse pair (key, iv))"""
        need(h is not None and self.laurent_normalize(h) != 0, f"[{label}] hypothesis {key} != 0 with {key} = 0")
        need(iv in self.gen, f"[{label}] inverse symbol {iv} of {key} is not a ring variable")
        need(iv not in in_use, f"[{label}] inverse symbol {iv} of {key} is already the inverse of another hypothesis")
        if (key, iv) in {tuple(x) for x in getattr(self, "inverse_pairs", []) or []}:
            return
        need(iv not in CONSTANTS and iv not in getattr(self, "chart_symbols", set()),
             f"[{label}] inverse symbol {iv} of {key} is a constant or a chart symbol")
        j = self.vars.index(iv)
        need(all(f.degrees()[j] <= 0 for f in eqs.values()) and all(h.degrees()[j] <= 0 for h in hyp_polys),
             f"[{label}] inverse symbol {iv} of {key} is not fresh (it occurs in an equation or a hypothesis)")

    def assumptions(self):
        """the statement's hypotheses, printed with every PASS (addendum, item 4)"""
        nz = ", ".join(self.cert.get("nonzero", {})) or "none"
        pairs = ", ".join(f"{a}*{b} = 1" for a, b in getattr(self, "inverse_pairs", [])) or "none"
        fixed = ", ".join(f"{k} = {v}" for k, v in self.fixed_consts.items()) or "none"
        out = f"[assuming nonzero: {nz}; chart inverse pairs: {pairs}; fixed constants: {fixed}"
        if self.cert["chart"]["kind"] != "static":
            out += f"; numeric series coefficients: {', '.join(getattr(self, 'normalizations', [])) or 'none'}"
        return out + "]"

    def units(self, nonzero):
        return {n for n, (h, iv) in nonzero.items() if n in self.gen and h == self.gen[n]}

    def transform(self, f, i, roc, m):
        """m^d f(x_i = -roc/m), d = deg_i f, by Horner in x_i (roc = rest/c)."""
        d = f.degrees()[i]
        if d <= 0:
            return f
        groups = {}
        for ex, c in f.to_dict().items():
            ex = list(ex)
            k = ex[i]
            ex[i] = 0
            groups.setdefault(k, {})[tuple(ex)] = c
        neg = -roc
        out = self.ctx.constant(0)
        for k in range(d, -1, -1):
            out = out * neg
            if k in groups:
                out = out + self.ctx.from_dict(groups[k]) * m ** (d - k)
        return out

    def strip(self, f, units):
        """divide f by the largest monomial in unit variables dividing it"""
        if f == 0:
            return f
        ds = f.degrees()
        idx = [i for i, n in enumerate(self.vars) if n in units and ds[i] > 0]
        if not idx:
            return f
        mono = f.monoms()
        ex = [0] * len(self.vars)
        for i in idx:
            ex[i] = min(e[i] for e in mono)
        if not any(ex):
            return f
        q, r = divmod(f, self.ctx.from_dict({tuple(ex): 1}))
        need(r == 0, "strip: internal")
        return q

    def substitute(self, h, x, val):
        i = self.vars.index(x)
        if h.degrees()[i] == 0:
            return h
        args = [val if j == i else g for j, g in enumerate(self.ctx.gens())]
        return h.compose(*args)

    def split(self, st, eqs, nonzero, label):
        kind = st["kind"]
        if kind == "zero_nonzero":
            f = self.poly(st["poly"])
            iv = st["inverse"]
            need(st["poly"] not in nonzero, f"[{label}] split on {st['poly']}, which is already a hypothesis")
            self.inverse_ok(st["poly"], iv, eqs, [h for h, _ in nonzero.values()] + [f],
                            {v for _, v in nonzero.values()}, label, f)
            e0 = dict(eqs)
            e0[f"[{st['poly']}=0]"] = f
            self.run_steps(st["zero"], e0, nonzero, f"{label}/{st['poly']}=0")
            n1 = dict(nonzero)
            n1[st["poly"]] = (f, iv)
            self.run_steps(st["nonzero"], eqs, n1, f"{label}/{st['poly']}!=0")
        elif kind in ("dilation", "normalize"):
            x = st["var"]
            w = {k: fmpq(Fraction(v).numerator, Fraction(v).denominator) for k, v in st["weights"].items()}
            need(w.get(x, 0) != 0, f"[{label}] dilation variable {x} has weight 0")
            need(x not in {v for _, v in nonzero.values()}, f"[{label}] dilation on {x}, an inverse symbol")
            for n, h in list(eqs.items()) + [(k, v[0]) for k, v in nonzero.items()]:
                self.homogeneous(h, w, f"[{label}] {n}")
            self.inverse_weights(eqs, nonzero, w, label)
            if kind == "dilation":
                e0 = {n: self.substitute(h, x, self.ctx.constant(0)) for n, h in eqs.items()}
                z0 = {k: (self.substitute(h, x, self.ctx.constant(0)), iv) for k, (h, iv) in nonzero.items()}
                self.run_steps(st["zero"], e0, z0, f"{label}/{x}=0")
            else:
                need(x in nonzero and nonzero[x][0] == self.gen[x], f"[{label}] normalize: {x} not declared nonzero")
            e1 = {n: self.substitute(h, x, self.ctx.constant(1)) for n, h in eqs.items()}
            z1 = {k: (self.substitute(h, x, self.ctx.constant(1)), iv) for k, (h, iv) in nonzero.items()}
            z1 = {k: v for k, v in z1.items() if not v[0].is_constant()}
            for k, (h, iv) in nonzero.items():
                if self.substitute(h, x, self.ctx.constant(1)).is_constant():
                    need(self.substitute(h, x, self.ctx.constant(1)) != 0, f"[{label}] {k} becomes 0")
            self.run_steps(st["one"], e1, z1, f"{label}/{x}=1")
        elif kind == "factors":
            f = eqs[st["eq"]]
            facs = [(self.poly(h), m) for h, m in st["factors"]]
            prod = self.ctx.constant(1)
            for h, m in facs:
                prod = prod * h ** m
            need(not prod.is_constant(), "")
            q, r = divmod(f, prod)
            need(r == 0 and q.is_constant() and q != 0, f"[{label}] {st['eq']} is not a multiple of the product")
            need(len(st["branches"]) == len(facs), f"[{label}] one branch per factor")
            for (h, m), (htxt, _), br in zip(facs, st["factors"], st["branches"]):
                e0 = dict(eqs)
                e0[f"[{htxt}=0]"] = h
                self.run_steps(br, e0, nonzero, f"{label}/{htxt}=0")
        else:
            raise CheckError(f"[{label}] unknown split kind {kind}")

    def inverse_weights(self, eqs, nonzero, w, label):
        """a dilation rescales an inverse symbol by the inverse of its hypothesis: where the symbol occurs in an
        equation, its weight must be minus the weight of the hypothesis polynomial"""
        for k, (h, iv) in nonzero.items():
            j = self.vars.index(iv)
            if any(f.degrees()[j] > 0 for f in eqs.values()):
                wh = {sum((w.get(v, fmpq(0)) * e for v, e in zip(self.vars, ex)), fmpq(0)) for ex in h.monoms()}
                need(len(wh) == 1 and w.get(iv, fmpq(0)) == -wh.pop(),
                     f"[{label}] dilation: inverse symbol {iv} occurs in an equation with a weight other than -wt({k})")

    def homogeneous(self, h, w, where):
        wts = set()
        for ex, co in h.to_dict().items():
            wts.add(sum((w.get(v, fmpq(0)) * e for v, e in zip(self.vars, ex)), fmpq(0)))
        need(len(wts) <= 1, f"{where} is not weighted homogeneous: weights {sorted(wts)[:5]}")

    def unit(self, st, eqs, nonzero, label):
        cof = st["cofactors"]
        if isinstance(cof, str):
            cpath = self.base / cof
            data = json.loads(cpath.read_text())
            need("sha256" not in st or sha256(cpath) == st["sha256"], f"[{label}] cofactor file sha256")
            cof = data[st.get("key", label)]
        gens = dict(eqs)
        for k, (h, iv) in nonzero.items():
            gens[f"nonzero:{k}"] = h * self.gen[iv] - 1
        acc = self.ctx.constant(0)
        nterms = 0
        for n, txt in cof.items():
            need(n in gens, f"[{label}] cofactor for an unknown generator {n}")
            c = self.poly(txt)
            nterms += len(c)
            acc = acc + c * gens[n]
        target = self.poly(st["target"]) if st["op"] == "identity" else self.ctx.constant(1)
        if self.cert["chart"]["kind"] == "static":
            acc = self.laurent_normalize(acc)
            target = self.laurent_normalize(target)
        need(acc == target, f"[{label}] sum of cofactors * generators != target ({len(acc - target)} terms differ)")
        self.stats["identities"] += 1
        self.stats["identity_terms"] += nterms
        self.stats["branches"] += 1
        what = "1" if st["op"] == "unit" else st["target"]
        self.say(f"[{label}] {what} = sum(cofactor * generator) over {len(cof)} generators: OK ({nterms} cofactor terms)")
        if "conclusion" in st:
            self.say(f"[{label}] conclusion (hand): {st['conclusion']}")

    def run(self):
        t0 = time.time()
        print(f"CERTIFICATE {self.path.name}: {self.cert['id']}  node {self.cert['node']}", flush=True)
        self.load_inputs()
        self.make_ring()
        chart = self.cert["chart"]
        if chart["kind"] == "static":
            self.chart_static(chart)
        elif chart["kind"] in ("laurent", "congruence"):
            self.chart_laurent(chart)
        else:
            raise CheckError("unknown chart kind")
        checked = set()
        for chk in chart.get("field_check", []):
            toks = field_tokens(tokenize(chk))
            need(len(toks) == 1 and toks[0][0] == "res", f"field check {chk!r} is not of the form D(y) - D_y")
            checked.add(toks[0][1])
            s = Expr(chk, self.look_res, self.Dfun).run()
            need(isinstance(s, Ser), "field check is not a series")
            need(not s.c, f"field equation {chk} has a nonzero coefficient below precision {s.pr}: v={s.v}")
            self.say(f"field identity {chk}: " + ("exactly zero" if s.pr >= INF else f"zero through p^{s.pr - 1}"))
        eqs = self.residuals()
        if chart["kind"] in ("laurent", "congruence"):
            # every component of D enters: as an identity of the chart, or as a residual (review verdict 2, item 5)
            need(self.given_D <= checked, f"D(y) - D_y for y in {sorted(self.given_D - checked)} must be field checks "
                 f"(the chart gives D(y) outright)")
            missing = set(COORDS) - checked - self.field_residuals
            need(not missing, f"field components D_y for y in {sorted(missing)} are neither checked nor residuals")
        hyps = [(name, self.poly(name), iv) for name, iv in self.cert.get("nonzero", {}).items()]
        nonzero = {}
        for name, h, iv in hyps:
            self.inverse_ok(name, iv, eqs, [g for _, g, _ in hyps], {v for _, v in nonzero.values()}, "root", h)
            nonzero[name] = (h, iv)
        self.run_steps(self.cert["steps"], eqs, nonzero, "root")
        self.stats["seconds"] = round(time.time() - t0, 1)
        if self.stats.get("open_branches"):
            print(f"INCOMPLETE {self.cert['id']}: {json.dumps(self.stats)}", flush=True)
            raise CheckError(f"{self.stats['open_branches']} open branch(es)")
        print(f"PASS {self.cert['id']} {self.assumptions()}: {json.dumps(self.stats)}", flush=True)
        return self.stats


def main(argv):
    global MUTATE_ROW
    args = list(argv)
    if args and args[0] == "--mutate-row":
        MUTATE_ROW = args[1]
        args = args[2:]
    ok = True
    for a in args:
        try:
            Checker(a).run()
        except Exception as e:  # fail closed: any error is a FAIL
            print(f"FAIL {a}: {type(e).__name__}: {e}", flush=True)
            ok = False
    print("ALL PASS" if ok else "SOME FAILED", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
