"""Weighted msolve inputs (Kummer substitution, knowledge K70): the weights of an input, its guard (Rabinowitsch) rows,
the substitution v -> v^k, and the restriction of a family to a line of its parameters.

msolve has only the DRL order.  Substituting v -> v^k for chosen variables (unknowns, Rabinowitsch guard variables,
parameters) runs F4 in a weighted order, often much more cheaply (M60, M104: 2-20x on planes).  What a weighted
run's answer means (qslib/README.md, "Weighted inputs"): K[v'] is free, hence flat, over K[v] (v = v'^k), so `[1]`,
ideal membership, colon ideals and contractions of polynomials FREE of the substituted variables are unchanged
(fact 7ec0b7a5 for `[1]`); Groebner bases, leading ideals and points are those of the weighted ideal, and vdim is
multiplied by the product of the weights.  Never weight solve mode.

Public functions (standard library only; inputs are ParsedInput objects of qslib.msolve.parse_input, polynomials are
dicts {exponent tuple: coefficient}):
    read_weights(parsed)                         {variable: gcd of its exponents} (the weight it is written in)
    guard_variables(parsed)                      [Guard(name, row, weight)]: rows z^d G - c, z in no other row
    unknown_variables(parsed, params, guards=None)   the variables that are neither parameters nor guards
    median_unknown_weight(parsed, params, guards=None, scale=1)   K70's old heuristic (refuted as a rule, M105)
    lambda_star(parsed, params, guards=None)     M104's row statistic for the scale of the unknowns
    kummer(polys, weights, variables=None, char=0)    v -> v^k on polynomial dicts
    guard_reweighted(parsed, g, guards=None)     the polynomials with every guard's exponent set to g
    reweight(src, dst, weights=None, guard_weight=None)   the same at file level: a WrittenInput (lint, sha256)
    restrict_to_line(parsed, params, a, b, name=None)     the family on the line P_i = a_i + b_i t
    random_lines(n_params, char, seed, count=1)  generic lines drawn by seed (as swarm/M104/cal104.py draws them)
Command line: python -m qslib.msolve weights IN --par P1[,P2..] | reweight IN OUT [--w v=k,..] [--guards g]
"""
from __future__ import annotations

import dataclasses
import hashlib
import os
import random
import statistics
from fractions import Fraction
from math import ceil, gcd

from . import msolve

__all__ = ["Guard", "LambdaStar", "read_weights", "guard_variables", "unknown_variables", "median_unknown_weight",
           "lambda_star", "kummer", "guard_reweighted", "reweight", "restrict_to_line", "random_lines", "read_input"]


@dataclasses.dataclass(frozen=True)
class Guard:
    """A guard (Rabinowitsch) variable found by guard_variables: its name, the 0-based index of its row in
    parsed.polys, and its present weight d (the one exponent with which it occurs)."""
    name: str
    row: int
    weight: int


@dataclasses.dataclass(frozen=True)
class LambdaStar:
    """M104's row statistic (lambda_star): value lambda* (a Fraction), the 0-based rows that attain it, lambda_c of
    every row it was taken over ({row: Fraction}), and K = max(1, ceil(lambda*)), the scale it proposes."""
    value: Fraction
    rows: tuple
    per_row: dict
    K: int


def read_input(path):
    """Read and parse an msolve input file with the strict parser; ValueError if the linter finds an error.  Returns
    (ParsedInput, sha256 of the file's bytes)."""
    path = os.fspath(path)
    with open(path, "rb") as fh:
        data = fh.read()
    parsed = msolve.parse_input(data.decode("utf-8", "replace"), path)
    if not parsed.report.ok:
        raise ValueError("%s is not a strict msolve input: %s" % (path, parsed.report.summary()))
    return parsed, hashlib.sha256(data).hexdigest()


