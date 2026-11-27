"""msolve: a strict input format (writer and linter), a runner and an answer parser.

msolve 0.11 misreads many inputs SILENTLY (exit code 0 and a plausible answer, often a wrong `[1]`); the list is in
qslib/README.md ("msolve format pitfalls") and every item is pinned by a test in tests/test_msolve_live.py.
This module therefore works with a whitelist: one grammar that msolve is known to read correctly.

    file      :=  variables '\\n' characteristic '\\n' polynomial (',\\n' polynomial)* '\\n'
    variables :=  name (',' name)*              names [A-Za-z_][A-Za-z0-9_]*, distinct; all used ones declared
    polynomial:=  ['-'] term (('+' | '-') term)*    no two terms with the same monomial
    term      :=  integer ('*' name ['^' exponent])*  |  name ['^' exponent] ('*' name ['^' exponent])*
                  the coefficient FIRST; each variable at most once; exponent 1..32767; no parentheses
    characteristic p (prime < 2^31): integers with 0 < |c| < 2^31 and c != 0 mod p (the writer writes 1..p-1)
    characteristic 0: non-zero integers (a rational a/b is tolerated as the coefficient of a term)

Public functions:
    write_input(path, polys, char, variables=None, guards=(), target=None, ...)   writes a file in the strict format
    format_input(...)                 the same, returning the text
    extend_input(src, dst, equations=(), guards=(), target=None)   append equations to an existing strict file
    parse_input(text), lint_text(text), lint_file(path)            strict parser / linter (LintReport)
    parse_polynomial(text, variables)                              one polynomial -> {exponents: coefficient}
    run_msolve(path, mode='g2', timeout=..., threads=1, ...)       runs msolve; returns a Run with a parsed Answer,
                                                                   the input's sha256 and the binary (Run.summary())
    parse_answer(text, mode=None), read_answer(path, mode=None)    Answer: UNIT, BASIS, SOLUTIONS or NO_ANSWER
    Answer.parametrization(), galois_orbits(par, check=...)        msolve -P 1: x_i = -v_i(theta)/(c_i den(theta))
    vdim(leading_monomials, variables)                             dimension of the quotient from a leading ideal
    msolve_version(executable), display_path(path)                 '0.11.0' / '0.11.0+dev'; a path with ~ for $HOME
    default_executable(), admit(exe), build_identity(exe)          which msolve runs: by default this machine's master
                                                                   build, only with a pass of the master suite
                                                                   (registry msolve_passes.jsonl; BuildError if none)
    f4_profile(log, bin_seconds=1800)  the F4 profile of a -v 2 log: per segment of the checkpointing driver, totals
                                       of the current computation, the largest matrix (F4Profile.text())
    Weighted inputs (Kummer substitution, guard weights, line restrictions): qslib/weights.py; write_input's
    guard_weight writes guard rows g*zg^w - 1.
Command line:  python -m qslib.msolve lint FILE... | answer FILE [--mode g1|g2|solve] | run FILE --timeout S [...]
               | version [--msolve EXE] | which [--msolve EXE] | suite [--ref EXE] [--test EXE] [--record] ...
               | weights FILE --par P1[,P2..] | reweight IN OUT [--w v=k,..] [--guards g] | profile LOG [--bin S]

Evidence level of what msolve says: a `[1]` modulo one prime is a CLAIM (rules/COMMON.md); two primes are the minimum.
Only the standard library is needed for parsing, linting, running; polynomial objects (python-flint, sympy) are
converted by qslib.exact.
"""
from __future__ import annotations

import dataclasses
import functools
import hashlib
import os
import re
import resource
import select
import shutil
import signal
import subprocess
import sys
import time
from fractions import Fraction
from math import gcd

from . import exact

__all__ = ["UNIT", "BASIS", "SOLUTIONS", "NO_ANSWER", "Issue", "LintReport", "ParsedInput", "WrittenInput", "Answer",
           "Run", "NoAnswerError", "parse_input", "parse_polynomial", "lint_text", "lint_file", "format_input", "write_input",
           "extend_input", "run_msolve", "parse_answer", "read_answer", "vdim", "msolve_version", "display_path",
           "Parametrization", "Orbit", "galois_orbits", "BuildError", "default_executable", "admit", "build_identity",
           "suite_pass", "suite_passes", "master_candidates", "cpu_type", "cpu_model", "F4Segment", "F4Profile",
           "f4_profile"]

INT32_LIMIT = 2**31          # msolve: characteristic < 2^31; a first-written coefficient >= 2^31 is truncated
MAX_EXPONENT = 32767         # msolve stores exponents in 16 bits (x^65536 is read as x^0); we stay below 2^15
LOG_LIMIT = 50 * 2**20       # run_msolve writes at most this many bytes of msolve's messages to log_path
ERROR, WARNING = "error", "warning"

# ---------------------------------------------------------------------------------------------------------------------
# strict parser and linter
# ---------------------------------------------------------------------------------------------------------------------

_NAME = r"[A-Za-z_][A-Za-z_0-9]*"
_WS = r"[ \t\n]*"
_FACTOR = _NAME + r"(?:" + _WS + r"\^" + _WS + r"[0-9]+)?"
_TERM = re.compile(
    _WS + r"(?P<sign>[+-]?)" + _WS
    + r"(?:(?P<num>[0-9]+)(?:" + _WS + r"/" + _WS + r"(?P<den>[0-9]+))?(?P<m1>(?:" + _WS + r"\*" + _WS + _FACTOR + r")*)"
    + r"|(?P<m2>" + _FACTOR + r"(?:" + _WS + r"\*" + _WS + _FACTOR + r")*))" + _WS)
_NAME_RE = re.compile(_NAME + r"\Z")
_STRIP_WS = str.maketrans("", "", " \t\n")

#: what each issue code means (the linter's vocabulary; README "msolve format pitfalls" has the msolve behaviour)
CODES = {
    # errors: outside the whitelist grammar; msolve's reading is wrong or not known to be right
    "header": "the first two lines are not a variable list and a characteristic",
    "characteristic": "the characteristic is not 0 or a prime below 2^31",
    "no-polynomials": "the list of polynomials is empty (msolve: exit code 0, no output)",
    "empty-polynomial": "an empty entry between two commas",
    "syntax": "not a sum of terms of the strict grammar",
    "parenthesis": "parentheses (msolve does not expand products: `sat*(-12*x)-1` is read as `sat-1`)",
    "power-operator": "`**` instead of `^` (msolve reads `x**2` as `x`)",
    "coefficient-not-first": "a number that is not the first factor of its term (msolve ignores it: `z*16*x` = `z*x`)",
    "division": "a division other than a rational coefficient in characteristic 0",
    "double-sign": "two signs in a row (msolve inserts a constant term 1 at `+-`: `2*x+-3*y` is read as `2*x+1-3*y`)",
    "rational-in-char-p": "a fraction in characteristic p (msolve reads `2/3*x` as `2*x`)",
    "leading-plus": "a polynomial that starts with `+` (msolve segfaults)",
    "undeclared-variable": "a variable that is not on the first line (msolve drops it: often a wrong `[1]`)",
    "repeated-variable": "a variable twice in one term (msolve reads `x*x` and `x^2*x` as `x`)",
    "like-terms": "two terms with the same monomial (msolve keeps one of them)",
    "zero-coefficient": "a zero coefficient (msolve reads `0*x` as `x`, or gives no output)",
    "zero-mod-p": "a coefficient divisible by p (msolve: exit code 1, no output)",
    "coefficient-ge-2^31": "|coefficient| >= 2^31 in characteristic p (truncated to 32 bits when written first in its "
                           "polynomial; saturated from 2^63 on anywhere)",
    "exponent": "an exponent that is 0 or above 32767 (msolve stores 16 bits)",
    # warnings: inside what msolve 0.11 reads correctly (tested), but not what the writer produces
    "unreduced-coefficient": "|coefficient| >= p in characteristic p (read correctly below 2^31)",
    "unused-variable": "a declared variable that occurs in no polynomial (changes the dimension, not a `[1]`)",
    "duplicate-polynomial": "the same polynomial twice",
    "constant-polynomial": "a non-zero constant among the generators (the ideal is the unit ideal trivially)",
    "layout": "not one polynomial per line (several on a line, one over several lines, trailing comma, CR LF, "
              "missing final newline)",
}
_LEVEL = {c: (WARNING if c in ("unreduced-coefficient", "unused-variable", "duplicate-polynomial",
                               "constant-polynomial", "layout") else ERROR) for c in CODES}


@dataclasses.dataclass(frozen=True)
class Issue:
    """One finding of the linter: level ('error' or 'warning'), code (a key of CODES), the 1-based number of the
    polynomial (None for the file as a whole) and a message with the offending text."""
    level: str
    code: str
    poly: int | None
    message: str


@dataclasses.dataclass
class LintReport:
    """Result of linting one msolve input.  `ok` is True when there is no error (warnings allowed).
    `counts` maps each code to the number of occurrences; `issues` keeps the first few of each code."""
    path: str | None = None
    variables: tuple = ()
    char: int | None = None
    n_polys: int = 0
    counts: dict = dataclasses.field(default_factory=dict)
    issues: list = dataclasses.field(default_factory=list)
    KEEP = 3        # examples kept per code

    def add(self, code, poly, message):
        """Record one finding (code: a key of CODES; poly: 1-based polynomial number or None)."""
        n = self.counts.get(code, 0)
        self.counts[code] = n + 1
        if n < self.KEEP:
            self.issues.append(Issue(_LEVEL[code], code, poly, message))

    @property
    def errors(self) -> dict:
        """{code: count} of the errors."""
        return {c: n for c, n in self.counts.items() if _LEVEL[c] == ERROR}

    @property
    def warnings(self) -> dict:
        """{code: count} of the warnings."""
        return {c: n for c, n in self.counts.items() if _LEVEL[c] == WARNING}

    @property
    def ok(self) -> bool:
        """True if the input is inside the strict format or one of its tolerated variants (no error)."""
        return not self.errors

    def summary(self) -> str:
        """One line: OK / WARN / ERROR with the codes and counts."""
        parts = ["%s x%d" % (c, n) for c, n in sorted(self.counts.items(), key=lambda cn: (_LEVEL[cn[0]] != ERROR, cn[0]))]
        state = "ERROR" if self.errors else ("WARN" if self.counts else "OK")
        return "%s%s" % (state, ": " + ", ".join(parts) if parts else "")


@dataclasses.dataclass
class ParsedInput:
    """An msolve input read by the strict parser: variables, characteristic, the polynomials as dicts
    {exponent tuple: coefficient} (int; Fraction for a rational coefficient in characteristic 0), and the LintReport.
    A polynomial with an error is None in `polys`."""
    variables: tuple
    char: int | None
    polys: list
    report: LintReport


def _snippet(s, pos, width=24):
    a = max(0, pos - 8)
    return repr(s[a:pos + width].replace("\n", " "))


def _classify_failure(piece, pos):
    """Name the reason why no term of the strict grammar starts at piece[pos:]."""
    rest = piece[pos:].lstrip(" \t\n")
    c = rest[:1]
    c2 = rest[1:].lstrip(" \t\n")[:1]
    if not c:
        return "syntax"
    if c in "()":
        return "parenthesis"
    if c == "*":
        if c2 == "*":
            return "power-operator"
        if c2 and c2 in "()":
            return "parenthesis"
        if c2.isdigit():
            return "coefficient-not-first"
        return "syntax"
    if c == "/":
        return "division"
    if c in "+-" and c2 and c2 in "()":
        return "parenthesis"
    if c in "+-" and c2 and c2 in "+-":
        return "double-sign"
    return "syntax"


def _parse_monomial(raw, var_index, nvars, used):
    """raw: text of the variable part of a term, e.g. '*x^2*y' or 'x ^ 2*y'.  Returns (exponent tuple, None) or
    (None, (code, message))."""
    exps = [0] * nvars
    total = 0
    for fac in raw.translate(_STRIP_WS).split("*"):
        if not fac:
            continue                                  # the leading '*' after a coefficient
        name, _, e = fac.partition("^")
        i = var_index.get(name)
        if i is None:
            return None, ("undeclared-variable", "variable %r is not declared on the first line" % name)
        if exps[i]:
            return None, ("repeated-variable", "variable %r occurs twice in the term %r" % (name, raw.strip()))
        e = int(e) if e else 1
        if e < 1 or e > MAX_EXPONENT:
            return None, ("exponent", "exponent %d of %r" % (e, name))
        exps[i] = e
        total += e
    if total > MAX_EXPONENT:
        return None, ("exponent", "total degree %d of the term %r" % (total, raw.strip()))
    for i, e in enumerate(exps):
        if e:
            used[i] = True
    return tuple(exps), None


