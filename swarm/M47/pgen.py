# Last updated 2026-11-19 05:48 by M47 (Claude Opus 5.5)
"""M47 driver: (AX_p) systems at stage L with symbolic parameters, charts, and msolve inputs.

Engine: qslib.engines.pcross (M35's pointwise engine at the crossing; theorem.md of M35, Sec. 5).  Variables of the
engine: symbolic parameters (subset of h0, g0, p0, l0; s0 = 0 always here), a2..aL, s1..s(L-1), nr2..nrL, ni2..niL,
p1..pN, l1..lN.  Deviations (vanish on the Killing jets): s_n, nr_n, ni_n.  Symmetric unknowns: a_n, p_n, l_n.

Steps:
 1. generate the raw stage-L conditions E_n[X^r] (n + r <= L - 1) with s0 = 0 and the variables in --zero set to 0 in
    the engine (or load them from the cache file written by an earlier run with the same key);
 2. optional parameter substitution (--subs "h0=-p0/2-l0/2", ...: the engine divides only by numeric units, so a
    substitution after generation equals the substitution before);
 3. optional chart (--chart c): on c != 0 scale every deviation other than c by c (s_n -> c s_n, ...), divide each
    condition by the largest power of c that divides it; c is then inverted (Rabinowitsch);
 4. linear elimination of unknowns that occur linearly with a pivot that is a unit on the chart: constant x monomial
    in the chart variable x polynomial in the symbolic parameters (the latter's irreducible factors become guards
    when --pelim 1; otherwise only constant x chart monomial pivots);
 5. write msolve inputs (qslib.msolve.write_input): '<tag>_chart.ms' (chart variable inverted) or one file per
    native target (--targets); guards inverted in every file;  optional --run: msolve -g 2 with a timeout.

A unit ideal on the chart c means: no solution with c != 0 (off the guards), over the algebraic closure of F_p.
"""
from __future__ import annotations

import argparse
import json
import os
import resource
import sys
import time
from fractions import Fraction

import numpy as np
from flint import nmod_mpoly_ctx, Ordering

from qslib import msolve
from qslib.engines.pcross import conditions, crossing

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work")
PARS = ("h0", "g0", "p0", "l0")
CPARS = ("hh", "g0", "c0", "p0")          # coordinates of pcross2: hh = h0 + (p0 + l0)/2, c0 = p0 + l0


def rss_mb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def is_dev(name):
    return name[0] == "s" and name[1:].isdigit() or name[:2] in ("nr", "ni") and name[2:].isdigit()


def parse_par(a):
    out = {}
    for k in (CPARS if a.coords == "hc" else PARS):
        v = getattr(a, k)
        out[k] = v if v in ("sym", "line") else Fraction(v)
    if a.coords == "hc" and a.s0 not in ("0", ""):         # part (i): strain parameter (hc coordinates only)
        out["s0"] = a.s0 if a.s0 == "sym" else Fraction(a.s0)
    return out


def cache_key(L, p, par, zero):
    pp = "_".join("%s%s" % (k, "S" if par[k] == "sym" else ("Ln" if par[k] == "line" else str(par[k]).replace("/", "o").replace("-", "m")))
                  for k in par)
    z = ("_z" + "".join(sorted(zero))) if zero else ""
    return "L%d_p%d_%s%s" % (L, p, pp, z)


def save_raw(path, names, p, rows):
    """rows: (n, name, r, poly).  Stored as npz: monomial matrices (uint8) and coefficients (int64)."""
    arrs = {}
    meta = dict(names=list(names), p=p, rows=[])
    for i, (n, nm, r, f) in enumerate(rows):
        mons = np.array(f.monoms(), dtype=np.uint8).reshape(len(f), len(names))
        cofs = np.array([int(c) for c in f.coeffs()], dtype=np.int64)
        arrs["m%d" % i] = mons
        arrs["c%d" % i] = cofs
        meta["rows"].append([n, nm, r])
    arrs["meta"] = np.frombuffer(json.dumps(meta).encode(), dtype=np.uint8)
    tmp = path + ".tmp%d.npz" % os.getpid()
    np.savez_compressed(tmp, **arrs)
    os.replace(tmp, path)