def _checked(parsed):
    rep = parsed.report
    if (rep is not None and not rep.ok) or any(f is None for f in parsed.polys):
        raise ValueError("the input has errors (%s): weights are read only from a clean input"
                         % (rep.summary() if rep is not None else "a polynomial is None"))
    return list(parsed.variables)


def read_weights(parsed) -> dict:
    """{variable: weight}: each variable's weight as written, the gcd of its exponents over all terms (1 for a
    variable that occurs nowhere).  A variable of weight w can be written back as v^(1/w): the input is then the Kummer
    image of that one.  Exact; reads only.  Does not say whether the weight was chosen or is an accident of the
    equations."""
    names = _checked(parsed)
    w = [0] * len(names)
    for f in parsed.polys:
        for e in f:
            for j, x in enumerate(e):
                if x:
                    w[j] = gcd(w[j], x)
    return {v: (w[j] or 1) for j, v in enumerate(names)}


def guard_variables(parsed) -> list:
    """The guard (Rabinowitsch) variables of an input, found by the shape of their row: a variable z that occurs in
    exactly one row, always with the same exponent d >= 1, the row being z^d G - c with a non-zero constant c and no
    other term free of z (G free of z; the row says G != 0).  Returns [Guard(name, row, d)] in the order of the
    variables.  A target row t*zt - 1 has the same shape and is found too.  Exact; reads only.  Does NOT find a
    Rabinowitsch variable that occurs in more than one row (the substitution is still sound for `[1]` there), and
    does not check that G is the intended guard."""
    names = _checked(parsed)
    occ = {j: [] for j in range(len(names))}
    for i, f in enumerate(parsed.polys):
        seen = set()
        for e in f:
            for j, x in enumerate(e):
                if x:
                    seen.add(j)
        for j in seen:
            occ[j].append(i)
    out = []
    for j, rows in occ.items():
        if len(rows) != 1:
            continue
        f = parsed.polys[rows[0]]
        zexp = {e[j] for e in f if e[j]}
        free = [e for e in f if not e[j]]
        if len(zexp) == 1 and len(free) == 1 and not any(free[0]) and f[free[0]]:
            out.append(Guard(names[j], rows[0], zexp.pop()))
    return out


def _guard_names(parsed, guards):
    if guards is None:
        return [g.name for g in guard_variables(parsed)]
    return [g.name if isinstance(g, Guard) else g for g in guards]


def unknown_variables(parsed, params, guards=None) -> list:
    """The variables of the input that are neither parameters (`params`, names) nor guards (`guards`: names or Guard
    objects; None: guard_variables(parsed)), in the input's order.  ValueError for a parameter that is not a
    variable."""
    names = _checked(parsed)
    params = list(params)
    bad = [v for v in params if v not in names]
    if bad:
        raise ValueError("parameters %s are not variables of the input" % bad)
    gn = set(_guard_names(parsed, guards))
    return [v for v in names if v not in params and v not in gn]


def median_unknown_weight(parsed, params, guards=None, scale: int = 1):
    """The median (low) of the unknowns' weights times `scale` (swarm/M104/cal104.py's wmedian): K70's guard weight
    heuristic of 26 Nov, which M105's prior-art check refuted as a rule (it missed in both directions on the units of
    that day: swarm/M105/PRIOR_ART.md Sec. 5).  None if there is no unknown.  Exact; a heuristic number."""
    w = read_weights(parsed)
    unk = unknown_variables(parsed, params, guards)
    if not unk:
        return None
    return int(statistics.median_low([w[v] * scale for v in unk]))


def _lam_c(pts):
    um = max(u for u, _ in pts)
    pt = max(p for u, p in pts if u == um)
    best = Fraction(0)
    for u, p in pts:
        if u < um and p > pt:
            best = max(best, Fraction(p - pt, um - u))
    return best