def _parse_poly(piece, k, char, var_index, nvars, used, cache, rep):
    """Parse one polynomial (text between two commas).  Returns the dict of terms, or None after an error."""
    terms = {}
    pos, n = 0, len(piece)
    first = True
    match = _TERM.match
    like = False
    while pos < n:
        m = match(piece, pos)
        if m is None:
            code = _classify_failure(piece, pos)
            rep.add(code, k, "%s at %s" % (CODES[code].split(" (")[0], _snippet(piece, pos)))
            return None
        sign, num, den, m1, m2 = m.group("sign", "num", "den", "m1", "m2")
        if first:
            if sign == "+":
                rep.add("leading-plus", k, "polynomial starts with '+': %s" % _snippet(piece, pos))
                return None
        elif not sign:
            rep.add("syntax", k, "no '+' or '-' between two terms at %s" % _snippet(piece, pos))
            return None
        raw = m1 if num is not None else m2
        mon = cache.get(raw)
        if mon is None:
            mon = _parse_monomial(raw, var_index, nvars, used) if raw else ((0,) * nvars, None)
            cache[raw] = mon
        exps, err = mon
        if err is not None:
            rep.add(err[0], k, err[1])
            return None
        c = int(num) if num is not None else 1
        if c == 0:
            rep.add("zero-coefficient", k, "zero coefficient at %s" % _snippet(piece, pos))
            return None
        if char:
            if den is not None:
                rep.add("rational-in-char-p", k, "fraction %s/%s in characteristic %d" % (num, den, char))
                return None
            if c >= INT32_LIMIT:
                rep.add("coefficient-ge-2^31", k, "coefficient %d (%d bits)%s" % (
                    c, c.bit_length(), ", written first in its polynomial" if first else ""))
                return None
            if c % char == 0:
                rep.add("zero-mod-p", k, "coefficient %d is divisible by %d" % (c, char))
                return None
            if c >= char:
                rep.add("unreduced-coefficient", k, "coefficient %d >= %d" % (c, char))
        elif den is not None:
            d = int(den)
            if d == 0:
                rep.add("syntax", k, "division by zero at %s" % _snippet(piece, pos))
                return None
            c = Fraction(c, d)
        if sign == "-":
            c = -c
        if exps in terms:
            like = True
        terms[exps] = c
        first = False
        pos = m.end()
    if like:
        rep.add("like-terms", k, "two terms with the same monomial")
        return None
    return terms


def parse_input(text: str, path: str | None = None) -> ParsedInput:
    """Read the text of an msolve input file with the strict grammar (module docstring).  Never raises on bad input:
    every deviation is recorded in the returned ParsedInput.report (errors: outside the whitelist; warnings:
    read correctly by msolve 0.11 but not canonical)."""
    rep = LintReport(path=path)
    if "\r" in text:
        rep.add("layout", None, "CR LF line ends")
        text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = text.split("\n", 2)
    if len(lines) < 2:
        rep.add("header", None, "fewer than two lines")
        return ParsedInput((), None, [], rep)
    names = [v.strip(" \t") for v in lines[0].split(",")]
    bad = [v for v in names if not _NAME_RE.match(v)]
    if bad:
        rep.add("header", None, "first line is not a list of variable names: %r" % lines[0][:60])
        return ParsedInput((), None, [], rep)
    if len(set(names)) != len(names):
        rep.add("header", None, "a variable is declared twice")
        return ParsedInput((), None, [], rep)
    rep.variables = tuple(names)
    cs = lines[1].strip(" \t")
    if not re.fullmatch(r"[0-9]+", cs):              # ASCII digits only (str.isdigit accepts '６' and '²')
        rep.add("header", None, "second line is not a characteristic: %r" % lines[1][:40])
        return ParsedInput(rep.variables, None, [], rep)
    char = int(cs)
    rep.char = char
    if char and (char >= INT32_LIMIT or not exact.is_prime(char)):
        rep.add("characteristic", None, "%d is not 0 or a prime below 2^31" % char)
        return ParsedInput(rep.variables, char, [], rep)
    body = lines[2] if len(lines) > 2 else ""
    if not body.strip(" \t\n"):
        rep.add("no-polynomials", None, "no polynomial after the two header lines")
        return ParsedInput(rep.variables, char, [], rep)
    if not body.endswith("\n"):
        rep.add("layout", None, "no newline at the end of the file")
    pieces = body.split(",")
    if not pieces[-1].strip(" \t\n"):
        rep.add("layout", None, "comma after the last polynomial")
        pieces.pop()
    var_index = {v: i for i, v in enumerate(names)}
    nvars = len(names)
    used = [False] * nvars
    cache = {}
    polys = []
    seen = set()
    for k, piece in enumerate(pieces, 1):
        core = piece.strip(" \t\n")
        if not core:
            rep.add("empty-polynomial", k, "nothing between two commas")
            polys.append(None)
            continue
        lead = piece[:len(piece) - len(piece.lstrip(" \t\n"))].count("\n")
        if "\n" in core:
            rep.add("layout", k, "a polynomial runs over several lines")
        elif k > 1 and lead == 0:
            rep.add("layout", k, "several polynomials on one line")
        elif lead > (1 if k > 1 else 0) or (k == len(pieces) and piece[len(piece.rstrip(" \t\n")):].count("\n") > 1):
            rep.add("layout", k, "blank line")
        terms = _parse_poly(piece, k, char, var_index, nvars, used, cache, rep)
        polys.append(terms)
        if terms is None:
            continue
        if len(terms) == 1 and not any(next(iter(terms))):
            rep.add("constant-polynomial", k, "the generator is the constant %s" % next(iter(terms.values())))
        key = frozenset(terms.items())
        if key in seen:
            rep.add("duplicate-polynomial", k, "polynomial %d repeats an earlier one" % k)
        seen.add(key)
    rep.n_polys = len(polys)
    if all(p is not None for p in polys):       # with a broken polynomial the usage of variables is unknown
        for i, u in enumerate(used):
            if not u:
                rep.add("unused-variable", None, "variable %r occurs in no polynomial" % names[i])
    return ParsedInput(rep.variables, char, polys, rep)


def parse_polynomial(text: str, variables) -> dict:
    """One polynomial in the strict grammar (e.g. an element of Answer.basis, or `3*x^2*y-1`) as a dict
    {exponent tuple over `variables`: coefficient} (int; Fraction for a rational coefficient).  ValueError if the text
    is not in the grammar.  Coefficients are returned as written (not reduced modulo anything)."""
    names = tuple(variables)
    rep = LintReport()
    terms = None
    if "," not in text and text.strip(" \t\n"):
        terms = _parse_poly(text, 1, 0, {v: i for i, v in enumerate(names)}, len(names), [False] * len(names), {}, rep)
    if terms is None:
        raise ValueError("not a polynomial in the strict msolve grammar: %r (%s)" % (
            text[:60], "; ".join(i.message for i in rep.issues) or "empty or with a comma"))
    return terms


def lint_text(text: str, path: str | None = None) -> LintReport:
    """Lint the text of an msolve input: the LintReport of parse_input."""
    return parse_input(text, path).report


def lint_file(path) -> LintReport:
    """Lint an msolve input file.  A file that cannot be read gives a report with a 'header' error."""
    path = os.fspath(path)
    try:
        with open(path, encoding="utf-8", errors="replace", newline="") as fh:
            text = fh.read()
    except OSError as e:
        rep = LintReport(path=path)
        rep.add("header", None, "cannot read the file: %s" % e.strerror)
        return rep
    return lint_text(text, path)


# ---------------------------------------------------------------------------------------------------------------------
# writer
# ---------------------------------------------------------------------------------------------------------------------

@dataclasses.dataclass(frozen=True)
class WrittenInput:
    """What write_input wrote: path, declared variables (in order), characteristic, number of polynomials (generators
    + guards + target), names of the guard and target variables, base variables that were dropped because unused,
    number of generators dropped because they vanish (mod p), size in bytes and sha256 of the file."""
    path: str | None
    variables: tuple
    char: int
    n_polys: int
    guard_variables: tuple
    target_variable: str | None
    dropped_variables: tuple
    dropped_zero: int
    nbytes: int
    sha256: str


def _terms_of(poly, variables):
    """(names, {exponents: Fraction}, modulus) of one polynomial given as flint mpoly, sympy expression / Poly, dict
    of terms, or a string in the strict grammar (dict and string need `variables`)."""
    if isinstance(poly, str):
        if variables is None:
            raise ValueError("a polynomial given as text needs variables=[...]")
        return tuple(variables), {m: Fraction(c) for m, c in parse_polynomial(poly, variables).items()}, None
    return exact.poly_terms(poly, variables)