def load_raw(path):
    z = np.load(path)
    meta = json.loads(bytes(z["meta"]).decode())
    names, p = meta["names"], meta["p"]
    ctx = nmod_mpoly_ctx.get(names, p, Ordering.degrevlex)
    rows = []
    for i, (n, nm, r) in enumerate(meta["rows"]):
        mons, cofs = z["m%d" % i], z["c%d" % i]
        d = {tuple(int(e) for e in m): int(c) for m, c in zip(mons, cofs)}
        rows.append((n, nm, r, ctx.from_dict(d)))
    return ctx, names, rows


def generate(L, p, par, zero, verbose=True):
    os.makedirs(WORK, exist_ok=True)
    key = cache_key(L, p, par, zero)
    path = os.path.join(WORK, key + ".npz")
    if os.path.exists(path):
        t0 = time.time()
        ctx, names, rows = load_raw(path)
        if verbose:
            print("loaded %s: %d rows (%.1f s)" % (path, len(rows), time.time() - t0), flush=True)
        return ctx, names, rows, key
    t0 = time.time()
    n2zero = "nr2" in zero and "ni2" in zero
    extra = tuple(z for z in zero if not (n2zero and z in ("nr2", "ni2")))
    if "hh" in par:
        from pcross2 import crossing2
        SB, LS, _info = crossing2(L, par, p=p, n2zero=n2zero, extra_zero=extra)
    else:
        epar = dict(par)
        epar["s0"] = Fraction(0)
        SB, LS, _info = crossing(L, epar, p=p, vac=False, s0zero=True, n2zero=n2zero, extra_zero=extra, verbose=False)
    rows = conditions(SB, LS, L)
    names = list(SB.names)
    ctx = SB.ctx
    tg = time.time() - t0
    save_raw(path, names, p, rows)
    if verbose:
        print("generated %s: %d rows, max terms %d, %.1f s, peak RSS %.0f MB" % (
            key, len(rows), max(len(f) for *_, f in rows), tg, rss_mb()), flush=True)
    return ctx, names, rows, key


def parse_poly(ctx, names, text):
    """a polynomial in the ring from a small expression such as '-p0/2-l0/2' or '6' (python syntax, ^ allowed)."""
    gens = dict(zip(names, ctx.gens()))
    p = ctx.modulus()
    env = dict(gens)
    expr = text.replace("^", "**")
    # rationals: evaluate with Fractions on numbers, then map: write a/b as a * inv(b)
    import re
    expr = re.sub(r"(\d+)\s*/\s*(\d+)", lambda m: "(%d)" % (int(m.group(1)) * pow(int(m.group(2)), -1, p) % p), expr)
    val = eval(expr, {"__builtins__": {}}, env)
    if isinstance(val, int):
        val = ctx.constant(val % p)
    return val