def lambda_star(parsed, params, guards=None) -> LambdaStar:
    """M104's row statistic (swarm/M104/cal104.py, fact f254848b): for a row f without guard variables and with an
    unknown, its terms as points (U, P) = (degree in the unknowns as written, degree in the parameters); lambda_c(f) =
    the least lambda >= 0 beyond which the top form of lambda U + P lies in U = U_max; lambda* = the maximum over the
    rows.  K = ceil(lambda*) (at least 1) is the scale of the unknowns it proposes.  Exact; a heuristic for the scale
    (on lines it picked the best or within 10 %; on (i)'s plane at g = 1 it was 4x off: K70)."""
    names = _checked(parsed)
    gn = set(_guard_names(parsed, guards))
    params = list(params)
    unknown_variables(parsed, params, guards)          # checks the parameters
    par = [names.index(v) for v in params]
    gi = [names.index(v) for v in gn]
    unk = [j for j in range(len(names)) if j not in par and j not in gi]
    per = {}
    for i, f in enumerate(parsed.polys):
        if any(e[j] for e in f for j in gi):
            continue
        pts = {(sum(e[j] for j in unk), sum(e[j] for j in par)) for e in f}
        if any(u for u, _ in pts):
            per[i] = _lam_c(pts)
    if not per:
        return LambdaStar(Fraction(0), (), {}, 1)
    val = max(per.values())
    return LambdaStar(val, tuple(i for i, x in per.items() if x == val), per, max(1, ceil(val)))


def _weight_map(weights, variables):
    out = {}
    for v, k in (weights or {}).items():
        if isinstance(v, int) and not isinstance(v, bool):
            j = v
            if not 0 <= j < (len(variables) if variables is not None else 1 << 30):
                raise ValueError("variable index %d out of range" % j)
        else:
            if variables is None:
                raise ValueError("weights by name need variables=[...]")
            if v not in variables:
                raise ValueError("%r is not a variable of the input" % (v,))
            j = list(variables).index(v)
        if not isinstance(k, int) or isinstance(k, bool) or k < 1:
            raise ValueError("a weight must be a positive integer: %s=%r" % (v, k))
        out[j] = k
    return out


def kummer(polys, weights, variables=None, char: int = 0) -> list:
    """The Kummer substitution v -> v^k: every exponent of each variable named in `weights` ({name or 0-based index:
    k}, k a positive integer; names need `variables`) multiplied by its k.  polys: dicts {exponent tuple:
    coefficient}.  Coefficients are kept (reduced mod `char` if it is non-zero).  Returns new dicts.  ValueError if an
    exponent would exceed 32767 (msolve stores 16 bits).  Exact.  Sound for `[1]`, membership and contractions of
    polynomials free of the substituted variables (module docstring); a basis, leading ideal or vdim of the result is
    the weighted ideal's."""
    km = _weight_map(weights, variables)
    out = []
    for i, f in enumerate(polys):
        if f is None:
            raise ValueError("polynomial %d is None (an input with errors)" % (i + 1))
        d = {}
        for e, c in f.items():
            e2 = tuple(x * km.get(j, 1) for j, x in enumerate(e))
            if e2 and max(e2) > msolve.MAX_EXPONENT:
                raise ValueError("polynomial %d: an exponent above %d after the substitution" % (i + 1,
                                                                                              msolve.MAX_EXPONENT))
            d[e2] = (d.get(e2, 0) + c) % char if char else d.get(e2, 0) + c
        out.append(d)
    return out