def _reduce(terms, char):
    """Integer coefficients for the file: residues in [1, p-1] (char p) or the primitive integer multiple (char 0)."""
    if char:
        out = {}
        for mon, c in terms.items():
            r = exact.mod_p(c, char)
            if r:
                out[mon] = r
        return out
    if not terms:
        return {}
    den = 1
    for c in terms.values():
        den = den * c.denominator // gcd(den, c.denominator)
    ints = {mon: int(c * den) for mon, c in terms.items()}
    g = 0
    for c in ints.values():
        g = gcd(g, c)
    return {mon: c // g for mon, c in ints.items()}


def _format_poly(terms, names, char):
    """One polynomial in the strict grammar: coefficient first in every term, no spaces, no parentheses."""
    out = []
    for mon in sorted(terms, key=lambda m: (-sum(m), tuple(-e for e in m))):
        c = terms[mon]
        t = "%d" % abs(c) + "".join("*%s" % n if e == 1 else "*%s^%d" % (n, e) for n, e in zip(names, mon) if e)
        out.append(("-" if c < 0 else "+") + t)
    s = "".join(out)
    return s[1:] if s.startswith("+") else s


def format_input(polys, char: int, variables=None, *, guards=(), target=None, keep_unused: bool = False,
                 aux_last: bool = False, guard_prefix: str = "zg", target_name: str = "zt", guard_weight: int = 1,
                 target_weight: int = 1):
    """Text of an msolve input in the strict format, and its description: returns (text, WrittenInput with path None).

    polys     : the generators: flint mpolys (fmpz, fmpq, nmod, fmpz_mod), sympy expressions / Polys, dicts
                {exponent tuple: coefficient}, or strings in the strict grammar.  Rational coefficients are reduced
                mod p (char p; ZeroDivisionError if p divides a denominator) or cleared to a primitive integer
                polynomial (char 0).  Generators that vanish are dropped (counted in dropped_zero).
    char      : 0 or a prime below 2^31.  A flint polynomial over Z/m is accepted only if m == char.
    variables : declared variables in order (msolve's order is DRL with the first variable largest; `-e k`
                eliminates the first k).  Default: the variable names of the first polynomial's context.  Variables
                that occur nowhere are left out unless keep_unused (they change the dimension msolve sees).
    guards    : polynomials assumed non-zero; each adds a variable zg0, zg1, ... and the equation g*zg_i - 1.
                The result then holds off the guard loci only (each locus is a separate statement).
    target    : Rabinowitsch target: adds the variable `zt` and the equation target*zt - 1; a unit ideal then says
                that the target is in the radical of the generators (mod p: a CLAIM).
    aux_last  : put the guard / target variables after the others (default: first, so that `-e` can eliminate them).
    guard_weight, target_weight: the exponent w of the Rabinowitsch variable in each guard row g*zg_i^w - 1 (target
                row: target*zt^w - 1); default 1, which writes exactly the text of earlier versions.  w > 1 is the
                Kummer substitution zg_i -> zg_i^w (K70: the guard weight; often a much cheaper F4 run).  It keeps
                `[1]`, ideal membership and contractions of polynomials free of the guard variables, but not bases,
                leading ideals or vdim (multiplied by w per guard): qslib/README.md, "Weighted inputs".  Never for solve
                mode.  An integer in 1..32767; ValueError otherwise.
    The text is parsed again by the strict parser and compared with what was meant (RuntimeError on a mismatch,
    which would be a bug in this module)."""
    for nm, w in (("guard_weight", guard_weight), ("target_weight", target_weight)):
        if not isinstance(w, int) or isinstance(w, bool) or not 1 <= w <= MAX_EXPONENT:
            raise ValueError("%s must be an integer in 1..%d: %r" % (nm, MAX_EXPONENT, w))
    if not isinstance(char, int) or isinstance(char, bool) or char < 0:
        raise ValueError("characteristic must be 0 or a prime: %r" % (char,))
    if char and (char >= INT32_LIMIT or not exact.is_prime(char)):
        raise ValueError("characteristic must be 0 or a prime below 2^31: %d" % char)
    polys, guards = list(polys), list(guards)
    if variables is not None:
        variables = tuple(variables)
        if len(set(variables)) != len(variables) or not all(isinstance(v, str) and _NAME_RE.match(v) for v in variables):
            raise ValueError("variable names must be distinct identifiers [A-Za-z_][A-Za-z0-9_]*")
    raw = []                                        # (kind, names, terms)
    for kind, group in (("gen", polys), ("guard", guards), ("target", [] if target is None else [target])):
        for f in group:
            names, terms, modulus = _terms_of(f, variables)
            if modulus is not None and modulus != char:
                raise ValueError("a polynomial over Z/%d cannot be written in characteristic %d" % (modulus, char))
            raw.append((kind, names, terms))
    if not polys:
        raise ValueError("no generators: msolve prints nothing for an empty list")
    base = variables if variables is not None else raw[0][1]
    if len(set(base)) != len(base) or not all(_NAME_RE.match(v) for v in base):
        raise ValueError("variable names must be distinct identifiers [A-Za-z_][A-Za-z0-9_]*")
    index = {v: i for i, v in enumerate(base)}
    gnames = tuple("%s%d" % (guard_prefix, i) for i in range(len(guards)))
    aux = gnames + ((target_name,) if target is not None else ())
    clash = [a for a in aux if a in index] + [a for a in aux if not _NAME_RE.match(a)]
    if clash or len(set(aux)) != len(aux):
        raise ValueError("guard / target variable names clash with the variables: %s" % ", ".join(clash or aux))
    full = (base + aux) if aux_last else (aux + base)
    off = 0 if aux_last else len(aux)
    nfull = len(full)

    def place(names, terms, auxname=None, auxweight=1):
        """terms over `names` -> reduced integer terms over `full` (times the auxiliary variable^auxweight, minus 1)."""
        pos = [index.get(nm) for nm in names]
        ia = None if auxname is None else full.index(auxname)
        out = {}
        for mon, c in terms.items():
            e = [0] * nfull
            for j, ej in enumerate(mon):
                if ej:
                    if pos[j] is None:
                        raise ValueError("variable %r is not among the declared variables" % names[j])
                    e[off + pos[j]] = ej
            if ia is not None:
                e[ia] = auxweight
            out[tuple(e)] = c
        red = _reduce(out, char)
        if auxname is not None:
            if not red:
                raise ValueError("a guard or target vanishes identically%s" % (" mod %d" % char if char else ""))
            red[(0,) * nfull] = (char - 1) if char else -1
        return red

    final, dropped_zero, gi = [], 0, 0
    for kind, names, terms in raw:
        if kind == "gen":
            red = place(names, terms)
            if red:
                final.append(red)
            else:
                dropped_zero += 1
        elif kind == "guard":
            final.append(place(names, terms, gnames[gi], guard_weight))
            gi += 1
        else:
            final.append(place(names, terms, target_name, target_weight))
    if len(final) == len(aux):
        raise ValueError("every generator vanishes%s: nothing to write" % (" mod %d" % char if char else ""))
    used = [False] * nfull
    for red in final:
        for mon in red:
            for i, e in enumerate(mon):
                if e:
                    used[i] = True
    keep = [i for i in range(nfull) if used[i] or keep_unused]
    dropped = tuple(full[i] for i in range(nfull) if not (used[i] or keep_unused))
    if len(keep) != nfull:
        final = [{tuple(mon[i] for i in keep): c for mon, c in red.items()} for red in final]
    outvars = tuple(full[i] for i in keep)
    text = ",".join(outvars) + "\n%d\n" % char + ",\n".join(_format_poly(red, outvars, char) for red in final) + "\n"
    # self-check: the strict parser must read back exactly what was meant, with no error
    back = parse_input(text)
    if back.report.errors or back.variables != outvars or back.char != char or back.polys != final:
        raise RuntimeError("qslib.msolve writer self-check failed (%s): this is a bug in qslib" % back.report.summary())
    info = WrittenInput(None, outvars, char, len(final), tuple(g for g in gnames),
                        target_name if target is not None else None, dropped, dropped_zero,
                        len(text.encode()), hashlib.sha256(text.encode()).hexdigest())
    return text, info


def write_input(path, polys, char: int, variables=None, **options) -> WrittenInput:
    """Write an msolve input file in the strict format (arguments: format_input) and return its WrittenInput.
    The file is written completely or not at all (temporary file, then rename)."""
    path = os.fspath(path)
    text, info = format_input(polys, char, variables, **options)
    tmp = "%s.tmp%d" % (path, os.getpid())
    with open(tmp, "w", encoding="ascii", newline="\n") as fh:
        fh.write(text)
    os.replace(tmp, path)
    return dataclasses.replace(info, path=path)


def extend_input(src, dst, equations=(), *, guards=(), target=None, **options) -> WrittenInput:
    """Append to an existing input: read `src` (it must pass the linter without error), add `equations` (e.g. a target
    already shown to be in the radical: this can turn hours into seconds), `guards` and a `target`, and write `dst`.
    New polynomials are strings in the strict grammar over the variables of `src`, or polynomial objects whose
    variable names are among them.  The variables of `src` are kept in their order; options (keep_unused, aux_last,
    guard_prefix, target_name) as in format_input."""
    src = os.fspath(src)
    with open(src, encoding="utf-8", errors="replace", newline="") as fh:
        parsed = parse_input(fh.read(), src)
    if not parsed.report.ok:
        raise ValueError("%s is not a strict msolve input: %s" % (src, parsed.report.summary()))
    names = parsed.variables
    conv = lambda f: _terms_of(f, names)[1] if isinstance(f, str) else f      # text is over the variables of src
    return write_input(dst, list(parsed.polys) + [conv(f) for f in equations], parsed.char, names,
                       guards=[conv(g) for g in guards], target=None if target is None else conv(target), **options)


# ---------------------------------------------------------------------------------------------------------------------
# answers
# ---------------------------------------------------------------------------------------------------------------------

UNIT = "unit"                # the ideal is the unit ideal (GB modes: `[1]`; solve mode: `[-1]`, no solution)
BASIS = "basis"              # GB modes: a complete non-unit basis (or leading ideal) was printed
SOLUTIONS = "solutions"      # solve mode: the system has solutions (finitely many: dimension 0; infinitely many: 1)
NO_ANSWER = "no answer"      # crash, kill, timeout, empty or truncated output, rejected input: NOT a result


class NoAnswerError(RuntimeError):
    """Raised when a result is asked of an Answer whose status is NO_ANSWER."""


@dataclasses.dataclass(frozen=True)
class Answer:
    """A parsed msolve output.

    status   : UNIT, BASIS, SOLUTIONS or NO_ANSWER (module constants).  Test `answer.ok` first, or use
               `answer.is_unit`, which RAISES NoAnswerError for NO_ANSWER, so that a failed run can never be read
               as "not the unit ideal".  bool(answer) is deliberately an error.
    mode     : 'g1' (leading ideal), 'g2' (reduced Groebner basis), 'solve'; None if unknown.
    reason   : for NO_ANSWER, what was wrong.
    char, variables, order: from msolve's header (GB modes); `eliminated` = number of eliminated variables (`-e`).
    basis    : GB modes: the elements as msolve printed them (leading monomials for 'g1').
    dimension: solve mode: -1 no solution, 0 finitely many, 1 infinitely many (msolve does not say more).
    degree   : solve mode with a printed parametrisation: number of solutions with multiplicity.
    raw      : solve mode with a parametrisation: the output text (read by parametrization()); not compared."""
    status: str
    mode: str | None = None
    reason: str = ""
    char: int | None = None
    variables: tuple = ()
    order: str = ""
    eliminated: int = 0
    basis: tuple = ()
    dimension: int | None = None
    degree: int | None = None
    raw: str = dataclasses.field(default="", repr=False, compare=False)

    @property
    def ok(self) -> bool:
        """True if msolve gave an answer (unit or not)."""
        return self.status != NO_ANSWER

    @property
    def is_unit(self) -> bool:
        """True for the unit ideal, False for another answer; NoAnswerError if there is no answer."""
        if self.status == NO_ANSWER:
            raise NoAnswerError("msolve gave no answer (%s)" % self.reason)
        return self.status == UNIT

    def __bool__(self):
        raise TypeError("an Answer has no truth value: use .ok, .is_unit or .status")

    def leading_monomials(self) -> tuple:
        """Leading monomials of the basis (GB modes), in msolve's notation without coefficients."""
        if self.status == NO_ANSWER:
            raise NoAnswerError("msolve gave no answer (%s)" % self.reason)
        if self.mode not in ("g1", "g2"):
            raise ValueError("leading monomials need a Groebner-basis mode, not %r" % self.mode)
        if self.status == UNIT:
            return ("1",)
        if self.mode == "g1":
            return self.basis
        return tuple(_leading_monomial(g) for g in self.basis)

    def vdim(self):
        """Dimension of the quotient ring as a vector space (number of solutions with multiplicity), computed from
        the leading monomials; None if it is infinite (positive-dimensional ideal); 0 for the unit ideal.
        Not meaningful with `-e` in characteristic 0 (msolve then prints the elimination ideal only)."""
        return vdim(self.leading_monomials(), self.variables)

    def elimination_ideal(self) -> tuple:
        """With `-e k`: the basis elements free of the first k variables (a Groebner basis of the elimination ideal;
        for 'g1' its leading monomials)."""
        if self.status == NO_ANSWER:
            raise NoAnswerError("msolve gave no answer (%s)" % self.reason)
        if self.mode not in ("g1", "g2"):
            raise ValueError("elimination needs a Groebner-basis mode")
        gone = set(self.variables[:self.eliminated])
        return tuple(g for g in self.basis if not gone.intersection(re.findall(_NAME, g)))

    def parametrization(self):
        """The rational parametrisation of the solutions printed in solve mode (msolve -P 1; in characteristic p
        msolve prints it in solve mode anyway): a Parametrization, or None when there is none (no solution,
        infinitely many, or characteristic 0 without -P).  NoAnswerError if there is no answer or the printed
        parametrisation is malformed (a truncated output); ValueError for a Groebner-basis mode."""
        if self.status == NO_ANSWER:
            raise NoAnswerError("msolve gave no answer (%s)" % self.reason)
        if self.mode != "solve":
            raise ValueError("a parametrisation needs solve mode (msolve without -g), not %r" % self.mode)
        if self.status != SOLUTIONS or self.dimension != 0 or not self.raw:
            return None
        return _parametrization(self.raw)


def _no(reason, mode=None):
    return Answer(NO_ANSWER, mode=mode, reason=reason)


def _leading_monomial(poly: str) -> str:
    """First term of a polynomial printed by msolve, without its coefficient ('1' for a constant)."""
    m = re.match(r"\s*[+-]?\s*(?:[0-9]+(?:/[0-9]+)?\s*\*?)?\s*([A-Za-z_][^+\-]*)?", poly)
    mon = (m.group(1) or "").replace(" ", "")
    return mon if mon else "1"


_GB_ELEMENT = re.compile(r"[A-Za-z0-9_*^+\-/ ]+\Z")
_HEAD_SOLVE = re.compile(r"\[0,\s*\[(\d+),\s*(\d+),\s*(\d+),\s*\[([^\]]*)\]")


def parse_answer(text: str, mode: str | None = None) -> Answer:
    """Parse the content of an msolve output file.

    mode: 'g1', 'g2' or 'solve' if the caller knows how msolve was run (a different kind of output is then NO_ANSWER);
    None to accept what the output says it is.  The output must be COMPLETE: header and as many elements as the
    header announces, closed by `]:` (GB modes); balanced brackets closed by `]:` (solve mode).  Anything else (empty
    text, truncated output) is NO_ANSWER.  `-P` and `-e` need no mode of their own: the parametrisation and the
    elimination order are recognised from the output."""
    if mode not in (None, "g1", "g2", "solve"):
        raise ValueError("mode must be 'g1', 'g2', 'solve' or None")
    body = text.strip()
    if not body:
        return _no("empty output", mode)
    if body.startswith("#"):
        head = [ln for ln in body.split("\n") if ln.startswith("#")]
        if head[0].startswith("#Leading ideal data"):
            got = "g1"
        elif head[0].startswith("#Reduced Groebner basis data"):
            got = "g2"
        else:
            return _no("unknown header %r" % head[0][:40], mode)
        if mode is not None and mode != got:
            return _no("the output is of mode %s, expected %s" % (got, mode), mode)
        info = {}
        for ln in head:
            key, sep, val = ln[1:].partition(":")
            if sep:
                info[key.strip()] = val.strip()
        try:
            char = int(info["field characteristic"])
            variables = tuple(v.strip() for v in info["variable order"].split(","))
            order = info["monomial order"]
            length = int(info["length of basis"].split()[0])
        except (KeyError, ValueError, IndexError):
            return _no("incomplete header", got)
        me = re.match(r"eliminating first (?:(\d+) )?variables?", order)
        eliminated = (int(me.group(1)) if me.group(1) else 1) if me else 0
        rest = "\n".join(ln for ln in body.split("\n") if not ln.startswith("#")).strip()
        if not (rest.startswith("[") and rest.endswith("]:")):
            return _no("the basis is not closed by ']:' (truncated output?)", got)
        elems = tuple(e.strip() for e in rest[1:-2].split(","))
        if len(elems) != length:
            return _no("the header announces %d elements, the output holds %d" % (length, len(elems)), got)
        if any(not e or not _GB_ELEMENT.match(e) for e in elems):
            return _no("an element of the basis is empty or malformed", got)
        common = dict(mode=got, char=char, variables=variables, order=order, eliminated=eliminated)
        if elems == ("1",):
            return Answer(UNIT, basis=elems, **common)
        if "1" in elems:
            return _no("the basis contains 1 among other elements", got)
        return Answer(BASIS, basis=elems, **common)
    if mode in ("g1", "g2"):
        return _no("no Groebner-basis header in the output", mode)
    if not (body.startswith("[") and body.endswith("]:")):
        return _no("the output is not closed by ']:' (truncated output?)", "solve")
    depth = 0
    for ch in body:
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
            if depth < 0:
                break
    if depth != 0:
        return _no("unbalanced brackets (truncated output?)", "solve")
    flat = re.sub(r"\s+", "", body)
    if flat == "[-1]:":
        return Answer(UNIT, mode="solve", dimension=-1)
    if re.fullmatch(r"\[1,\d+,-1,\[\]\]:", flat):
        return Answer(SOLUTIONS, mode="solve", dimension=1)
    if flat.startswith("[0,["):
        m = _HEAD_SOLVE.match(body)
        if m:
            vs = tuple(v.strip().strip("'\"") for v in m.group(4).split(","))
            return Answer(SOLUTIONS, mode="solve", dimension=0, char=int(m.group(1)), degree=int(m.group(3)),
                          variables=vs, raw=body)
        return Answer(SOLUTIONS, mode="solve", dimension=0)
    return _no("unrecognised output %r" % body[:40], "solve")


def read_answer(path, mode: str | None = None) -> Answer:
    """parse_answer of a file; a missing or unreadable file is NO_ANSWER."""
    try:
        with open(os.fspath(path), encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    except OSError as e:
        return _no("no output file (%s)" % e.strerror, mode)
    return parse_answer(text, mode)


_MONO_FACTOR = re.compile(r"(" + _NAME + r")(?:\^([0-9]+))?\Z")


def vdim(leading_monomials, variables):
    """Number of monomials outside the monomial ideal generated by `leading_monomials` (strings such as 'x^2*y' or
    'x^1*y^2', '1' for the unit ideal) in the polynomial ring on `variables`: the vector-space dimension of the
    quotient, i.e. the number of solutions counted with multiplicity.  None if it is infinite (some variable has no
    pure power among the generators).  The count is by enumeration: meant for results up to about 10^6."""
    variables = list(variables)
    index = {v: i for i, v in enumerate(variables)}
    n = len(variables)
    gens = []
    for mon in leading_monomials:
        e = [0] * n
        mon = mon.replace(" ", "")
        if mon != "1":
            for fac in mon.split("*"):
                m = _MONO_FACTOR.match(fac)
                if not m or m.group(1) not in index:
                    raise ValueError("not a monomial in the given variables: %r" % mon)
                e[index[m.group(1)]] += int(m.group(2)) if m.group(2) else 1
        gens.append(tuple(e))
    if any(not any(g) for g in gens):
        return 0
    pure = [None] * n
    for g in gens:
        nz = [i for i, e in enumerate(g) if e]
        if len(nz) == 1 and (pure[nz[0]] is None or g[nz[0]] < pure[nz[0]]):
            pure[nz[0]] = g[nz[0]]
    if any(b is None for b in pure):
        return None
    import numpy as np
    G = np.array(gens, dtype=np.int64)
    # a standard monomial extended in variable i can newly be divisible only by a generator that involves variable i
    by_var = [G[G[:, i] > 0] for i in range(n)]
    count = 0
    stack = [(np.zeros(n, dtype=np.int64), 0)]
    while stack:
        mon, start = stack.pop()
        count += 1
        for i in range(start, n):
            new = mon.copy()
            new[i] += 1
            if not (by_var[i] <= new).all(axis=1).any():
                stack.append((new, i))
    return count


# ---------------------------------------------------------------------------------------------------------------------
# parametrisations (msolve -P 1) and Galois orbits (P4 of rounds/R11/qslib_check/PROPOSALS.md)
# ---------------------------------------------------------------------------------------------------------------------

_TOKEN = re.compile(r"\s*(?:(\[)|(\])|(,)|'([^']*)'|\"([^\"]*)\"|(-?\d+)(?:\s*/\s*(\d+)(?:\s*\^\s*(\d+))?)?)")


def _read_nested(text):
    """msolve's solve-mode output (closed by ':') as nested lists of int, Fraction (`a / 2^k`, `a/b`) and str;
    ValueError if it is not exactly one such list."""
    body = text.strip()
    if not body.endswith(":"):
        raise ValueError("not closed by ':'")
    body = body[:-1]
    pos, stack, top = 0, [], None
    n = len(body)
    after = "start"                  # what came last: start, open ('['), comma, item (a value or a closed list)
    while True:
        m = _TOKEN.match(body, pos)
        if m is None or m.end() == pos:
            if body[pos:].strip():
                raise ValueError("unexpected text at %d: %r" % (pos, body[pos:pos + 20]))
            break
        pos = m.end()
        lb, rb, comma, s1, s2, num, den, exp = m.groups()
        if lb:
            if after == "item" or (after == "start" and top is not None):
                raise ValueError("a list where a separator is expected, at %d" % pos)
            new = []
            if stack:
                stack[-1].append(new)
            else:
                top = new
            stack.append(new)
            after = "open"
        elif rb:
            if not stack or after == "comma":
                raise ValueError("unbalanced ']' or ',]' at %d" % pos)
            stack.pop()
            after = "item"
        elif comma:
            if not stack or after != "item":
                raise ValueError("misplaced ',' at %d" % pos)
            after = "comma"
        else:
            if not stack or after == "item":
                raise ValueError("a value where a separator is expected, at %d" % pos)
            after = "item"
            if s1 is not None or s2 is not None:
                val = s1 if s1 is not None else s2
            elif den is None:
                val = int(num)
            else:
                d = int(den) ** int(exp) if exp is not None else int(den)
                val = Fraction(int(num), d)
            stack[-1].append(val)
        if pos >= n:
            break
    if stack or top is None:
        raise ValueError("unbalanced brackets")
    return top


@dataclasses.dataclass(frozen=True)
class Parametrization:
    """A rational parametrisation printed by msolve in solve mode (`-P 1`): the solutions are the points

        w(theta) = 0,   x_i = -v_i(theta) / (c_i * den(theta))   for the first len(variables) - 1 variables,

    and theta is the value of the LAST printed variable (pinned by tests/test_msolve_live.py on msolve 0.11.0).

    char        : the characteristic
    variables   : as msolve PRINTED them: msolve may reorder the input variables (e.g. ['y', 'x']) and, when no
                  variable separates the solutions, adds a last variable 'A' (then the linear form has non-zero
                  coefficients before the last; A is not an input variable, and theta = A = -(lf_1 x_1 + ... +
                  lf_{n-1} x_{n-1}) / lf_n, as observed).  An input variable named A then appears twice.
    linear_form : the printed linear form (coefficients over `variables`)
    degree      : number of solutions counted with multiplicity (msolve's count)
    eliminant   : w, coefficient list, low degree first; deg w = number of distinct solutions over the algebraic
                  closure: msolve parametrises the radical (x^2, y - 1: degree 2, w = theta)
    denominator : den (1 in characteristic p; w' in characteristic 0)
    numerators  : v_i, one coefficient list per variable of variables[:-1];  scales: c_i (1 in characteristic p)
    Coefficients are Python ints as printed (residues in [0, p) in characteristic p)."""
    char: int
    variables: tuple
    linear_form: tuple
    degree: int
    eliminant: tuple
    denominator: tuple
    numerators: tuple
    scales: tuple

    @property
    def added_variable(self) -> bool:
        """True if msolve added the last variable (a linear form other than the last variable alone)."""
        return any(self.linear_form[:-1])

    @property
    def input_variables(self) -> tuple:
        """The variables of the input that the parametrisation gives (in msolve's printed order)."""
        return self.variables[:-1] if self.added_variable else self.variables

    @property
    def n_points(self) -> int:
        """deg w: the number of distinct solutions over the algebraic closure."""
        return len(self.eliminant) - 1

    def coordinates(self) -> dict:
        """{variable: (numerator, denominator)} with x = numerator(theta) / denominator(theta) on w(theta) = 0,
        coefficient lists low degree first (reduced mod p in characteristic p; integers in characteristic 0), for
        every input variable: x_i = -v_i / (c_i den) (msolve's sign), the last printed variable = theta (unless it
        is msolve's added variable, which is left out).  ValueError for a linear form msolve is not known to print
        (last coefficient other than 1 without an added variable)."""
        p = self.char
        red = (lambda c: [a % p for a in c]) if p else (lambda c: list(c))
        out = {}
        for name, v, c in zip(self.variables[:-1], self.numerators, self.scales):
            den = [c * a for a in self.denominator]
            out[name] = (_trim(red([-a for a in v])), _trim(red(den)))
        if not self.added_variable:
            if self.linear_form[-1] != 1:
                raise ValueError("linear form %r: the last variable is not theta itself" % (self.linear_form,))
            out[self.variables[-1]] = ([0, 1], [1])
        return out


def _trim(c):
    c = list(c)
    while len(c) > 1 and c[-1] == 0:
        c.pop()
    return c or [0]


def _coeff_list(item, what):
    """[deg, [c_0, ..., c_deg]] -> the list (the zero polynomial is printed [-1, [0]] in characteristic p)."""
    if not (isinstance(item, list) and len(item) == 2 and isinstance(item[0], int) and isinstance(item[1], list)
            and all(isinstance(a, int) for a in item[1])):
        raise ValueError("%s is not [degree, [coefficients]]" % what)
    deg, co = item
    if (deg >= 0 and len(co) != deg + 1) or (deg < 0 and any(co)):
        raise ValueError("%s: degree %d with %d coefficients" % (what, deg, len(co)))
    return tuple(co) if deg >= 0 else (0,)


def _parametrization(text):
    """Parametrization from the text of msolve's solve-mode output; NoAnswerError if it is malformed."""
    try:
        top = _read_nested(text)
        if not (isinstance(top, list) and len(top) >= 2 and top[0] == 0 and isinstance(top[1], list)):
            raise ValueError("not [0, [...]]")
        head = top[1]
        if len(head) != 6:
            raise ValueError("the parametrisation has %d parts, not 6" % len(head))
        char, nv, deg, variables, lf, rest = head
        if not (isinstance(char, int) and isinstance(nv, int) and isinstance(deg, int)
                and isinstance(variables, list) and len(variables) == nv and all(isinstance(v, str) for v in variables)
                and isinstance(lf, list) and len(lf) == nv and all(isinstance(a, int) for a in lf)):
            raise ValueError("malformed header")
        if not (isinstance(rest, list) and len(rest) == 2 and rest[0] == 1 and isinstance(rest[1], list)
                and len(rest[1]) == 3):
            raise ValueError("malformed body")
        w, den, pars = rest[1]
        w, den = _coeff_list(w, "the eliminant"), _coeff_list(den, "the denominator")
        if not isinstance(pars, list) or len(pars) != nv - 1:
            raise ValueError("%s numerators for %d variables" % (len(pars) if isinstance(pars, list) else "no", nv))
        nums, scales = [], []
        for i, item in enumerate(pars):
            if not isinstance(item, list) or len(item) not in (1, 2):
                raise ValueError("numerator %d is malformed" % (i + 1))
            nums.append(_coeff_list(item[0], "numerator %d" % (i + 1)))
            c = item[1] if len(item) == 2 else 1
            if not isinstance(c, int) or c == 0:
                raise ValueError("numerator %d has a bad scale %r" % (i + 1, c))
            scales.append(c)
        if char and (len(top) != 2):
            raise ValueError("unexpected parts after the parametrisation")
        if len(w) < 2 or w[-1] == 0:
            raise ValueError("the eliminant has no positive degree")
    except ValueError as e:
        raise NoAnswerError("malformed parametrisation in msolve's output (%s)" % e) from None
    return Parametrization(char, tuple(variables), tuple(lf), deg, w, den, tuple(nums), tuple(scales))


@dataclasses.dataclass(frozen=True)
class Orbit:
    """One Galois orbit of solutions over F_p: the irreducible factor phi of w (monic, low degree first), its
    degree, its multiplicity in w (msolve prints w squarefree in characteristic p, so this is 1 there; multiple
    solutions show only as Parametrization.degree > n_points), and the coordinates of the orbit's generic point
    in K = F_p[theta]/phi: {variable: coefficient list of length deg phi}, or None if den vanishes on the orbit.
    verified: True / False after substitution into the `check` polynomials, None without them."""
    factor: tuple
    degree: int
    multiplicity: int
    coordinates: dict | None
    verified: bool | None


def galois_orbits(par, check=None, variables=None) -> list:
    """The solutions of a parametrisation over F_p grouped into Galois orbits: one Orbit per irreducible factor of
    w (python-flint's factorisation), with the coordinates in F_p[theta]/phi.  With `check` (the input polynomials:
    flint mpolys, sympy expressions, or dicts / strict strings over `variables`) every orbit is substituted into
    every polynomial; ValueError if one does not vanish (a wrong system, or a parametrisation not read as msolve
    meant it).  A degree-1 orbit is a rational point: its coordinates are lists of length 1.
    Evidence: exact in F_p for the given parametrisation; a statement about the system mod p only."""
    import flint
    p = par.char
    if not p:
        raise ValueError("galois_orbits works over F_p; this parametrisation is in characteristic 0")
    coords = par.coordinates()
    P = lambda c: flint.nmod_poly([a % p for a in c], p)
    w = P(par.eliminant)
    polys = []
    for f in check or ():
        names, terms, modulus = _terms_of(f, variables)
        if modulus is not None and modulus != p:
            raise ValueError("a polynomial over Z/%d cannot be checked in characteristic %d" % (modulus, p))
        missing = [nm for nm, used in zip(names, zip(*terms)) if any(used) and nm not in coords] if terms else []
        if missing:
            raise ValueError("the parametrisation does not give the variables %s" % ", ".join(missing))
        polys.append((names, {m: exact.mod_p(c, p) for m, c in terms.items()}))
    lead, factors = w.factor()
    orbits = []
    for phi, mult in sorted(factors, key=lambda fe: (fe[0].degree(), [int(a) for a in fe[0].coeffs()])):
        dval = P(par.denominator) % phi
        if dval.is_zero():
            orbits.append(Orbit(tuple(int(a) for a in phi.coeffs()), phi.degree(), int(mult), None, None))
            continue
        point = {}
        for name, (num, den) in coords.items():
            val = (P(num) % phi) * _inverse_mod(P(den) % phi, phi) % phi
            point[name] = val
        verified = None
        if polys:                         # an empty `check` verifies nothing: verified stays None
            verified = all(_eval_mod(names, terms, point, phi, p).is_zero() for names, terms in polys)
            if not verified:
                raise ValueError("the parametrisation does not satisfy the equations on the orbit of degree %d "
                                 "(wrong system, or msolve's convention read wrongly)" % phi.degree())
        k = phi.degree()
        out = {name: (lambda c: c + [0] * (k - len(c)))([int(a) for a in v.coeffs()]) for name, v in point.items()}
        orbits.append(Orbit(tuple(int(a) for a in phi.coeffs()), k, int(mult), out, verified))
    return orbits


def _inverse_mod(a, phi):
    g, s, _ = a.xgcd(phi)
    if g.degree() != 0:
        raise ZeroDivisionError("not invertible modulo the factor")
    return s * pow(int(g.coeffs()[0]), -1, a.modulus())


def _eval_mod(names, terms, point, phi, p):
    import flint
    total = flint.nmod_poly([0], p)
    cache = {}
    for mon, c in terms.items():
        t = flint.nmod_poly([c], p)
        for nm, e in zip(names, mon):
            if e:
                key = (nm, e)
                if key not in cache:
                    cache[key] = point[nm].pow_mod(e, phi)
                t = t * cache[key] % phi
        total = total + t
    return total % phi


# ---------------------------------------------------------------------------------------------------------------------
# runner
# ---------------------------------------------------------------------------------------------------------------------

@dataclasses.dataclass(frozen=True)
class Run:
    """Record of one msolve run.

    answer        : the parsed Answer; NO_ANSWER whenever the run did not end normally with a complete output
    command       : the command line that was run (empty if the input was rejected before the run)
    returncode    : exit status (negative: killed by that signal); None if msolve was not started
    timed_out     : True if the timeout killed the run
    seconds       : wall time;   max_rss_kb: peak resident memory of the child (kB)
    rlimit_as     : (soft, hard) address-space limit inherited by the child, in bytes; -1 = unlimited
    omp_num_threads: value of OMP_NUM_THREADS set for the child
    omp_wait_policy: value of OMP_WAIT_POLICY the child ran with (PASSIVE unless the caller's environment set it)
    output_path   : where msolve wrote;   stderr_tail: the last lines msolve printed to stderr / stdout
    lint          : LintReport of the input (None if lint=False)
    probabilistic : True if probabilistic linear algebra (-l 42 / 44) was requested: then only a UNIT answer at a
                    prime above 2^15 is sound (rules: a non-unit answer with -l 44 is not)
    input_sha256  : sha256 of the input file as msolve was given it (None if it could not be read)
    cpu_seconds   : user + system CPU time of the msolve process (all its threads), from the kernel's accounting at
                    its exit (os.wait4); None if msolve was not started.  Also for a run killed at the timeout or
                    the memory cap
    executable_path: the msolve binary, resolved (PATH lookup, symbolic links); None if it was not found
    version       : (property) msolve_version of that binary: '0.11.0', '0.11.0+dev' (a development build such as
                    master), None if unknown.  Probed on first use, once per binary file per process.
    summary()     : one line with status, input hash, build, binary, seconds and peak memory (for logs)"""
    answer: Answer
    command: tuple
    returncode: int | None
    timed_out: bool
    seconds: float
    max_rss_kb: int | None
    rlimit_as: tuple
    omp_num_threads: int
    output_path: str
    stderr_tail: str
    lint: LintReport | None
    probabilistic: bool = False
    input_sha256: str | None = None
    executable_path: str | None = None
    executable_id: tuple = dataclasses.field(default=(), repr=False, compare=False)   # (inode, size, mtime_ns)
    omp_wait_policy: str = ""
    cpu_seconds: float | None = None

    @property
    def version(self):
        """msolve_version of the binary that ran ('0.11.0', '0.11.0+dev'); None if unknown, or if the file at
        executable_path has been replaced since the run (then the build that ran cannot be told any more)."""
        if not self.executable_path:
            return None
        ident = _file_id(self.executable_path)
        if ident is None or (self.executable_id and ident != self.executable_id):
            return None
        return _version_of(self.executable_path, ident)

    def summary(self) -> str:
        """One line for a log: status (with the reason for NO ANSWER), the input's sha256 (16 hex digits), the msolve
        build and binary ($HOME written as ~), wall time and peak memory, e.g.
        'UNIT (g2); input sha256 1f0c...; msolve 0.11.0+dev ~/opt/msolve-master-v3/bin/msolve; 12.3 s; peak 0.15 GB'."""
        a = self.answer
        if not a.ok:
            status = "NO ANSWER (%s)" % a.reason
        elif a.mode in ("g1", "g2"):
            status = "%s (%s, %d elements%s)" % (a.status.upper(), a.mode, len(a.basis),
                                                 ", eliminating %d" % a.eliminated if a.eliminated else "")
        else:
            status = "%s (solve, dimension %s%s)" % (a.status.upper(), a.dimension,
                                                     ", degree %s" % a.degree if a.degree is not None else "")
        if self.probabilistic and a.ok and a.status != UNIT:
            status += " [probabilistic linear algebra: not sound]"
        return "%s; input sha256 %s; msolve %s %s; %.1f s; peak %s" % (
            status, (self.input_sha256 or "?")[:16], self.version or "unknown",
            display_path(self.executable_path) if self.executable_path else "(not found)", self.seconds,
            "%.2f GB" % (self.max_rss_kb / 2**20) if self.max_rss_kb else "?")


def display_path(path) -> str:
    """A path for logs that go into git: the home directory written as `~` (rules/COMMON.md, Git: no home paths), also
    when the path is resolved and $HOME is a symbolic link (the resolved home is tried too)."""
    path = os.fspath(path)
    home = os.path.expanduser("~")
    for h in dict.fromkeys((home, os.path.realpath(home) if home else "")):
        h = h.rstrip(os.sep)
        if h and (path == h or path.startswith(h + os.sep)):
            return "~" + path[len(h):]
    return path


def _file_id(path):
    """(inode, size, mtime_ns) of a file, or None."""
    try:
        st = os.stat(path)
    except OSError:
        return None
    return (st.st_ino, st.st_size, st.st_mtime_ns)


def _resolve(executable):
    """Absolute real path of an executable (as subprocess would find it on PATH), or None."""
    found = shutil.which(executable)
    return os.path.realpath(found) if found else None


def _capture(cmd, timeout=20.0, limit=1 << 20, env=None):
    """Output (stdout and stderr, at most `limit` bytes) of a short command; None if it cannot be started or does
    not end within `timeout` (its process group is killed).  Bounded in time and memory, so that a probe of a
    binary that spins or floods (msolve -V under `ulimit -v` without OMP_NUM_THREADS spins) cannot hang a run."""
    try:
        proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                env=env, start_new_session=True)
    except OSError:
        return None
    fd = proc.stdout.fileno()
    buf, deadline, ok = b"", time.monotonic() + timeout, True
    try:
        while True:
            left = deadline - time.monotonic()
            if left <= 0 or len(buf) >= limit:
                ok = len(buf) >= limit           # a flood: keep what was read, stop the process
                break
            if select.select([fd], [], [], min(left, 0.1))[0]:
                chunk = os.read(fd, 1 << 16)
                if not chunk:
                    break
                buf += chunk
    finally:
        if proc.poll() is None:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        proc.wait()
        proc.stdout.close()
    return buf[:limit].decode("utf-8", "replace") if ok else None


def msolve_version(executable: str = "msolve"):
    """Version of the msolve binary `executable` (default: the one on PATH), e.g. '0.11.0'; None if it cannot be run.

    Development builds after 0.11.0 still answer `-V` with '0.11.0' (msolve master 0ae16f24, lane M84); they are told
    apart by their help text, which lists the option `--elim-drl` that 0.11.0 lacks, and reported as '0.11.0+dev'.
    So '0.11.0' means the release itself (help text checked), which the pitfall tests pin.  The version alone does
    not identify a build: where it matters which binary ran (a cross-check by a second build), record its path
    (Run.executable_path; Run.summary() prints both).  Each probe is bounded: 20 s and 1 MB of output."""
    env = dict(os.environ, OMP_NUM_THREADS="1")
    out = _capture([executable, "-V"], env=env)
    m = re.search(r"(\d+\.\d+(?:\.\d+)?)", out or "")
    if not m:
        return None
    if m.group(1) == "0.11.0":
        help_text = _capture([executable, "-h"], env=env)
        if help_text is None:
            return None
        if "--elim-drl" in help_text:
            return "0.11.0+dev"
    return m.group(1)


_VERSIONS = {}           # (real path, file identity) -> msolve_version: one probe per binary file per process


def _version_of(path, ident):
    key = (path, ident)
    if key not in _VERSIONS:
        _VERSIONS[key] = msolve_version(path)
    return _VERSIONS[key]


def _rss_kb(pid):
    """Resident memory of a process in kB (VmRSS), None if it cannot be read (ended, or not Linux)."""
    try:
        with open("/proc/%d/status" % pid) as fh:
            for ln in fh:
                if ln.startswith("VmRSS:"):
                    return int(ln.split()[1])
    except (OSError, ValueError, IndexError):
        return None
    return None


def _hash_file(path):
    """sha256 of a file (hex), read in blocks; None if it cannot be read."""
    h = hashlib.sha256()
    try:
        with open(path, "rb") as fh:
            for block in iter(lambda: fh.read(1 << 20), b""):
                h.update(block)
    except OSError:
        return None
    return h.hexdigest()


# ---------------------------------------------------------------------------------------------------------------------
# which msolve: the machine's master build, admitted by the master suite (the user, 25 Nov: master for every run)
# ---------------------------------------------------------------------------------------------------------------------

REGISTRY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "msolve_passes.jsonl")
REGISTRY_ENV = "QSLIB_MSOLVE_REGISTRY"   # one more registry file, read besides REGISTRY (tests; a pass not yet committed)
PREFIX_ENV = "MSOLVE_PREFIX"             # where the builds are installed (default ~/opt), as in the cluster drivers
FINGERPRINT_LIBS = ("libneogb", "libmsolve", "libflint", "libgmp", "libmpfr")   # the libraries that compute
SUITE_COMMAND = "python -m qslib.msolve suite --test %s"