class Elim:
    """fraction-free linear elimination with pivots = const * (monomial in unit variables) * (parameter polynomial)."""

    def __init__(self, ctx, names, params, units, pelim, allow=None):
        self.ctx, self.names = ctx, list(names)
        self.idx = {n: i for i, n in enumerate(names)}
        self.params = set(params)
        self.units = set(units)
        self.pelim = pelim
        self.guards = []
        self.log = []
        self.p = ctx.modulus()
        self.allow = None if allow is None else [self.monic(q) for q in allow]
        self.prefer = False

    def monic(self, q):
        lc = int(q.leading_coefficient())
        return q * pow(lc, -1, self.p) if lc != 1 else q

    def allowed_factors(self, c):
        """c: a polynomial in the parameters only; True if every irreducible factor is whitelisted."""
        if self.allow is None:
            return True
        for q, _e in c.factor()[1]:
            if q.total_degree() == 0:
                continue
            qm = self.monic(q)
            if not any(qm == a for a in self.allow):
                return False
        return True

    def split_pivot(self, c):
        """None if c is not allowed; else (kind, penalty): kind 'num', 'mono' or 'par'; penalty = number of
        irreducible parameter factors outside the whitelist (only in 'prefer' mode; otherwise 0)."""
        if c.is_zero():
            return None
        if c.total_degree() == 0:
            return ("num", 0)
        # divide out the unit monomial content
        tc = c.term_content()
        dv = [e if self.names[i] in self.units else 0 for i, e in enumerate(tc.degrees())]
        if any(dv):
            c = c // self.ctx.term(exp_vec=tuple(dv))
        if c.total_degree() == 0:
            return ("mono", 0)
        if not self.pelim:
            return None
        used = [self.names[i] for i, e in enumerate(c.degrees()) if e]
        if not all(u in self.params for u in used):
            return None
        if self.allow is None:
            return ("par", 0)
        bad = 0
        for q, _e in c.factor()[1]:
            if q.total_degree() == 0:
                continue
            qm = self.monic(q)
            if not any(qm == a_ for a_ in self.allow):
                bad += 1
        if bad and not self.prefer:
            return None
        return ("par", bad)

    def strip(self, f):
        if f.is_zero():
            return f
        tc = f.term_content()
        dv = [e if self.names[i] in self.units else 0 for i, e in enumerate(tc.degrees())]
        if any(dv):
            f = f // self.ctx.term(exp_vec=tuple(dv))
        for q in self.guards:
            while True:
                quo, rem = divmod(f, q)
                if not rem.is_zero():
                    break
                f = quo
        lc = int(f.leading_coefficient())
        if lc != 1:
            f = f * pow(lc, -1, self.p)
        return f

    def add_guards(self, c):
        tc = c.term_content()
        dv = [e if self.names[i] in self.units else 0 for i, e in enumerate(tc.degrees())]
        if any(dv):
            c = c // self.ctx.term(exp_vec=tuple(dv))
        if c.total_degree() == 0:
            return
        for q, _e in c.factor()[1]:
            if q.total_degree() == 0:
                continue
            if all(q != g for g in self.guards):
                self.guards.append(q)

    def run(self, polys, protect):
        polys = dedupe([self.strip(f) for f in polys])
        gens = self.ctx.gens()
        zero = self.ctx.from_dict({})
        protect = set(protect) | self.params | self.units
        while True:
            best = None
            for f in polys:
                for i, d in enumerate(f.degrees()):
                    if d != 1 or self.names[i] in protect:
                        continue
                    c = f.derivative(i)
                    sp = self.split_pivot(c)
                    if sp is None:
                        continue
                    kind, pen = sp
                    key = (pen, {"num": 0, "mono": 1, "par": 2}[kind], len(c), len(f))
                    if best is None or key < best[0]:
                        best = (key, f, i, c, kind)
            if best is None:
                break
            _, f, i, c, kind = best
            if kind == "par":
                self.add_guards(c)
            mg = -(f - c * gens[i])
            self.log.append((self.names[i], kind, str(c) if len(c) < 8 else "[%d terms]" % len(c)))
            if getattr(self, "showpiv", False) and kind == "par":
                fac = c.factor()
                print("      pivot %s: %s" % (self.names[i], " * ".join("(%s)^%d" % (str(q), m) for q, m in fac[1])), flush=True)
            img0 = list(gens)
            img0[i] = zero
            new = []
            for h in polys:
                if h is f:
                    continue
                d = h.degrees()[i]
                if d == 0:
                    new.append(h)
                    continue
                acc, cur, fact = zero, h, 1
                for k in range(d + 1):
                    hk = cur.compose(*img0, ctx=self.ctx) * pow(fact, -1, self.p)
                    if not hk.is_zero():
                        acc = acc + hk * mg ** k * c ** (d - k)
                    cur = cur.derivative(i)
                    fact *= (k + 1)
                acc = self.strip(acc)
                if not acc.is_zero():
                    new.append(acc)
            polys = dedupe(new)
        return polys


