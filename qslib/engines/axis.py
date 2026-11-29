"""The finite statements (AX) / (AX_p) at an axis-type point of a stellarator-symmetry line, as msolve problems.

Ported from the script swarm/M35/ax1.py (lane M35, sha256 973d9a01faef81c0, 2026-11-18) into functions; the engine
is `pcross.crossing` (pressure and vacuum; no division by g0, so g0 = 0 is allowed).  What changed against the
script: no module-level argument parsing; the conditions are returned (AxisSystem) instead of printed; the msolve
files are written by qslib.msolve.write_input (guard variables zg0, zg1, ..., target variable zt, first in the
variable list); the diagnostic option --symcheck is not ported; the command line exits with status 3 when no
condition is left (nothing written; M90, 24 Nov).

    system = axis_system(L=9, par=dict(h0=4, g0="-9/4", s0="-3/2"), vac=True, mode="i")
    files = write_axis_inputs(system, "swarm/M41/runs", tag="ax_a")       # {'base': WrittenInput, 'nr2': ..., ...}

Modes (theorem.md of M35, Sec. 5; s0 = strain at the crossing):
    i    s0 != 0 (a number or symbolic): is the ideal of the stage-L conditions the unit ideal?
    iia  s0 = 0: are nr2, ni2 in the radical?
    iib  s0 = 0 and n_2 = 0: are s1, nr3, ni3 in the radical?
    all  s0 = 0: are s1, nr2, ni2, nr3, ni3 in the radical?
Targets are tested one at a time by Rabinowitsch (one file per target).  Parameters h0, g0, s0, p0, l0 are numbers,
or "sym" (symbolic: a variable of the ring), or, for g0, "line" (the exceptional line 16 hh + g0 = 0 of (ii-b)).
A statement at numbers is a statement on a slice only (rules/COMMON.md, Evidence levels); modulo p it is a CLAIM.

As a generator for qslib/cluster/gen_solve.sh:
    python -m qslib.engines.axis --L 9 --vac 1 --mode i --h0=4 --g0=-9/4 --s0=-3/2 --tag a --out DIR
writes DIR/a_base.ms (and DIR/a_<target>.ms) and prints one line per file.
"""
from __future__ import annotations

import dataclasses
import os
from fractions import Fraction

from .. import msolve
from .pcross import conditions, crossing

MODES = {"i": (), "iia": ("nr2", "ni2"), "iib": ("s1", "nr3", "ni3"), "all": ("s1", "nr2", "ni2", "nr3", "ni3")}
PARAMETERS = ("h0", "g0", "s0", "p0", "l0")
DEFAULTS = dict(h0=1, g0=6, s0=0, p0=Fraction(1, 2), l0=Fraction(-1, 3))        # the defaults of ax1.py

__all__ = ["MODES", "PARAMETERS", "AxisSystem", "axis_system", "lin_elim", "write_axis_inputs"]


@dataclasses.dataclass
class AxisSystem:
    """The stage-L conditions at an axis-type point.

    L, p, vac, mode, par : as requested (par: the five parameters; Fractions, "sym" or "line")
    names   : variable names of the polynomial ring (the engine's order: symbolic parameters first)
    polys   : the conditions (python-flint nmod_mpoly over Z/p), after the linear elimination if requested
    targets : the targets of the mode that still occur in the conditions
    absent_targets: targets of the mode that do not occur (eliminated or never present)
    params  : names of the symbolic parameters
    guards  : irreducible polynomials in the parameters that the elimination inverted (the reduced system is
              equivalent to the raw one only where they do not vanish: each guard locus is a separate statement)
    n_raw   : number of distinct conditions before the elimination
    eliminated: (variable, numerator, pivot) for each eliminated unknown: variable = numerator / pivot"""
    L: int
    p: int
    vac: bool
    mode: str
    par: dict
    names: tuple
    polys: list
    targets: tuple
    absent_targets: tuple
    params: tuple
    guards: list
    n_raw: int
    eliminated: list


def _dedupe(polys):
    seen, out = set(), []
    for f in polys:
        key = str(f)
        if key not in seen and not f.is_zero():
            seen.add(key)
            out.append(f)
    return out