class BuildError(ValueError):
    """No msolve build may be used: none is installed for this machine, or the build has no pass of the master suite
    for its current binary and libraries (qslib/msolve_passes.jsonl)."""


@functools.lru_cache(maxsize=None)
def cpu_type() -> str:
    """'znver4', 'spr' or 'v3': the build type of this CPU, decided as swarm/ORCH/cluster/shell_job.sbatch decides
    it (AMD with avx512f; Intel with avx512ifma and amx_tile; anything else v3).  Read once per process (a read of
    /proc/cpuinfo took 9 ms on a 448-thread node, and every default run_msolve() asks)."""
    try:
        with open("/proc/cpuinfo", encoding="utf-8", errors="replace") as fh:
            info = fh.read()
    except OSError:
        return "v3"
    flags = set()
    for ln in info.split("\n"):
        if ln.startswith("flags"):
            flags = set(ln.partition(":")[2].split())
            break
    if "AuthenticAMD" in info and "avx512f" in flags:
        return "znver4"
    if "GenuineIntel" in info and {"avx512ifma", "amx_tile"} <= flags:
        return "spr"
    return "v3"


@functools.lru_cache(maxsize=None)
def cpu_model() -> str:
    """The first 'model name' of /proc/cpuinfo ('' if unknown); read once per process."""
    try:
        with open("/proc/cpuinfo", encoding="utf-8", errors="replace") as fh:
            for ln in fh:
                if ln.startswith("model name"):
                    return ln.partition(":")[2].strip()
    except OSError:
        pass
    return ""