def guard_reweighted(parsed, g: int, guards=None) -> list:
    """The polynomials of `parsed` with every guard variable's exponent set to g: its row z^d G - c becomes
    z^g G - c (guards: Guard objects or names of detected guards; None: all detected ones).  For d = 1 this is the
    Kummer substitution z -> z^g; for d > 1 it is z^d -> z (the input is the Kummer image of that) followed by
    z -> z^g, so `[1]`, membership, colon ideals and contractions of polynomials free of z are those of the input,
    while vdim is multiplied by g/d per guard (by g against the weight-1 form).  Exact.  ValueError for a name that
    is not a detected guard, or g outside 1..32767."""
    if not isinstance(g, int) or isinstance(g, bool) or not 1 <= g <= msolve.MAX_EXPONENT:
        raise ValueError("the guard weight must be an integer in 1..%d: %r" % (msolve.MAX_EXPONENT, g))
    names = _checked(parsed)
    found = {gd.name: gd for gd in guard_variables(parsed)}
    want = list(found.values()) if guards is None else [
        found.get(x.name if isinstance(x, Guard) else x) for x in guards]
    if any(x is None for x in want):
        bad = [x for x in guards if (x.name if isinstance(x, Guard) else x) not in found]
        raise ValueError("not detected guard variables (one row z^d G - c): %s" % bad)
    polys = [dict(f) for f in parsed.polys]
    for gd in want:
        j = names.index(gd.name)
        f = polys[gd.row]
        new = {}
        for e, c in f.items():
            if e[j]:
                e = e[:j] + (g,) + e[j + 1:]
            new[e] = c
        polys[gd.row] = new
    return polys


def reweight(src, dst, weights=None, *, guard_weight=None) -> msolve.WrittenInput:
    """Write the input `src` with v -> v^k for the variables in `weights` ({name: k}) and, if guard_weight is given,
    every detected guard's exponent set to it (guard_reweighted), into `dst` (strict format, all variables kept, in
    their order: qslib.msolve.write_input with keep_unused=True).  Returns its WrittenInput (sha256, size; the writer's
    self-check has parsed it back without error).  With `weights` alone the bytes equal those of
    `swarm/M104/prof104.py --rekummer` on the same input and weights.  ValueError if src has lint errors, a weight is
    not a positive integer, a name is unknown, a guard is named in both, or an exponent would exceed 32767.  Exact.
    Does not check that the weighted run is cheaper (python -m qslib.calibrate does, on lines)."""
    parsed, _ = read_input(src)
    names = list(parsed.variables)
    weights = dict(weights or {})
    polys = parsed.polys
    if guard_weight is not None:
        gnames = {g.name for g in guard_variables(parsed)}
        both = sorted(gnames & set(weights))
        if both:
            raise ValueError("guards %s are named in weights and by guard_weight: give one" % both)
        if not gnames:
            raise ValueError("guard_weight given, but the input has no guard row (z^d G - c, z in no other row)")
        polys = guard_reweighted(parsed, guard_weight)
    polys = kummer(polys, weights, names, parsed.char)
    return msolve.write_input(dst, polys, parsed.char, variables=names, keep_unused=True)


def random_lines(n_params: int, char: int, seed: int, count: int = 1) -> list:
    """`count` lines [(a, b)] with a, b tuples of n_params coefficients, drawn by random.Random(seed) in the order
    a_1, b_1, a_2, b_2, ... from 1..p-1 (char p) or 1..999 (char 0).  For two parameters this is the draw of
    swarm/M104/cal104.py --line random --seed S ((P1, P2) = (a + b t, c + d t)); seed 104 gives
    (62912 + 1281 t, 57139 + 12968 t) at 65521.  Deterministic.  A drawn line is generic only with high probability:
    restrict_to_line refuses one on which a row becomes constant."""
    rng = random.Random(seed)
    hi = char if char else 1000
    out = []
    for _ in range(count):
        a, b = [], []
        for _ in range(n_params):
            a.append(rng.randrange(1, hi))
            b.append(rng.randrange(1, hi))
        out.append((tuple(a), tuple(b)))
    return out