def lin_elim(polys, names, p, protect=(), params=(), parameter_pivots=False):
    """Fraction-free linear elimination (K19 of the old knowledge base, commit 1c3e235): repeatedly take a polynomial c*v + g with g free
    of v and c a non-zero NUMBER (or, with parameter_pivots, a non-zero polynomial in the symbolic parameters only),
    and substitute v = -g/c everywhere: h -> sum_k h_k (-g)^k c^(d-k).  Parameter pivots are recorded as guards
    (their irreducible factors), and powers of the guards are divided out of the substituted polynomials.

    polys: python-flint nmod_mpoly over Z/p in one context with variable names `names`; protect: names never
    eliminated (targets); params: the symbolic parameters (never eliminated either).
    Returns (reduced polys, [(variable, numerator, pivot)], guards).
    The reduced system is equivalent to the input where the guards do not vanish."""
    polys = [f for f in polys if not f.is_zero()]
    if not polys:
        return [], [], []
    ctx = polys[0].context()
    gens = list(ctx.gens())
    zero = ctx.from_dict({})
    pset = set(params)
    protect = set(protect) | pset                     # a parameter is never eliminated
    guards, subs = [], []

    def ptype(c):
        if c.is_zero():
            return None
        if c.total_degree() == 0:
            return "num"
        if parameter_pivots and all(names[i] in pset for i, dg in enumerate(c.degrees()) if dg):
            return "par"
        return None

    while True:
        best = None
        for f in polys:
            for i, dgi in enumerate(f.degrees()):
                if dgi != 1 or names[i] in protect:
                    continue
                c = f.derivative(i)
                pt = ptype(c)
                if pt is None:
                    continue
                key = (0 if pt == "num" else 1, len(c), len(f))
                if best is None or key < best[0]:
                    best = (key, f, i, c, pt)
        if best is None:
            break
        _, f, i, c, pt = best
        mg = -(f - c * gens[i])                       # v = mg / c
        if pt == "par":
            for q, _e in c.factor()[1]:
                if all(str(q) != str(g_) for g_ in guards):
                    guards.append(q)
        subs.append((names[i], mg, c))
        img0 = list(gens)
        img0[i] = zero
        new = []
        for h_ in polys:
            if h_ is f:
                continue
            d = h_.degrees()[i]
            if d == 0:
                new.append(h_)
                continue
            acc, cur, fact = zero, h_, 1
            for k in range(d + 1):
                hk = cur.compose(*img0, ctx=ctx) * pow(fact, -1, p)
                if not hk.is_zero():
                    acc = acc + hk * mg ** k * c ** (d - k)
                cur = cur.derivative(i)
                fact *= (k + 1)
            for q in guards:                          # units off the guard loci
                while not acc.is_zero():
                    quo, rem = divmod(acc, q)
                    if not rem.is_zero():
                        break
                    acc = quo
            if not acc.is_zero():
                new.append(acc)
        polys = new
    return polys, subs, guards


def axis_system(L: int = 9, par=None, p: int = 65521, vac: bool = False, mode: str = "iib", maxlevel: int = 99,
                elim: bool = True, parameter_pivots: bool = False) -> AxisSystem:
    """Generate the stage-L conditions at an axis-type point (module docstring) with the reference engine.

    par   : dict with any of h0, g0, s0, p0, l0 (numbers, strings such as "-9/4", "sym", or "line" for g0);
            missing ones take the defaults of ax1.py (1, 6, 0, 1/2, -1/3).  With vac the pressure parameters p0, l0
            are not used; in the modes other than "i" s0 is put to 0.
    elim  : eliminate unknowns that occur linearly with a numeric pivot (same ideal, fewer variables);
    parameter_pivots: also use pivots that are polynomials in the symbolic parameters (recorded in .guards).
    Cost: stage 9 on a numeric slice about 13 s and 150 MB; python-flint keeps its contexts for the life of the
    process, so run many slices in separate processes."""
    if mode not in MODES:
        raise ValueError("mode must be one of %s" % ", ".join(MODES))
    full = dict(DEFAULTS)
    full.update(par or {})
    unknown = set(full) - set(PARAMETERS)
    if unknown:
        raise ValueError("unknown parameters: %s" % ", ".join(sorted(unknown)))
    pr = {k: (v if v in ("sym", "line") else Fraction(v)) for k, v in full.items()}
    if any(v == "line" for k, v in pr.items() if k != "g0"):
        raise ValueError('"line" is meant for g0 only')
    SB, LS, _info = crossing(L, pr, p=p, vac=bool(vac), s0zero=(mode != "i"), n2zero=(mode == "iib"), verbose=False)
    names = tuple(SB.names)
    polys = _dedupe(f for n, _nm, _r, f in conditions(SB, LS, L) if n <= maxlevel)
    params = tuple(k for k in PARAMETERS if pr[k] == "sym")
    n_raw = len(polys)
    subs, guards = [], []
    if elim:
        polys, subs, guards = lin_elim(polys, names, p, protect=MODES[mode] + PARAMETERS, params=params,
                                       parameter_pivots=parameter_pivots)
        polys = _dedupe(polys)
    used = set()
    for f in polys:
        for i, dg in enumerate(f.degrees()):
            if dg:
                used.add(names[i])
    targets = tuple(t for t in MODES[mode] if t in used)
    absent = tuple(t for t in MODES[mode] if t not in used)
    return AxisSystem(L, p, bool(vac), mode, pr, names, polys, targets, absent, params, guards, n_raw, subs)