def master_candidates() -> list:
    """Where this machine's msolve master build is looked for, in this order: <prefix>/msolve-master-<cpu_type>
    (the cluster builds, swarm/M84/cluster/build_master.sh) and <prefix>/msolve-master-ws (the workstation build,
    swarm/M91/build_master_ws.sh); prefix = $MSOLVE_PREFIX or ~/opt."""
    prefix = os.environ.get(PREFIX_ENV) or os.path.join(os.path.expanduser("~"), "opt")
    return [os.path.join(prefix, "msolve-master-%s" % b, "bin", "msolve") for b in (cpu_type(), "ws")]


_IDENTITIES = {}         # (real path, file identity, LD_LIBRARY_PATH) -> (library stats, identity)


def _ldd(path):
    """{soname: resolved path} of the shared libraries the loader picks for `path` now; {} for a static binary or a
    script; None if ldd cannot tell."""
    out = _capture(["ldd", path], env=dict(os.environ, OMP_NUM_THREADS="1"))
    if out is None:
        return None
    if "not a dynamic executable" in out:
        return {}
    libs = {}
    for ln in out.split("\n"):
        name, arrow, rest = ln.strip().partition(" => ")
        if arrow:
            target = rest.split(" (")[0].strip()
            if target == "not found":
                return None
            libs[name] = target
    return libs


def build_identity(executable):
    """Identity of an msolve binary as it would run now: {'path', 'sha256', 'libs': {soname: sha256},
    'fingerprint'}.  'libs' are the shared libraries that carry the computation (FINGERPRINT_LIBS: msolve's own
    libneogb / libmsolve, flint, gmp, mpfr) as the dynamic loader resolves them in this environment (ldd; an
    LD_LIBRARY_PATH can swap them under an unchanged binary: the 0.11.0 package and master both ship
    libneogb.so.4).  fingerprint = sha256 of the binary's and these libraries' hashes (not of their paths).
    None if the binary or a library cannot be read, or ldd fails.  Cached per process (binary file, LD_LIBRARY_PATH;
    recomputed when one of the libraries changes on disk)."""
    path = _resolve(executable) if executable else None
    ident = _file_id(path) if path else None
    if ident is None:
        return None
    key = (path, ident, os.environ.get("LD_LIBRARY_PATH", ""))
    hit = _IDENTITIES.get(key)
    if hit is not None and all(_file_id(p) == s for p, s in hit[0]):
        return hit[1]
    libs = _ldd(path)
    if libs is None:
        return None
    chosen, stats = {}, []
    for soname, lib in sorted(libs.items()):
        if soname.split(".so")[0] in FINGERPRINT_LIBS:
            real = os.path.realpath(lib)
            sha = _hash_file(real)
            if sha is None:
                return None
            chosen[soname] = sha
            stats.append((real, _file_id(real)))
    sha = _hash_file(path)
    if sha is None:
        return None
    fp = hashlib.sha256(json_dumps({"sha256": sha, "libs": chosen}).encode()).hexdigest()
    identity = {"path": path, "sha256": sha, "libs": chosen, "fingerprint": fp}
    _IDENTITIES[key] = (tuple(stats), identity)
    return identity