def dedupe(polys):
    seen, out = set(), []
    for f in polys:
        if f.is_zero():
            continue
        k = str(f)
        if k not in seen:
            seen.add(k)
            out.append(f)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--L", type=int, default=10)
    ap.add_argument("--p", type=int, default=65521)
    ap.add_argument("--h0", default="1")
    ap.add_argument("--g0", default="6")
    ap.add_argument("--p0", default="1/2")
    ap.add_argument("--l0", default="-1/3")
    ap.add_argument("--coords", default="hp", choices=["hp", "hc"], help="hp: (h0, g0, p0, l0); hc: (hh, g0, c0, p0)")
    ap.add_argument("--hh", default="13/12")
    ap.add_argument("--c0", default="1/6")
    ap.add_argument("--s0", default="0", help="hc coordinates: strain at the crossing (part (i)); number or sym")
    ap.add_argument("--zero", default="", help="engine-level zeros, e.g. nr2 or nr2,ni2")
    ap.add_argument("--subs", default="", help="post-generation substitutions var=expr;var=expr (params or unknowns)")
    ap.add_argument("--zero2", default="", help="post-generation zeros (unknowns), e.g. s1")
    ap.add_argument("--chart", default="", help="chart variable c (a deviation): c != 0, deviations scaled by c")
    ap.add_argument("--targets", default="", help="native Rabinowitsch targets, e.g. s1,nr3,ni3")
    ap.add_argument("--pelim", type=int, default=1)
    ap.add_argument("--guards", default="", help="extra parameter polynomials assumed non-zero, ';'-separated")
    ap.add_argument("--allow", default="default", help="'default': parameter pivots only from the structural factors g0, hh, 16hh+g0, 32hh+g0; 'prefer': structural first, others (guards) only when no structural pivot is left; 'any': every parameter pivot")
    ap.add_argument("--tag", default="t")
    ap.add_argument("--out", default=WORK)
    ap.add_argument("--run", type=float, default=0.0, help="msolve timeout in s (0: do not run)")
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--maxpairs", type=int, default=0)
    ap.add_argument("--genonly", type=int, default=0)
    ap.add_argument("--showpiv", type=int, default=0)
    ap.add_argument("--ratio", type=int, default=0, help="1: hh -> t*g0 (variable hh := t), g0 a unit (guard)")
    ap.add_argument("--onez", type=int, default=0, help="1: a single inverse for chart variable x guards")
    ap.add_argument("--bvars", type=int, default=0, help="1: X37's b_j = s_j + (j+1)/2 ni_(j+1) replace s_j")
    ap.add_argument("--units", default="", help="symbolic parameters treated as units (monomial pivots; inverted)")
    a = ap.parse_args(argv)
    t0 = time.time()
    par = parse_par(a)
    zero = tuple(z for z in a.zero.split(",") if z)
    ctx, names, rows, key = generate(a.L, a.p, par, zero)
    if a.genonly:
        return 0
    polys = [f for *_, f in rows]
    params = [k for k in par if par[k] == "sym"]
    gens = dict(zip(names, ctx.gens()))
    # post-generation substitutions
    if a.subs or a.zero2:
        img = list(ctx.gens())
        for item in [s for s in a.subs.split(";") if s]:
            v, e = item.split("=")
            img[names.index(v.strip())] = parse_poly(ctx, names, e.strip())
        for v in [s for s in a.zero2.split(",") if s]:
            img[names.index(v)] = ctx.constant(0)
        polys = [f.compose(*img) for f in polys]
        polys = [f for f in polys if not f.is_zero()]
        subbed = [item.split("=")[0].strip() for item in a.subs.split(";") if item]
        params = [q for q in params if q not in subbed]
    # X37's b-variables: s_j -> s_j - (j+1)/2 ni_(j+1) (the variable s_j then MEANS b_j = s_j + (j+1)/2 ni_(j+1))
    if a.bvars:
        img = list(ctx.gens())
        for i, n in enumerate(names):
            if n[0] == "s" and n[1:].isdigit() and int(n[1:]) >= 1 and ("ni%d" % (int(n[1:]) + 1)) in gens:
                j = int(n[1:])
                img[i] = gens[n] - gens["ni%d" % (j + 1)] * ((j + 1) * pow(2, -1, a.p) % a.p)
        polys = [f.compose(*img) for f in polys]
        polys = [f for f in polys if not f.is_zero()]
    # ratio coordinates: hh -> t*g0 (the variable named hh then MEANS t = hh/g0); g0 becomes a unit (g0 != 0 is a
    # hypothesis of (AX_p)); pivots homogeneous in (hh, g0) become (polynomial in t) x (power of g0)
    units = [u for u in a.units.split(",") if u]
    for u in units:
        assert u in params, "--units: only symbolic parameters can be units (they are inverted in the files)"
    if a.ratio:
        assert "hh" in par and par["hh"] == "sym" and par["g0"] == "sym", "--ratio needs hh and g0 symbolic (coords hc)"
        img = list(ctx.gens())
        img[names.index("hh")] = gens["hh"] * gens["g0"]
        polys = [f.compose(*img) for f in polys]
        units.append("g0")
    # chart
    if a.chart:
        c = gens[a.chart]
        img = list(ctx.gens())
        for i, n in enumerate(names):
            if is_dev(n) and n != a.chart:
                img[i] = c * gens[n]
        polys = [f.compose(*img) for f in polys]
        units.append(a.chart)
    allow = None
    if a.allow in ("default", "prefer"):
        # images of the parameters after the substitutions: structural guards g0, hh, 16 hh + g0, 32 hh + g0
        pim = {}
        for k in par:
            if par[k] == "sym":
                pim[k] = gens[k]
            else:
                pim[k] = parse_poly(ctx, names, str(par[k]))
        for item in [s_ for s_ in a.subs.split(";") if s_]:
            v, e = item.split("=")
            if v.strip() in par:
                pim[v.strip()] = parse_poly(ctx, names, e.strip())
        if "hh" in pim and a.ratio:
            hh = pim["hh"]                       # t = hh/g0; g0 is a unit: factors t, 16t+1, 32t+1
            pim["g0"] = ctx.constant(1)
        elif "hh" in pim:
            hh = pim["hh"]
        else:
            hh = pim["h0"] + (pim["p0"] + pim["l0"]) * pow(2, -1, a.p)
        allow = []
        for q in (pim["g0"], hh, hh * 16 + pim["g0"], hh * 32 + pim["g0"]):
            if not q.is_zero() and q.total_degree() > 0:
                for f_, _e in q.factor()[1]:
                    if f_.total_degree() > 0:
                        allow.append(f_)
        print("   whitelisted guard factors: %s" % ("; ".join(str(q) for q in allow) or "none"), flush=True)
    el = Elim(ctx, names, params, [u for u in units], bool(a.pelim), allow)
    el.showpiv = bool(a.showpiv)
    el.prefer = (a.allow == "prefer")
    for gtxt in [s for s in a.guards.split(";") if s]:
        el.add_guards(parse_poly(ctx, names, gtxt))
    targets = [t for t in a.targets.split(",") if t]
    t1 = time.time()
    red = el.run(polys, protect=targets)
    used = sorted({names[i] for f in red for i, d in enumerate(f.degrees()) if d}, key=names.index)
    print("%s: %d raw -> %d after elimination (%.1f s); %d unknowns; max terms %d, max degree %d; eliminated %s" % (
        a.tag, len(polys), len(red), time.time() - t1, len(used), max([len(f) for f in red] or [0]),
        max([f.total_degree() for f in red] or [0]), " ".join(v for v, *_ in el.log)), flush=True)
    kinds = {}
    for v, k, c in el.log:
        kinds[k] = kinds.get(k, 0) + 1
    print("   pivots: %s; guards: %s" % (kinds, "; ".join(str(g) for g in el.guards) or "none"), flush=True)
    if not red:
        print("   no condition left"); return 0
    os.makedirs(a.out, exist_ok=True)
    for u in [u for u in a.units.split(",") if u] + (["g0"] if a.ratio else []):
        if all(gens[u] != g_ for g_ in el.guards):
            el.guards.append(gens[u])            # a parameter used as a unit must be inverted
    files = {}
    vlist = used + [g for g in [] if g]
    if a.chart:
        if a.chart not in used:
            vlist = used + [a.chart]
        if a.onez:                               # one inverse for the chart variable and all guards together
            prod = gens[a.chart]
            for g_ in el.guards:
                prod = prod * g_
            files["chart"] = msolve.write_input(os.path.join(a.out, "%s_chart.ms" % a.tag), red, a.p, vlist,
                                               target=prod)
        else:
            files["chart"] = msolve.write_input(os.path.join(a.out, "%s_chart.ms" % a.tag), red, a.p, vlist,
                                               guards=el.guards, target=gens[a.chart])
    for t in targets:
        if t not in used:
            print("   target %s absent from the reduced system" % t)
            continue
        files[t] = msolve.write_input(os.path.join(a.out, "%s_%s.ms" % (a.tag, t)), red, a.p, used,
                                      guards=el.guards, target=gens[t])
    if not files:
        files["base"] = msolve.write_input(os.path.join(a.out, "%s_base.ms" % a.tag), red, a.p, used, guards=el.guards)
    for lab, info in files.items():
        print("   written %s: %d variables, %d polys, sha %s" % (info.path, len(info.variables), info.n_polys,
                                                               info.sha256[:12]), flush=True)
        if a.run > 0:
            r = msolve.run_msolve(info.path, timeout=a.run, mode="g2", threads=a.threads, max_pairs=a.maxpairs)
            ans = r.answer
            if not ans.ok:
                res = "NO ANSWER (%s)" % ans.reason
            elif ans.is_unit:
                res = "UNIT [1]"
            else:
                res = "non-unit, basis length %d" % len(ans.basis)
            print("   msolve %s: %s, %.1f s, peak RSS %s MB" % (lab, res, r.seconds,
                  None if r.max_rss_kb is None else r.max_rss_kb // 1024), flush=True)
    print("total %.1f s, peak RSS (python) %.0f MB" % (time.time() - t0, rss_mb()), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