def restrict_to_line(parsed, params, a, b, *, name=None):
    """The family on the line P_i = a_i + b_i t of its parameters (any number n >= 1 of them): every polynomial with
    each parameter replaced by its affine function of t, expanded (mod p in characteristic p).  t takes the place
    (and, unless `name` is given, the name) of the first parameter; the other parameters are dropped.  Returns a
    ParsedInput (variables, char, polys; its report only counts) to write with qslib.msolve.write_input(...,
    keep_unused=True).  ValueError if a row becomes a constant on the line (non-zero: the line lies in a guard locus
    or where the input is the unit ideal trivially; zero: the line lies in that row's zero set): such a line is not
    generic, as cal104 refuses it; also if every b_i is 0 (a point).  A b_i = 0 is allowed (a line in the hyperplane
    P_i = a_i).  Exact.  Not checked: that the line is generic for the cost (a coordinate line can be far easier than a
    generic one: Z_0's h = 3, K70)."""
    names = _checked(parsed)
    params = list(params)
    n = len(params)
    if not n or len(a) != n or len(b) != n:
        raise ValueError("need one (a_i, b_i) per parameter: %d parameters, %d and %d coefficients" % (n, len(a),
                                                                                                    len(b)))
    unknown_variables(parsed, params, [])                  # checks the names
    p = parsed.char
    red = (lambda x: x % p) if p else (lambda x: x)
    a = [red(x) for x in a]
    b = [red(x) for x in b]
    if not any(b):
        raise ValueError("every direction b_i is 0%s: a point, not a line" % (" mod %d" % p if p else ""))
    tname = name or params[0]
    pidx = [names.index(v) for v in params]
    keep = [j for j in range(len(names)) if j not in pidx[1:]]
    newnames = [tname if j == pidx[0] else names[j] for j in keep]
    if len(set(newnames)) != len(newnames):
        raise ValueError("the line parameter's name %r clashes with a variable" % tname)
    pos_t = keep.index(pidx[0])
    rest = [j for j in keep if j != pidx[0]]
    powers = [[[1]] for _ in range(n)]                     # powers[i][k]: coefficients of (a_i + b_i t)^k

    def power(i, k):
        pw = powers[i]
        while len(pw) <= k:
            q = pw[-1]
            r = [0] * (len(q) + 1)
            for m, x in enumerate(q):
                r[m] = red(r[m] + x * a[i])
                r[m + 1] = red(r[m + 1] + x * b[i])
            pw.append(r)
        return pw[k]

    prod_cache = {}

    def product(pe):
        u = prod_cache.get(pe)
        if u is None:
            u = [1]
            for i, k in enumerate(pe):
                if k:
                    q = power(i, k)
                    r = [0] * (len(u) + len(q) - 1)
                    for m1, x in enumerate(u):
                        if x:
                            for m2, y in enumerate(q):
                                r[m1 + m2] += x * y
                    u = [red(x) for x in r]
            prod_cache[pe] = u
        return u

    out, bad_const, bad_zero = [], [], []
    for i, f in enumerate(parsed.polys):
        groups = {}
        for e, c in f.items():
            key = tuple(e[j] for j in rest)
            u = product(tuple(e[j] for j in pidx))
            acc = groups.get(key)
            if acc is None:
                acc = groups[key] = [0] * len(u)
            elif len(acc) < len(u):
                acc.extend([0] * (len(u) - len(acc)))
            for m, x in enumerate(u):
                if x:
                    acc[m] += c * x
        g = {}
        for key, acc in groups.items():
            for deg, x in enumerate(acc):
                x = red(x)
                if x:
                    e2 = list(key)
                    e2.insert(pos_t, deg)
                    g[tuple(e2)] = x
        if not g:
            bad_zero.append(i)
        elif len(g) == 1 and not any(next(iter(g))):
            bad_const.append(i)
        out.append(g)
    if bad_const or bad_zero:
        raise ValueError("not a generic line: on it rows %s become non-zero constants (a guard locus) and rows %s "
                         "vanish (0-based)" % (bad_const, bad_zero))
    rep = msolve.LintReport(path=None, variables=tuple(newnames), char=p, n_polys=len(out))
    return msolve.ParsedInput(tuple(newnames), p, out, rep)