def json_dumps(obj) -> str:
    """Canonical JSON (sorted keys, no spaces): what fingerprints and registry lines are made of."""
    import json
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def suite_passes() -> list:
    """The passes of the master suite: the JSON lines of REGISTRY (qslib/msolve_passes.jsonl) and of the file named by
    $QSLIB_MSOLVE_REGISTRY, if set.  Lines that are not JSON objects are skipped."""
    import json
    out = []
    for f in (REGISTRY, os.environ.get(REGISTRY_ENV)):
        if not f:
            continue
        try:
            with open(f, encoding="utf-8") as fh:
                lines = fh.read().split("\n")
        except OSError:
            continue
        for ln in lines:
            try:
                rec = json.loads(ln)
            except ValueError:
                continue
            if isinstance(rec, dict):
                out.append(rec)
    return out


def suite_pass(executable):
    """The registry entry of the master suite that admits this binary with its current libraries (same
    fingerprint, result PASS), or None."""
    ident = build_identity(executable)
    if ident is None:
        return None
    for rec in suite_passes():
        if rec.get("result") == "PASS" and rec.get("fingerprint") == ident["fingerprint"]:
            return rec
    return None


def _not_admitted(path, why):
    ident = build_identity(path)
    what = ("sha256 %s, libraries %s" % (ident["sha256"][:16], ", ".join(sorted(ident["libs"])) or "none")
            if ident else "its identity cannot be read (ldd)")
    return BuildError("msolve %s (%s) %s. Run the master suite on this machine first: %s (a few minutes; on PASS "
                      "it records the binary in qslib/msolve_passes.jsonl). msolve 0.11.0 is run only when named "
                      "explicitly (executable=...)." % (display_path(path), what, why, SUITE_COMMAND % display_path(path)))


def default_executable() -> str:
    """The msolve this machine runs by default: its master build (master_candidates()) with a pass of the master
    suite.  BuildError if there is none, or if the build has no pass for its current binary and libraries."""
    found = [c for c in master_candidates() if os.path.isfile(c) and os.access(c, os.X_OK)]
    if not found:
        raise BuildError("no msolve master build for this machine (looked for %s). Build it (cluster: "
                         "swarm/M84/cluster/build_master.sh; workstation: swarm/M91/build_master_ws.sh), then run the "
                         "master suite (%s)." % (", ".join(display_path(c) for c in master_candidates()),
                                                 SUITE_COMMAND % "<binary>"))
    for c in found:
        if suite_pass(c):
            return os.path.realpath(c)
    raise _not_admitted(os.path.realpath(found[0]), "has no pass of the master suite")


def admit(executable) -> str:
    """The real path of an explicitly named msolve if it may be run: a build with a pass of the master suite, or the
    0.11.0 release (the suite's reference; its help text has no --elim-drl).  BuildError otherwise."""
    path = _resolve(executable)
    if path is None:
        raise BuildError("msolve executable %r not found" % (executable,))
    if suite_pass(path):
        return path
    if _version_of(path, _file_id(path)) == "0.11.0":
        return path
    raise _not_admitted(path, "is not the 0.11.0 release and has no pass of the master suite")


def run_msolve(input_path, output_path=None, *, timeout: float, mode: str = "g2", threads: int = 1, elim: int = 0,
               param: int = 0, max_pairs: int = 0, linalg: int | None = None, verbose: int = 0, lint: bool = True,
               cores: str | None = None, log_path=None, executable: str | None = None, extra_args=(),
               elim_drl: int | None = None, require_pass: bool = True, max_rss_gb: float | None = None) -> Run:
    """Run msolve on an input file and parse its output.  Returns a Run; never raises for a failed run.

    timeout   : seconds, REQUIRED (msolve can spin for ever, e.g. under a memory limit).  On expiry the process group
                is killed and the answer is NO_ANSWER.
    mode      : 'g2' reduced Groebner basis (`-g 2`), 'g1' leading ideal (`-g 1`), 'solve' (no `-g`).
    threads   : `-t`; OMP_NUM_THREADS is set to it for the child in every case (without it msolve segfaults or spins
                under `ulimit -v`).  OMP_WAIT_POLICY is PASSIVE for the child unless the caller's environment sets
                it (idle OpenMP threads of master spin otherwise: 12x slower at 16 threads on AMD, M88/W11H3T).
    elim      : `-e k` (eliminate the first k variables); param: `-P` (solve mode); max_pairs: `-m` (same basis,
                less memory); linalg: `-l` (2 exact sparse, the default; 44 probabilistic); verbose: `-v`.
    elim_drl  : `--elim-drl k` (0, 1 or 2), development builds only (msolve master; ValueError for 0.11.0, which
                lacks the option, and without `elim`).  Master's DEFAULT is 2 (a DRL basis first, then the
                elimination order through a tracer) whenever there are at least as many equations as variables and
                more than one eliminated variable, so a master `-e` run is not the same computation as a 0.11.0 one;
                `elim_drl=0` reproduces 0.11.0's (rounds/R10/algorithms/INFRA.md Sec. 1).  Set it explicitly for
                every `-e` run with master.
    lint      : lint the input first (default); an input with errors is NOT run and gives NO_ANSWER.
    cores     : CPU list for `taskset -c` (e.g. '0-3'); None: inherit the caller's affinity.
    output_path: default `<input>.out`; an existing file is removed first, so that a stale answer cannot be read.
    log_path  : file for msolve's messages (stdout and stderr; at most 50 MB are written).  The tail of the messages
                is kept in the Run in every case.
    executable: None (default): this machine's msolve master build with a pass of the master suite
                (default_executable(); BuildError, a ValueError, if there is none).  Or a name on PATH or a path:
                run only if it has a pass of the suite or is the 0.11.0 release (admit()); BuildError otherwise.
                The Run records the binary resolved (executable_path) and the input's sha256 (input_sha256);
                Run.version and Run.summary() name the build.
    require_pass: False skips that check for an explicit executable (the master suite itself, tests with stubs).
    max_rss_gb: a cap on msolve's resident memory (read from /proc every 50 ms at most): above it the process group
                is killed and the answer is NO_ANSWER ('memory cap').  A guard for runs that share a machine (the
                master suite keeps the sum of its caps within its budget); not a substitute for `swarm/sw run`.
    The answer is NO_ANSWER unless msolve exits with status 0 before the timeout and the output is complete."""
    if mode not in ("g1", "g2", "solve"):
        raise ValueError("mode must be 'g1', 'g2' or 'solve'")
    if not timeout or timeout <= 0:
        raise ValueError("a positive timeout is required")
    if max_rss_gb is not None and not max_rss_gb > 0:
        raise ValueError("max_rss_gb must be positive")
    input_path = os.fspath(input_path)
    output_path = input_path + ".out" if output_path is None else os.fspath(output_path)
    threads = int(threads)
    rl = resource.getrlimit(resource.RLIMIT_AS)
    rlimit = tuple(-1 if v == resource.RLIM_INFINITY else int(v) for v in rl)
    prob = linalg in (42, 44)
    if executable is None:
        exe_path = executable = default_executable()
    elif require_pass:
        exe_path = admit(executable)
    else:
        exe_path = _resolve(executable)
    exe_id = _file_id(exe_path) if exe_path else None
    if elim_drl is not None:
        if elim_drl not in (0, 1, 2) or isinstance(elim_drl, bool):
            raise ValueError("elim_drl must be 0, 1 or 2")
        if not elim:
            raise ValueError("elim_drl acts on -e runs only: give elim=k as well")
        build = _version_of(exe_path, exe_id) if exe_path and exe_id else None
        if build != "0.11.0+dev":
            raise ValueError("--elim-drl exists only in development builds of msolve (master); %s is %s"
                             % (executable, build or "not a runnable msolve"))
    sha = None

    wait_policy = os.environ.get("OMP_WAIT_POLICY") or "PASSIVE"

    def record(answer, cmd=(), rc=None, timed_out=False, seconds=0.0, rss=None, tail="", rep=None, cpu=None):
        return Run(answer, tuple(cmd), rc, timed_out, seconds, rss, rlimit, threads, output_path, tail, rep, prob,
                   sha, exe_path, exe_id or (), wait_policy, cpu)

    if os.path.exists(output_path):
        os.remove(output_path)
    rep = None
    if lint:
        try:
            with open(input_path, "rb") as fh:
                data = fh.read()
        except OSError as e:          # as lint_file: a file that cannot be read is a 'header' error
            rep = LintReport(path=input_path)
            rep.add("header", None, "cannot read the file: %s" % e.strerror)
        else:
            sha = hashlib.sha256(data).hexdigest()
            rep = lint_text(data.decode("utf-8", "replace"), input_path)
            del data
        if not rep.ok:
            return record(_no("input rejected by the linter: " + rep.summary(), mode), rep=rep)
    else:
        sha = _hash_file(input_path)
    cmd = []
    if cores:
        cmd += ["taskset", "-c", str(cores)]
    cmd += [executable, "-f", input_path, "-o", output_path, "-t", str(threads)]
    if mode != "solve":
        cmd += ["-g", "1" if mode == "g1" else "2"]
    if elim:
        cmd += ["-e", str(int(elim))]
    if elim_drl is not None:
        cmd += ["--elim-drl", str(int(elim_drl))]
    if param:
        cmd += ["-P", str(int(param))]
    if max_pairs:
        cmd += ["-m", str(int(max_pairs))]
    if linalg is not None:
        cmd += ["-l", str(int(linalg))]
    if verbose:
        cmd += ["-v", str(int(verbose))]
    cmd += [str(a) for a in extra_args]
    # OMP_WAIT_POLICY=PASSIVE unless the caller set a policy: with the default (active) policy master's OpenMP threads
    # spin, and at 16 threads on an AMD v3 node the pair update took 84 % of a 51 s run that took 4.3 s with PASSIVE
    # (M88/W11H3T, rounds/R11/JOBS.md); 0.11.0 and the answers are unaffected
    env = dict(os.environ, OMP_NUM_THREADS=str(threads), OMP_WAIT_POLICY=wait_policy)
    logf = open(os.fspath(log_path), "wb") if log_path is not None else None
    t0 = time.monotonic()
    tail, nlog = b"", 0
    try:
        try:
            proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    env=env, start_new_session=True)
        except OSError as e:
            return record(_no("cannot start %s: %s" % (cmd[0], e.strerror), mode), cmd, rep=rep)
        # msolve's messages come through a pipe that is drained here: a run that floods stderr (a spinning msolve
        # can print 25 MB per second) then costs no disk space; only the tail and at most LOG_LIMIT bytes are kept
        fd = proc.stdout.fileno()
        os.set_blocking(fd, False)
        deadline = t0 + timeout
        timed_out, open_, nap = False, True, 0.002
        cap_kb, mem_killed, peak_seen = (max_rss_gb * 2**20 if max_rss_gb else None), False, 0

        def drain():
            nonlocal tail, nlog, open_
            try:
                chunk = os.read(fd, 1 << 16)
            except BlockingIOError:
                return False
            if not chunk:
                open_ = False
                return False
            tail = (tail + chunk)[-800:]
            if logf is not None and nlog < LOG_LIMIT:
                logf.write(chunk[:LOG_LIMIT - nlog])
            nlog += len(chunk)
            return True

        while True:
            if open_:
                if select.select([fd], [], [], nap)[0]:
                    drain()
                    nap = 0.002
            else:
                time.sleep(nap)
            pid, status, ru = os.wait4(proc.pid, os.WNOHANG)
            if pid:
                break
            if cap_kb is not None:
                rss = _rss_kb(proc.pid)
                peak_seen = max(peak_seen, rss or 0)
                if rss is not None and rss > cap_kb:
                    mem_killed = True
            if mem_killed or time.monotonic() >= deadline:
                timed_out = not mem_killed
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                pid, status, ru = os.wait4(proc.pid, 0)
                break
            nap = min(0.05, nap * 1.5)
        rc = os.waitstatus_to_exitcode(status)
        proc.returncode = rc                      # the child has been reaped here, not by Popen
        seconds = time.monotonic() - t0
        for _ in range(64):                       # what is left in the pipe (bounded: at most 4 MB)
            if not (open_ and drain()):
                break
        proc.stdout.close()
        tail = tail.decode("utf-8", "replace")
    finally:
        if logf is not None:
            logf.close()
    if mem_killed:
        ans = _no("memory cap: resident %.2f GB above max_rss_gb %.2f (killed)" % (peak_seen / 2**20, max_rss_gb), mode)
    elif timed_out:
        ans = _no("timeout after %.0f s (killed)" % timeout, mode)
    elif rc != 0:
        if rc < 0:
            try:
                signame = signal.Signals(-rc).name
            except ValueError:                    # real-time signals have no name
                signame = "signal %d" % -rc
            why = "killed by signal %d (%s)" % (-rc, signame)
        else:
            why = "exit status %d" % rc
        ans = _no(why, mode)
    else:
        ans = read_answer(output_path, mode)
    return record(ans, cmd, rc, timed_out, seconds, int(ru.ru_maxrss), tail, rep, ru.ru_utime + ru.ru_stime)


# ---------------------------------------------------------------------------------------------------------------------
# F4 profile of an msolve -v 2 log
# ---------------------------------------------------------------------------------------------------------------------

_F4ROW = re.compile(r"\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+) x (\d+)\s+([\d.]+)%\s+(\d+) new\s+(\d+) zero\s+([\d.]+) \|"
                    r"\s*([\d.]+)")