def write_axis_inputs(system: AxisSystem, directory, tag: str = "ax", user_guards=(), params_last: bool = False) -> dict:
    """Write the msolve inputs of an AxisSystem into `directory`: `<tag>_base.ms` (the conditions, with the guards
    saturated) and one `<tag>_<target>.ms` per target of the mode (Rabinowitsch).  Returns {label: WrittenInput}.

    user_guards : further polynomials assumed non-zero (strings in the strict msolve grammar over system.names, or
                  flint polynomials), e.g. "16*h0+g0".
    params_last : put the symbolic parameters last in the variable order (for `msolve -e`: eliminate everything but
                  the parameters).
    An AxisSystem without conditions (everything eliminated) has nothing to write: ValueError."""
    if not system.polys:
        raise ValueError("no condition left: nothing to write")
    names = list(system.names)
    if params_last:
        names = [v for v in names if v not in system.params] + [v for v in names if v in system.params]
    guards = list(system.guards) + list(user_guards)
    os.makedirs(os.fspath(directory), exist_ok=True)
    out = {}
    index = {v: i for i, v in enumerate(system.names)}
    ctx = system.polys[0].context()
    for label in ("base",) + tuple(system.targets):
        path = os.path.join(os.fspath(directory), "%s_%s.ms" % (tag, label))
        target = None if label == "base" else ctx.gens()[index[label]]
        out[label] = msolve.write_input(path, system.polys, system.p, names, guards=guards, target=target)
    return out


def _main(argv=None) -> int:
    """Command line with the flags of swarm/M35/ax1.py (plus --out): generate and write the inputs.  Exit status 0
    when the inputs are written, 3 when there is no condition left (nothing written: a driver must not read that as
    success), 2 for a usage error (argparse)."""
    import argparse
    import time
    ap = argparse.ArgumentParser(prog="python -m qslib.engines.axis", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--L", type=int, default=9)
    ap.add_argument("--p", type=int, default=65521)
    for k in PARAMETERS:
        ap.add_argument("--" + k, default=str(DEFAULTS[k]), help='a number, "sym"%s' % (' or "line"' if k == "g0" else ""))
    ap.add_argument("--vac", type=int, default=0)
    ap.add_argument("--mode", default="iib", choices=sorted(MODES))
    ap.add_argument("--maxlevel", type=int, default=99)
    ap.add_argument("--tag", default="ax")
    ap.add_argument("--elim", type=int, default=1)
    ap.add_argument("--pelim", type=int, default=0, help="1: parameter pivots, recorded as guards and saturated")
    ap.add_argument("--plast", type=int, default=0, help="1: symbolic parameters last in the variable list")
    ap.add_argument("--guards", default="", help="comma-separated parameter polynomials assumed non-zero")
    ap.add_argument("--out", required=True, help="directory for the .ms files")
    a = ap.parse_args(argv)
    t0 = time.time()
    par = {k: getattr(a, k) for k in PARAMETERS}
    s = axis_system(a.L, par, a.p, bool(a.vac), a.mode, a.maxlevel, bool(a.elim), bool(a.pelim))
    print("%s: stage %d, mode %s, vac %d, p %d, (h0,g0,s0,p0,l0) = (%s,%s,%s,%s,%s): %d raw conditions, %d after "
          "elimination of %s, %d symbolic parameters (%.0f s)"
          % (a.tag, a.L, a.mode, a.vac, a.p, a.h0, a.g0, a.s0 if a.mode == "i" else "0", a.p0, a.l0, s.n_raw,
             len(s.polys), " ".join(n for n, _, _ in s.eliminated) or "nothing", len(s.params), time.time() - t0))
    for g_ in s.guards:
        print("   guard (parameter pivot): %s" % (str(g_) if len(g_) <= 12 else "[%d terms, degree %d]" % (len(g_), g_.total_degree())))
    for t in s.absent_targets:
        print("   target %s: does not occur in the conditions" % t)
    if not s.polys:
        print("   no condition left: no input written (exit status 3, as for NO ANSWER)")
        return 3
    files = write_axis_inputs(s, a.out, a.tag, [g_ for g_ in a.guards.split(",") if g_], bool(a.plast))
    for label, info in files.items():
        print("   written %s: %d variables, %d polynomials, sha256 %s" % (
            info.path, len(info.variables), info.n_polys, info.sha256[:16]))
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())