_MARKER = "== segment"
_MARKER_RE = re.compile(r"== segment (\d+):\s*(\S+)")
_OVERALL = re.compile(r"msolve overall time\s+([\d.]+) sec \(elapsed\) / ([\d.]+) sec \(cpu\)")


@dataclasses.dataclass
class F4Segment:
    """One segment of an msolve `-v 2` log, or the totals of several (F4Profile.totals()).

    A segment is the part of the log after a marker line "== segment N: launch|restore on <host> <date>" (written by
    the checkpointing driver swarm/M84/cluster/msolve_ckpt.sbatch: 'launch' starts F4 afresh, 'restore' continues the
    F4 table of a DMTCP image and repeats the rounds between that image and the kill), or the part before any marker.
    Fields: index N and kind ('launch', 'restore', the word as written; None for the part before any marker), the
    marker text; the sums over the F4 rounds of the table (rounds; pairs selected; new elements; zero reductions; real
    and CPU time, at the log's 0.01 s resolution); the highest degree of pairs selected (max_degree: the closing degree
    of a finished run); the largest matrix (rows, cols, degree, the segment's F4 real time at that round; by
    rows x cols); the pair list after the last round and its maximum; finished: msolve printed its final line
    'msolve overall time' (whose elapsed and CPU seconds are kept); glued: the marker followed a cut log line on the
    same line (the driver before 26 Nov; such a cut line is read as a round only if it is complete)."""
    index: int | None = None
    kind: str | None = None
    marker: str = ""
    rounds: int = 0
    pairs_selected: int = 0
    new: int = 0
    zero: int = 0
    f4_real: float = 0.0
    f4_cpu: float = 0.0
    max_degree: int = 0
    largest: tuple | None = None
    pairs_end: int = 0
    pairs_max: int = 0
    finished: bool = False
    elapsed: float | None = None
    cpu: float | None = None
    glued: bool = False

    def line(self) -> str:
        """One line: '<rounds> rounds, <pairs> pairs selected, <new> new, <zero> zero reductions, F4 real <s> s, cpu
        <s> s, max degree <d>' (the format of swarm/M88/cluster/f4prof.py's totals line)."""
        return ("%d rounds, %d pairs selected, %d new, %d zero reductions, F4 real %.1f s, cpu %.1f s, max degree %d"
                % (self.rounds, self.pairs_selected, self.new, self.zero, self.f4_real, self.f4_cpu, self.max_degree))


@dataclasses.dataclass
class F4Profile:
    """The F4 profile of an msolve `-v 2` log (f4_profile): its segments (F4Segment, in log order), the rows of the
    binned table (dicts: segment, t_end, rounds, dmin, dmax, sel, pairs_end, pairs_max, mat, new, zero), msolve's
    closing lines (tail: 'Grobner basis has', 'No solution', 'reduce final basis', the TIMINGS and COMPUTATIONAL DATA
    blocks), the bin width in seconds and the path (None for lines given directly).
    current: the segments of the computation the log ends with (from its last fresh start on: the last 'launch', or
    the part before any marker); totals(): their sums; finished: the last segment printed msolve's final times;
    text(): the table as swarm/M88/cluster/f4prof.py prints it, with a line per segment."""
    path: str | None
    segments: list
    bins: list
    tail: list
    bin_seconds: float

    @property
    def current(self) -> list:
        """The segments of the computation the log ends with: from the last fresh start on (a 'launch' marker or the
        part before any marker); a 'restore' continues the segment before it.  [] for a log without F4 rounds."""
        start = 0
        for i, s in enumerate(self.segments):
            if s.kind != "restore":
                start = i
        return self.segments[start:]

    @property
    def finished(self) -> bool:
        """True if the log's last segment printed msolve's final times ('msolve overall time')."""
        return bool(self.segments) and self.segments[-1].finished

    def totals(self) -> F4Segment:
        """The current computation's totals as an F4Segment (index and kind of its first segment): sums of rounds,
        pairs, new elements, zero reductions and F4 times over `current` (upper bounds when a restore is among them: it
        repeats the rounds between its image and the kill), the highest degree, the largest matrix (its time is the
        F4 real time since the fresh start), finished / elapsed / cpu of the last segment."""
        cur = self.current
        if not cur:
            return F4Segment()
        t = F4Segment(index=cur[0].index, kind=cur[0].kind, marker=cur[0].marker)
        t0 = 0.0
        for s in cur:
            t.rounds += s.rounds
            t.pairs_selected += s.pairs_selected
            t.new += s.new
            t.zero += s.zero
            t.max_degree = max(t.max_degree, s.max_degree)
            if s.largest and (t.largest is None or s.largest[0] * s.largest[1] > t.largest[0] * t.largest[1]):
                t.largest = (s.largest[0], s.largest[1], s.largest[2], t0 + s.largest[3])
            t0 += s.f4_real
            t.f4_real += s.f4_real
            t.f4_cpu += s.f4_cpu
            t.glued = t.glued or s.glued
        last = cur[-1]
        t.pairs_end, t.pairs_max = last.pairs_end, max(s.pairs_max for s in cur)
        t.finished, t.elapsed, t.cpu = last.finished, last.elapsed, last.cpu
        return t

    def text(self) -> str:
        """The profile as text: the binned table (a new bin at every new maximal degree and at every segment), a line
        per segment when there are markers, the totals of the current computation (the line 'totals: ...' in the
        format of swarm/M88/cluster/f4prof.py), the largest matrix and msolve's closing lines."""
        name = os.path.basename(self.path) if self.path else "the log"
        out = ["F4 profile of %s (bins of %.0f s of F4 real time; a new bin at each new maximal degree and at each "
               "segment)" % (name, self.bin_seconds),
               "%9s %7s  %-7s %9s %9s %9s %19s %8s %8s" % ("t_real", "rounds", "deg", "sel", "pairs", "pairs_mx",
                                                           "largest matrix", "new", "zero")]
        seg = None
        for b in self.bins:
            if b["segment"] is not seg:
                seg = b["segment"]
                if seg.marker:
                    out.append("# " + seg.marker)
            out.append("%9.0f %7d  %3d-%-3d %9d %9d %9d %8d x %-8d %8d %8d" % (
                b["t_end"], b["rounds"], b["dmin"], b["dmax"], b["sel"], b["pairs_end"], b["pairs_max"], b["mat"][0],
                b["mat"][1], b["new"], b["zero"]))
        marked = [s for s in self.segments if s.marker]
        for s in marked:
            out.append("segment %s (%s%s): %s%s%s" % (
                s.index, s.kind, ", after a cut line" if s.glued else "", s.line(),
                ", largest matrix %d x %d at degree %d" % s.largest[:3] if s.largest else "",
                ", finished" if s.finished else ""))
        t = self.totals()
        cur = self.current
        scope = ""
        if marked:
            scope = " (segments %s-%s: the last fresh start%s)" % (
                cur[0].index, cur[-1].index, " and its restores; sums over restores repeat rounds" if len(cur) > 1
                else "") if cur else ""
        out.append("totals: %s%s" % (t.line(), scope))
        if t.largest:
            out.append("largest matrix: %d x %d at degree %d, F4 real time %.0f s" % t.largest)
        out.extend(self.tail[:60])
        return "\n".join(out)


def f4_profile(log, bin_seconds: float = 1800.0) -> F4Profile:
    """Read an msolve `-v 2` log (a path, or an iterable of lines) into an F4Profile.

    Reads the F4 table's rows (degree, pairs selected, pair list, matrix rows x columns, density, new, zero, real and
    CPU seconds of the round), the segment markers of the checkpointing driver ('== segment N: launch|restore ...')
    anywhere in a line (a killed msolve leaves its block-buffered log cut inside a line, and the driver before 26 Nov
    appended its marker to that cut line), msolve's closing lines and its final 'msolve overall time'.  Totals are kept
    per segment, so that a fresh start is not added to the computation before it (F4Profile.totals()).  Bins of
    `bin_seconds` of F4 real time (a new bin also at each new maximal degree and at each segment) for text().
    Evidence level: a measurement (what the log says); the log's times have 0.01 s resolution per round.  Does NOT
    check that the log belongs to one input or one command (the driver refuses another command in a directory), and a
    cut last row may be read with a cut number."""
    path = None
    if isinstance(log, (str, os.PathLike)):
        path = os.fspath(log)
        with open(path, errors="replace") as fh:
            lines = fh.read().split("\n")
    else:
        lines = log
    segments, bins, tail = [], [], []
    seg = F4Segment()
    state = {"t": 0.0, "maxdeg": 0, "cur": None, "in_tail": False}

    def close_bin():
        if state["cur"] is not None:
            bins.append(state["cur"])
        state["cur"] = None

    def add_row(m):
        d, sel, pairs, r, c, _dens, new, zero, tr, tc = m.groups()
        d, sel, pairs, r, c, new, zero, tr, tc = (int(d), int(sel), int(pairs), int(r), int(c), int(new), int(zero),
                                                  float(tr), float(tc))
        seg.rounds += 1
        seg.pairs_selected += sel
        seg.new += new
        seg.zero += zero
        seg.f4_real += tr
        seg.f4_cpu += tc
        seg.pairs_end = pairs
        seg.pairs_max = max(seg.pairs_max, pairs)
        if seg.largest is None or r * c > seg.largest[0] * seg.largest[1]:
            seg.largest = (r, c, d, seg.f4_real)
        seg.max_degree = max(seg.max_degree, d)
        state["t"] += tr
        newmax = d > state["maxdeg"]
        state["maxdeg"] = max(state["maxdeg"], d)
        cur = state["cur"]
        if cur is None or newmax or state["t"] - cur["t_start"] >= bin_seconds:
            close_bin()
            cur = state["cur"] = dict(segment=seg, t_start=state["t"] - tr, t_end=0.0, rounds=0, dmin=d, dmax=d, sel=0,
                                      pairs_end=0, pairs_max=0, mat=(0, 0), new=0, zero=0)
        cur["t_end"] = state["t"]
        cur["rounds"] += 1
        cur["dmin"], cur["dmax"] = min(cur["dmin"], d), max(cur["dmax"], d)
        cur["sel"] += sel
        cur["pairs_end"], cur["pairs_max"] = pairs, max(cur["pairs_max"], pairs)
        if r * c > cur["mat"][0] * cur["mat"][1]:
            cur["mat"] = (r, c)
        cur["new"] += new
        cur["zero"] += zero

    for raw in lines:
        line = raw.rstrip("\n")
        k = line.find(_MARKER)
        if k >= 0:
            prefix = line[:k]
            m = _F4ROW.match(prefix)
            if m and prefix[m.end():].strip() == "" and prefix[m.end():] != "":   # a complete row before the marker
                add_row(m)
            close_bin()
            if seg.rounds or seg.finished or seg.marker:
                segments.append(seg)
            text = line[k:].strip()
            mm = _MARKER_RE.match(text)
            seg = F4Segment(index=int(mm.group(1)) if mm else None, kind=mm.group(2) if mm else None, marker=text,
                            glued=bool(prefix.strip()))
            if seg.kind != "restore":
                state["t"], state["maxdeg"] = 0.0, 0
            state["in_tail"] = False
            continue
        if "TIMINGS" in line or "COMPUTATIONAL DATA" in line:
            state["in_tail"] = True
        if state["in_tail"] or line.startswith("msolve overall time"):
            if line.strip():
                tail.append(line.rstrip())
            m = _OVERALL.search(line)
            if m:
                seg.finished, seg.elapsed, seg.cpu = True, float(m.group(1)), float(m.group(2))
                state["in_tail"] = False
            continue
        if line.startswith(("Grobner basis has", "No solution", "reduce final basis")):
            tail.append(line.rstrip())
            continue
        m = _F4ROW.match(line)
        if m:
            add_row(m)
    close_bin()
    if seg.rounds or seg.finished or seg.marker:
        segments.append(seg)
    return F4Profile(path, segments, bins, tail, float(bin_seconds))


# ---------------------------------------------------------------------------------------------------------------------
# command line
# ---------------------------------------------------------------------------------------------------------------------

def _run_report(args) -> int:
    """`run` subcommand: run msolve on one input and print a fixed block (used by qslib/cluster/gen_solve.sh)."""
    path = args.file
    out = args.out or path + ".out"
    try:
        with open(path, "rb") as fh:
            data = fh.read()
        ident = "sha256 %s, %d bytes" % (hashlib.sha256(data).hexdigest()[:16], len(data))
    except OSError as e:
        ident = "unreadable (%s)" % e.strerror
    try:
        run = run_msolve(path, out, timeout=args.timeout, mode=args.mode, threads=args.threads, elim=args.elim,
                         param=args.param, max_pairs=args.pairs, linalg=args.linalg, verbose=args.verbose,
                         lint=not args.no_lint, log_path=args.log, executable=args.msolve,
                         extra_args=args.extra.split(), elim_drl=args.elim_drl)
    except ValueError as e:           # an option the binary cannot take (--elim-drl with 0.11.0): not run
        print("== target %s: %s" % (path, ident))
        print("   cmd: (not run)")
        print("   answer: NO ANSWER (refused: %s)" % e)
        return 3
    rep, a = run.lint, run.answer
    print("== target %s: %s" % (path, ident))
    if rep is not None:
        print("   input: %d variables, characteristic %s, %d polynomials; lint %s" % (
            len(rep.variables), rep.char, rep.n_polys, rep.summary()))
        for i in rep.issues:
            if i.level == ERROR:
                print("      %s%s: %s" % (i.code, "" if i.poly is None else " (polynomial %d)" % i.poly, i.message[:160]))
    print("   cmd: %s" % (" ".join(run.command) or "(not run)"))
    print("   msolve: %s %s" % (run.version or "unknown",
                                display_path(run.executable_path) if run.executable_path else "(not found)"))
    print("   rc=%s seconds=%.1f maxrss_kb=%s timed_out=%d timeout=%gs omp_num_threads=%d rlimit_as=%s "
          "omp_wait_policy=%s" % (run.returncode, run.seconds, run.max_rss_kb, run.timed_out, args.timeout,
                                  run.omp_num_threads, "unlimited" if run.rlimit_as[0] < 0 else run.rlimit_as[0],
                                  run.omp_wait_policy))
    if not a.ok:
        print("   answer: NO ANSWER (%s)" % a.reason)
        if run.stderr_tail.strip():
            print("   last messages: %s" % " | ".join(run.stderr_tail.strip().split("\n")[-3:])[:300])
        return 3
    if a.mode in ("g1", "g2"):
        what = "%s (%d elements, mode %s%s)" % (a.status.upper(), len(a.basis), a.mode,
                                                ", eliminating %d" % a.eliminated if a.eliminated else "")
        head = "[" + ", ".join(a.basis)
    else:
        what = "%s (solve mode, dimension %s, degree %s)" % (
            a.status.upper(), {-1: "-1 (no solution)", 0: "0", 1: "> 0"}[a.dimension], a.degree)
        with open(out, encoding="utf-8", errors="replace") as fh:
            head = " ".join(fh.read(args.head + 200).split())
    if run.probabilistic and a.status != UNIT:
        what += " [probabilistic linear algebra: a non-unit answer is not sound]"
    print("   answer: %s" % what)
    print("   head: %s%s" % (head[:args.head], " ..." if len(head) > args.head else "]:" if a.mode != "solve" else ""))
    return 0


def _parse_wspec(text):
    """'v=k,w=m' -> {'v': k, 'w': m} (command line of `reweight`)."""
    out = {}
    for item in filter(None, (x.strip() for x in text.split(","))):
        v, sep, k = item.partition("=")
        if not sep or not k.strip().isdigit():
            raise ValueError("--w takes v=k,... with positive integers k: %r" % item)
        out[v.strip()] = int(k)
    return out


def _weights_report(args) -> int:
    """`weights` subcommand: the weights read off, the guards, the unknowns' median weight and lambda*."""
    from . import weights as W
    try:
        parsed, sha = W.read_input(args.file)
    except (OSError, ValueError) as e:
        print("cannot read %s: %s" % (args.file, e))
        return 3
    names = list(parsed.variables)
    par = [v for v in args.par.split(",") if v]
    try:
        wts = W.read_weights(parsed)
        found = W.guard_variables(parsed)
        guards = found if args.guard is None else [g for g in args.guard.split(",") if g]
        unk = W.unknown_variables(parsed, par, guards)
        lam = W.lambda_star(parsed, par, guards)
        med = W.median_unknown_weight(parsed, par, guards)
    except ValueError as e:
        print("refused: %s" % e)
        return 3
    print("%s: %d polynomials, %d variables, characteristic %s; sha256 %s" % (
        args.file, len(parsed.polys), len(names), parsed.char, sha))
    print("weights as written (gcd of the exponents): %s" % " ".join("%s:%d" % (v, wts[v]) for v in names))
    print("parameters: %s" % (", ".join(par) or "(none)"))
    if not found:
        print("guards detected: none (no row z^d G - c with z in no other row)")
    for g in found:
        f = parsed.polys[g.row]
        j = names.index(g.name)
        pj = [names.index(v) for v in par]
        print("guard detected: %s, row %d (0-based), weight %d; the row: %d terms, parameter degree %d, unknown "
              "degree %d" % (g.name, g.row, g.weight, len(f), max(sum(e[i] for i in pj) for e in f),
                             max(sum(x for i, x in enumerate(e) if i != j and i not in pj) for e in f)))
    if args.guard is not None:
        print("guards as given: %s" % ", ".join(guards))
    print("unknowns: %s; median (low) weight %s" % (" ".join("%s:%d" % (v, wts[v]) for v in unk) or "(none)", med))
    print("lambda* = %s (%.3g), set by rows %s%s; K = ceil(lambda*) = %d; lambda_c values %s" % (
        lam.value, float(lam.value), list(lam.rows[:12]), " ..." if len(lam.rows) > 12 else "", lam.K,
        sorted({str(x) for x in lam.per_row.values()}, key=Fraction)))
    return 0


def _reweight_report(args) -> int:
    """`reweight` subcommand: write the Kummer image of an input and print both sha256."""
    from . import weights as W
    try:
        wspec = _parse_wspec(args.w)
        if not wspec and args.guards is None:
            raise ValueError("nothing to do: give --w v=k,... and/or --guards g")
        parsed, sha = W.read_input(args.file)
        found = W.guard_variables(parsed)
        info = W.reweight(args.file, args.out, wspec, guard_weight=args.guards)
    except (OSError, ValueError) as e:
        print("refused: %s" % e)
        return 3
    subst = ["%s -> %s^%d" % (v, v, k) for v, k in wspec.items()]
    if args.guards is not None:
        subst += ["%s^%d -> %s^%d (guard, row %d)" % (g.name, g.weight, g.name, args.guards, g.row) for g in found]
    rep = lint_file(args.out)
    print("in:  %s sha256 %s" % (args.file, sha))
    print("out: %s sha256 %s (%d polynomials, %d bytes; lint %s)" % (args.out, info.sha256, info.n_polys, info.nbytes,
                                                                     rep.summary()))
    print("substitution: %s" % "; ".join(subst))
    print("a [1], membership and contractions of polynomials free of %s are those of the input; bases, leading "
          "ideals and vdim are the weighted ideal's (qslib/README.md, Weighted inputs)" % ", ".join(
              sorted(set(wspec) | ({g.name for g in found} if args.guards is not None else set()))))
    return 0 if rep.ok else 3


def _main(argv=None) -> int:
    """lint FILE... : one line per file that is not clean, then a summary; exit status 1 if any file has an error.
    answer FILE [--mode M] : print the status of an msolve output; exit status 0 (unit or basis / solutions) or 3
    (NO ANSWER).
    run FILE --timeout S [...] : lint, run msolve, print identity, command, build and binary, exit status, time, peak
    memory and the head of the answer; exit status 0 (answer) or 3 (NO ANSWER).
    version [--msolve EXE] : print the build ('0.11.0', '0.11.0+dev') and the resolved binary ($HOME as ~), as the
    header of qslib/cluster/gen_solve.sh shows it (default: this machine's master build); exit status 0, or 3 if
    msolve cannot be run or may not run (a second line says why).
    which [--msolve EXE] : print the absolute path of the msolve that runs: the machine's master build with a pass of
    the master suite (or EXE if it has a pass or is the 0.11.0 release); exit status 3 and the reason otherwise.
    suite [...] : the master suite, msolve master against 0.11.0 (qslib/msolve_suite.py; `suite -h`).
    weights FILE --par P1[,P2..] [--guard Z,..] : the weights as written, the guard rows, the unknowns' median weight
    and lambda* (qslib/weights.py); exit status 3 if the file cannot be read or has lint errors.
    reweight IN OUT [--w v=k,..] [--guards g] : write IN with v -> v^k and every detected guard at weight g; prints
    both sha256 and the lint of OUT; exit status 3 if refused.
    profile LOG [--bin S] : the F4 profile of an msolve -v 2 log (segments, totals, the largest matrix)."""
    import argparse
    ap = argparse.ArgumentParser(prog="python -m qslib.msolve", description=_main.__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    pv = sub.add_parser("version", help="print the msolve build and binary")
    pv.add_argument("--msolve", default=None, help="msolve executable (default: this machine's master build)")
    pw = sub.add_parser("which", help="print the path of the msolve that runs (exit status 3 if none may run)")
    pw.add_argument("--msolve", default=None, help="msolve executable (default: this machine's master build)")
    sub.add_parser("suite", help="the master suite: master against 0.11.0 (python -m qslib.msolve suite -h)",
                   add_help=False)
    pl = sub.add_parser("lint", help="check msolve input files against the strict grammar")
    pl.add_argument("files", nargs="+")
    pl.add_argument("-q", "--quiet", action="store_true", help="print only files with errors and the summary")
    pa = sub.add_parser("answer", help="classify an msolve output file")
    pa.add_argument("file")
    pa.add_argument("--mode", choices=["g1", "g2", "solve"], default=None)
    pr = sub.add_parser("run", help="run msolve on one input file with a timeout and report")
    pr.add_argument("file")
    pr.add_argument("--timeout", type=float, required=True, help="seconds (required)")
    pr.add_argument("--out", default=None, help="answer file (default FILE.out)")
    pr.add_argument("--mode", choices=["g1", "g2", "solve"], default="g2")
    pr.add_argument("--threads", type=int, default=1)
    pr.add_argument("--pairs", type=int, default=0, help="msolve -m")
    pr.add_argument("--elim", type=int, default=0, help="msolve -e")
    pr.add_argument("--param", type=int, default=0, help="msolve -P")
    pr.add_argument("--linalg", type=int, default=None, help="msolve -l")
    pr.add_argument("--verbose", type=int, default=0, help="msolve -v")
    pr.add_argument("--log", default=None, help="file for msolve's messages")
    pr.add_argument("--no-lint", action="store_true")
    pr.add_argument("--head", type=int, default=600, help="characters of the answer to print")
    pr.add_argument("--msolve", default=None, help="msolve executable (default: this machine's master build with a "
                    "pass of the master suite; otherwise a suite-passed build or the 0.11.0 release)")
    pr.add_argument("--extra", default="", help="further msolve flags, as one string")
    pr.add_argument("--elim-drl", type=int, default=None, choices=[0, 1, 2],
                    help="msolve --elim-drl (development builds only; refused for 0.11.0)")
    pwt = sub.add_parser("weights", help="weights as written, guard rows, median unknown weight, lambda*")
    pwt.add_argument("file")
    pwt.add_argument("--par", required=True, help="the parameters, comma-separated")
    pwt.add_argument("--guard", default=None, help="the guard variables (default: those detected by their row)")
    prw = sub.add_parser("reweight", help="write the Kummer image v -> v^k of an input")
    prw.add_argument("file")
    prw.add_argument("out")
    prw.add_argument("--w", default="", help="v=k,...: multiply every exponent of v by k")
    prw.add_argument("--guards", type=int, default=None, help="set every detected guard's exponent to this weight")
    ppf = sub.add_parser("profile", help="the F4 profile of an msolve -v 2 log")
    ppf.add_argument("log")
    ppf.add_argument("--bin", type=float, default=1800.0, help="bin width, seconds of F4 real time")
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv[:1] == ["suite"]:
        from . import msolve_suite
        return msolve_suite.main(argv[1:])
    args = ap.parse_args(argv)
    if args.cmd in ("version", "which"):
        refused = None
        try:
            exe = admit(args.msolve) if args.msolve else default_executable()
        except BuildError as e:
            refused = e
            exe = _resolve(args.msolve) if args.msolve else next(
                (os.path.realpath(c) for c in master_candidates() if os.path.isfile(c)), None)
        if args.cmd == "which":
            if refused is not None:
                print("NOT ADMITTED: %s" % refused, file=sys.stderr)
                return 3
            print(exe)
            return 0
        build = _version_of(exe, _file_id(exe)) if exe else None
        print("%s %s" % (build or "unknown", display_path(exe) if exe else "(%s not found)" % (args.msolve or "no "
                                                                                           "master build")))
        if refused is not None:
            print("NOT ADMITTED: %s" % refused)
        return 0 if build and refused is None else 3
    if args.cmd == "run":
        return _run_report(args)
    if args.cmd == "weights":
        return _weights_report(args)
    if args.cmd == "reweight":
        return _reweight_report(args)
    if args.cmd == "profile":
        try:
            prof = f4_profile(args.log, args.bin)
        except OSError as e:
            print("cannot read %s: %s" % (args.log, e.strerror))
            return 3
        print(prof.text())
        return 0
    if args.cmd == "answer":
        a = read_answer(args.file, args.mode)
        if not a.ok:
            print("NO ANSWER: %s" % a.reason)
            return 3
        extra = ""
        if a.mode in ("g1", "g2"):
            extra = " (%d elements, mode %s, characteristic %s)" % (len(a.basis), a.mode, a.char)
        elif a.status == SOLUTIONS:
            extra = " (dimension %s, degree %s)" % ("0" if a.dimension == 0 else "> 0", a.degree)
        print("%s%s" % (a.status.upper(), extra))
        return 0
    nerr = nwarn = 0
    totals = {}
    for f in args.files:
        rep = lint_file(f)
        for c, n in rep.counts.items():
            totals[c] = totals.get(c, 0) + 1
        if rep.errors:
            nerr += 1
        elif rep.counts:
            nwarn += 1
        if rep.errors or (rep.counts and not args.quiet):
            print("%s: %s" % (f, rep.summary()))
            for i in rep.issues:
                if i.level == ERROR or not args.quiet:
                    print("    %s %s%s: %s" % (i.level, i.code, "" if i.poly is None else " (polynomial %d)" % i.poly,
                                               i.message[:200]))
    print("%d files: %d with errors, %d with warnings only, %d clean" % (
        len(args.files), nerr, nwarn, len(args.files) - nerr - nwarn))
    for c in sorted(totals, key=lambda c: (_LEVEL[c] != ERROR, c)):
        print("    %-8s %-24s %d files" % (_LEVEL[c], c, totals[c]))
    return 1 if nerr else 0


if __name__ == "__main__":
    sys.exit(_main())
