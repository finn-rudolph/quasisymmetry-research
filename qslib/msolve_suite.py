"""The msolve master suite: a build of msolve master against the 0.11.0 release, on systems with known answers.

The user's policy (rules/CLUSTER.md): msolve master (commit 0ae16f24) is the build for every run, trusted like 0.11.0,
for each build that has passed this suite; a rebuild (or a changed flint / gmp / mpfr / libneogb under it) reruns the
suite.  qslib.msolve enforces it: it runs a master build only if its fingerprint (binary and computing libraries,
msolve.build_identity) has a PASS line in qslib/msolve_passes.jsonl, which `--record` writes.

    python -m qslib.msolve suite [--ref EXE] [--test EXE] [--workers N] [--record [FILE]] [--log FILE] [--cases RE]

  --ref    the 0.11.0 release (default: /usr/bin/msolve or msolve on PATH if it is 0.11.0, else
           $MSOLVE_PREFIX/msolve-0.11.0-<cpu>/bin/msolve as on the cluster)
  --test   the build under test (default: this machine's master build, msolve.master_candidates())
Exit status 0 = PASS; 1 = a disagreement or a wrong answer (the table names it); 2 = usage; 3 = a binary cannot run.

What is compared (each run with lint, a timeout and one thread unless the profile says otherwise):
  * cases (data/msolve_suite/manifest.json; inputs pinned by sha256): our pipeline's inputs with known answers
    (M61's vdim controls 338 / 5408 / 6760 / 1352 / 8992, pcross at points: stage 9 vdim 338, stage 10 unit, the
    positive-dimensional base systems; chart units at points; Kummer weights, inverse variables zt, zg) and
    generated systems (planted points, single planted points in overdetermined systems, fat points, shape-position
    point sets, random dense Bezout systems, positive-dimensional ideals, units), at 65521, 65519, 32003, 251 and
    2147483629, a few over Q.  Known answers: the reduced Groebner basis from Singular (an independent engine) where
    it finishes, the construction (planted points, Bezout numbers, the eliminant of planted points), M61's counts.
  * per run: the answer exists; its canonical form (reduced basis made monic and sorted, sha256; leading ideal;
    UNIT) equals the known one and the reference's; vdim; every known point is a zero of every basis element;
    solve mode: dimension, degree, distinct solutions, Galois orbit degrees and the rational points (each
    parametrisation substituted into the equations, msolve.galois_orbits), not the parametrisation itself (its
    linear form need not be canonical);
  * options: -g 2, -g 1, -l 44, -m 300 and a tiny cap (-m 3), -t 4 twice (determinism), -e k (the test build with
    --elim-drl 0 and its default), solve mode and -P 1;
  * parser pins: what each build does with the inputs the linter rejects (tests/msolve_cases.py, PITFALLS with
    0.11.0's behaviour and MASTER_PITFALLS with master's), so that a rebuild that reads inputs differently fails.
What it cannot see: scale (code paths of runs of 100+ GB, hours of F4; the policy keeps a second prime for decisive
steps), options not listed, inputs unlike ours.  Evidence of a PASS: the two builds agree with each other and with
the known answers on these inputs; nothing more.
"""
from __future__ import annotations

import concurrent.futures
import dataclasses
import datetime
import hashlib
import importlib.util
import json
import os
import re
import shutil
import socket
import sys
import tempfile
import time
from fractions import Fraction

from . import msolve as M

SUITE = "msolve master suite (M91)"
MASTER_COMMIT = "0ae16f24d3c6ef2457448e39f2de33a5ac1d6b72"
HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "data", "msolve_suite")
CASES_FILE = os.path.join(HERE, "tests", "msolve_cases.py")
RUN_TIMEOUT = 300.0
PITFALL_TIMEOUT = 3.0
DEFAULT_BUDGET_MB = 1500     # all msolve processes of the suite together (the workstation: 15 GB shared by 5 agents)
DEFAULT_CAP_MB = 300         # cap of a run whose case has no measured mem_mb
PITFALL_CAP_MB = 100

__all__ = ["canonical_basis", "basis_key", "leading_key", "vanishes", "Case", "load_cases", "parse_profile",
           "reference_executable", "run_suite", "Report", "record_pass", "main"]


# ---------------------------------------------------------------------------------------------------------------------
# canonical forms
# ---------------------------------------------------------------------------------------------------------------------

def _normal(terms, char):
    """{exponents: coefficient} made monic by the coefficient of its largest exponent tuple (any fixed rule makes two
    scalar multiples equal); residues in [0, p) or Fractions."""
    if not terms:
        raise ValueError("a zero polynomial in a basis")
    lc = terms[max(terms)]
    if char:
        inv = pow(int(lc) % char, -1, char)
        out = {m: int(c) * inv % char for m, c in terms.items()}
    else:
        lc = Fraction(lc)
        out = {m: Fraction(c) / lc for m, c in terms.items()}
    if any(c == 0 for c in out.values()):
        raise ValueError("a zero coefficient in a basis element")
    return out


def canonical_basis(elements, variables, char) -> tuple:
    """A basis (strings as msolve or Singular print them) as a sorted tuple of canonical texts: each element monic
    and its terms sorted.  Equal tuples = equal sets of polynomials up to scalars (a reduced Groebner basis is
    unique for a fixed order, so this compares two reduced bases exactly)."""
    out = []
    for g in elements:
        terms = _normal(M.parse_polynomial(g.strip(), variables), char)
        out.append(";".join("%s:%s" % (".".join(map(str, m)), c) for m, c in sorted(terms.items())))
    return tuple(sorted(out))


def _digest(kind, variables, char, items) -> str:
    h = hashlib.sha256()
    h.update(("%s|%s|%d\n" % (kind, ",".join(variables), char)).encode())
    h.update("\n".join(items).encode())
    return h.hexdigest()


def basis_key(elements, variables, char) -> str:
    """'unit' for [1], 'zero' for no element (or only 0: the zero ideal), else the sha256 of canonical_basis (with the
    variables and the characteristic)."""
    elements = [e.strip() for e in elements if e.strip() != "0"]
    if elements == ["1"]:
        return "unit"
    if not elements:
        return "zero"
    return _digest("basis", variables, char, canonical_basis(elements, variables, char))


def leading_key(monomials, variables, char) -> str:
    """'unit' for [1], else the sha256 of the sorted exponent tuples of a leading ideal (msolve -g 1)."""
    monomials = [m.strip() for m in monomials]
    if monomials == ["1"]:
        return "unit"
    exps = []
    for m in monomials:
        t = M.parse_polynomial(m, variables)
        if len(t) != 1:
            raise ValueError("not a monomial: %r" % m)
        exps.append(".".join(map(str, next(iter(t)))))
    return _digest("lead", variables, char, sorted(exps))


def drl_lead(terms):
    """Leading exponent tuple in the degree reverse lexicographic order (first variable largest)."""
    return max(terms, key=lambda e: (sum(e), tuple(-x for x in reversed(e))))


def vanishes(elements, variables, char, point) -> bool:
    """True if every polynomial (strings) vanishes at the point (a sequence over `variables`; ints mod p, or
    Fractions in characteristic 0)."""
    for g in elements:
        terms = M.parse_polynomial(g.strip(), variables)
        total = 0
        for mon, c in terms.items():
            t = Fraction(c) if not char else int(c) % char
            for v, e in zip(point, mon):
                if e:
                    t = t * (pow(int(v), e, char) if char else Fraction(v) ** e)
                    if char:
                        t %= char
            total += t
        if (total % char if char else total) != 0:
            return False
    return True


# ---------------------------------------------------------------------------------------------------------------------
# cases and profiles
# ---------------------------------------------------------------------------------------------------------------------

@dataclasses.dataclass(frozen=True, eq=False)
class Case:
    """One input with known answers (an entry of data/msolve_suite/manifest.json).

    known: 'status' ('unit' / 'basis'), 'vdim' (int; None: positive-dimensional), 'dim' (Krull dimension; -1 unit),
    'g2' / 'g1' (basis_key / leading_key of the reduced DRL basis), 'e' ({k: {'full': key, 'elim': key}} for the
    block order of -e k), 'points' (zeros: lists over `variables`, strings for Fractions over Q), 'points_complete'
    (they are all the zeros over the algebraic closure), 'n_points' (distinct zeros), 'orbits' (sorted degrees of
    the Galois orbits of the zeros over F_p), 'source' (where each known answer comes from)."""
    name: str
    file: str
    sha256: str
    family: str
    char: int
    variables: tuple
    profiles: tuple
    known: dict
    note: str = ""
    mem_mb: int = DEFAULT_CAP_MB

    @property
    def path(self) -> str:
        return os.path.join(DATA_DIR, self.file)


def load_cases(data_dir=None, pattern=None) -> list:
    """The cases of the manifest; ValueError if an input file is missing or its sha256 is not the pinned one."""
    d = data_dir or DATA_DIR
    with open(os.path.join(d, "manifest.json"), encoding="utf-8") as fh:
        man = json.load(fh)
    out = []
    for c in man["cases"]:
        if pattern and not re.search(pattern, c["name"]):
            continue
        path = os.path.join(d, c["file"])
        try:
            with open(path, "rb") as fh:
                sha = hashlib.sha256(fh.read()).hexdigest()
        except OSError as e:
            raise ValueError("suite input %s missing (%s)" % (c["file"], e.strerror)) from None
        if sha != c["sha256"]:
            raise ValueError("suite input %s has sha256 %s, pinned %s" % (c["file"], sha[:16], c["sha256"][:16]))
        out.append(Case(c["name"], c["file"], c["sha256"], c["family"], c["char"], tuple(c["variables"]),
                        tuple(c["profiles"]), c["known"], c.get("note", ""), int(c.get("mem_mb", DEFAULT_CAP_MB))))
    return out


def manifest_sha256(data_dir=None) -> str:
    with open(os.path.join(data_dir or DATA_DIR, "manifest.json"), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def parse_profile(name: str) -> dict:
    """'g2', 'g1', 'solve', 'P1' or 'e<k>', then options separated by '-': 'l44' (-l 44), 'm<N>' (-m N), 't<N>'
    (threads), 'x2' (the test build runs twice: determinism).  E.g. 'g2-t4-x2', 'e2', 'g1-m300-l44'."""
    head, *opts = name.split("-")
    p = dict(mode="g2", elim=0, param=0, linalg=None, max_pairs=0, threads=1, repeat=1)
    if head in ("g1", "g2"):
        p["mode"] = head
    elif head == "solve":
        p["mode"] = "solve"
    elif head == "P1":
        p.update(mode="solve", param=1)
    elif re.fullmatch(r"e\d+", head):
        p["elim"] = int(head[1:])
    else:
        raise ValueError("unknown profile %r" % name)
    for o in opts:
        if o == "l44":
            p["linalg"] = 44
        elif re.fullmatch(r"m\d+", o):
            p["max_pairs"] = int(o[1:])
        elif re.fullmatch(r"t\d+", o):
            p["threads"] = int(o[1:])
        elif o == "x2":
            p["repeat"] = 2
        else:
            raise ValueError("unknown option %r in profile %r" % (o, name))
    return p


def reference_executable():
    """This machine's msolve 0.11.0 release (the suite's reference), or None: msolve on PATH if it is 0.11.0
    (the workstation's /usr/bin/msolve), else $MSOLVE_PREFIX/msolve-0.11.0-<cpu_type>/bin/msolve (the cluster)."""
    cands = [shutil.which("msolve")]
    prefix = os.environ.get(M.PREFIX_ENV) or os.path.join(os.path.expanduser("~"), "opt")
    cands.append(os.path.join(prefix, "msolve-0.11.0-%s" % M.cpu_type(), "bin", "msolve"))
    for c in cands:
        if c and os.path.isfile(c) and M.msolve_version(c) == "0.11.0":
            return os.path.realpath(c)
    return None


def _load_pitfalls():
    spec = importlib.util.spec_from_file_location("qslib_msolve_cases", CASES_FILE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------------------------------------------------------------
# running
# ---------------------------------------------------------------------------------------------------------------------

@dataclasses.dataclass
class Check:
    case: str
    family: str
    profile: str
    what: str
    ok: bool
    detail: str = ""


@dataclasses.dataclass
class Report:
    """Result of run_suite: every check, the seconds of msolve per role, the binaries."""
    ref: dict
    test: dict
    checks: list
    seconds: dict
    runs: dict
    wall: float
    n_cases: int
    manifest: str

    @property
    def failures(self) -> list:
        return [c for c in self.checks if not c.ok]

    @property
    def passed(self) -> bool:
        return bool(self.checks) and not self.failures


def _describe(exe):
    ident = M.build_identity(exe)
    return {"path": M.display_path(exe), "version": M.msolve_version(exe), "sha256": ident and ident["sha256"],
            "libs": ident and ident["libs"], "fingerprint": ident and ident["fingerprint"]}


def _run(exe, case_path, outdir, tag, prof, elim_drl=None, timeout=RUN_TIMEOUT, cap_mb=None):
    out = os.path.join(outdir, tag + ".out")
    return M.run_msolve(case_path, out, timeout=timeout, mode=prof["mode"], threads=prof["threads"],
                        elim=prof["elim"], param=prof["param"], max_pairs=prof["max_pairs"], linalg=prof["linalg"],
                        executable=exe, elim_drl=elim_drl, require_pass=False,
                        max_rss_gb=cap_mb / 1024 if cap_mb else None)


def _key(run, case, prof):
    a = run.answer
    if not a.ok:
        return None
    if prof["mode"] == "g1":
        return leading_key(a.basis, a.variables, a.char)
    if prof["mode"] == "g2":
        return basis_key(a.basis, a.variables, a.char)
    return None


def _solve_summary(run, case, polys):
    """(dimension, degree, n_points, orbit degrees, rational points) of a solve-mode answer; the parametrisation is
    substituted into the equations (galois_orbits raises ValueError if it does not satisfy them)."""
    a = run.answer
    if a.status == M.UNIT:
        return (-1, 0, 0, (), ())
    if a.dimension != 0:
        return (a.dimension, None, None, None, None)
    par = a.parametrization()
    if par is None:
        return (0, a.degree, None, None, None)
    if case.char:
        orbits = M.galois_orbits(par, check=polys, variables=case.variables)
        names = [v for v in case.variables if v in par.coordinates()]
        pts = sorted(tuple(o.coordinates[v][0] for v in case.variables) for o in orbits if o.degree == 1
                     and o.coordinates is not None and set(names) == set(case.variables))
        return (0, par.degree, par.n_points, tuple(sorted(o.degree for o in orbits)), tuple(pts))
    return (0, par.degree, par.n_points, None, None)


def _check_char0_points(par, case, points):
    """Over Q: each known rational point satisfies the parametrisation (theta = lf . point, w(theta) = 0, and every
    coordinate = num(theta) / den(theta)).  Returns a list of failures."""
    bad = []
    if par.added_variable:
        return ["msolve added a variable: points not checked"]
    coords = par.coordinates()
    ev = lambda c, t: sum(Fraction(a) * t ** i for i, a in enumerate(c))
    idx = {v: i for i, v in enumerate(case.variables)}
    for pt in points:
        val = {v: Fraction(pt[idx[v]]) for v in case.variables}
        theta = sum(Fraction(l) * val[v] for l, v in zip(par.linear_form, par.variables))
        if ev(par.eliminant, theta) != 0:
            bad.append("w(theta) != 0 at %s" % (pt,))
            continue
        for v, (num, den) in coords.items():
            d = ev(den, theta)
            if d == 0 or ev(num, theta) / d != val[v]:
                bad.append("coordinate %s wrong at %s" % (v, pt))
    return bad


def schedule(jobs, fn, *, budget_mb, workers, on_done=None):
    """Run fn(job) for every (job, cap_mb, threads) with at most `workers` cores and at most `budget_mb` of summed
    memory caps at a time (each run is killed above its cap, so the msolve processes of the suite never hold more
    than budget_mb together).  A job whose cap or threads exceed the budget runs alone.  Larger jobs start first.
    Returns [(job, fn(job))] in completion order; on_done(job, result) is called as each ends."""
    pending = sorted(jobs, key=lambda j: (-j[1], -j[2]))
    out, running = [], {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        while pending or running:
            mem = sum(v[1] for v in running.values())
            cpu = sum(v[2] for v in running.values())
            i = 0
            while i < len(pending):
                job, cap, thr = pending[i]
                if not running or (mem + cap <= budget_mb and cpu + thr <= workers):
                    running[pool.submit(fn, job)] = (job, cap, thr)
                    mem, cpu = mem + cap, cpu + thr
                    pending.pop(i)
                else:
                    i += 1
            done, _ = concurrent.futures.wait(list(running), return_when=concurrent.futures.FIRST_COMPLETED)
            for f in done:
                job = running.pop(f)[0]
                res = f.result()
                out.append((job, res))
                if on_done is not None:
                    on_done(job, res)
    return out


def run_suite(ref, test, *, workers=4, budget_mb=DEFAULT_BUDGET_MB, pattern=None, log=None, data_dir=None,
              pitfalls=True) -> Report:
    """Run every case of the manifest with every profile on both binaries (and the parser pins) and check.
    ref, test: msolve executables (the 0.11.0 release and the build under test).  workers: cores; budget_mb: the
    msolve processes together stay under it (each run capped at its case's measured mem_mb, see schedule()).
    Returns a Report; raises ValueError for a missing or altered suite input.  log: a file object, one JSON line
    per run as it ends."""
    cases = load_cases(data_dir, pattern)
    is_dev = M.msolve_version(test) == "0.11.0+dev"
    t_start = time.monotonic()
    tmp = tempfile.mkdtemp(prefix="msolve_suite_")
    jobs = []            # ((case, profile name, role, variant, repetition), cap_mb, threads)
    for c in cases:
        cap = min(c.mem_mb, budget_mb)
        for pname in c.profiles:
            prof = parse_profile(pname)
            thr = min(prof["threads"], workers)
            jobs.append(((c, pname, "ref", None, 0), cap, thr))
            variants = [None, 0] if (prof["elim"] and is_dev) else [None]
            for var in variants:
                for rep in range(prof["repeat"]):
                    jobs.append(((c, pname, "test", var, rep), cap, thr))
    results = {}
    seconds = {"ref": 0.0, "test": 0.0}
    runs = {"ref": 0, "test": 0}
    caps = {j[0]: j[1] for j in jobs}

    def work(t):
        c, pname, role, var, rep = t
        prof = parse_profile(pname)
        exe = ref if role == "ref" else test
        tag = "%s__%s__%s__%s__%d" % (c.name, pname, role, "d" if var is None else var, rep)
        return _run(exe, c.path, tmp, tag, prof, elim_drl=var, cap_mb=caps[t])

    def done(t, r):
        results[t] = r
        seconds[t[2]] += r.seconds
        runs[t[2]] += 1
        if log is not None:
            c, pname, role, var, rep = t
            log.write(json.dumps({"case": c.name, "profile": pname, "role": role, "elim_drl": var, "rep": rep,
                                  "summary": r.summary(), "seconds": round(r.seconds, 3),
                                  "peak_mb": round((r.max_rss_kb or 0) / 1024), "cap_mb": caps[t],
                                  "command": " ".join(M.display_path(x) for x in r.command)}) + "\n")
            log.flush()

    try:
        schedule(jobs, work, budget_mb=budget_mb, workers=workers, on_done=done)
        checks = []
        for c in cases:
            checks += _check_case(c, results, is_dev)
        if pitfalls:
            pc, ps = _pitfall_checks(ref, test, tmp, workers, budget_mb)
            checks += pc
            for k in ps:
                seconds[k] += ps[k][0]
                runs[k] += ps[k][1]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return Report(_describe(ref), _describe(test), checks, seconds, runs, time.monotonic() - t_start, len(cases),
                  manifest_sha256(data_dir))


def _check_case(c, results, is_dev):
    out = []
    add = lambda pname, what, ok, detail="": out.append(Check(c.name, c.family, pname, what, bool(ok), detail))
    k = c.known
    polys = None
    for pname in c.profiles:
        prof = parse_profile(pname)
        runs = sorted((((role, var, rep), r) for (cc, pn, role, var, rep), r in results.items()
                       if cc is c and pn == pname), key=lambda x: (x[0][0], str(x[0][1]), x[0][2]))
        label = lambda lab: lab[0] + ("" if lab[1] is None else " --elim-drl %s" % lab[1]) + (
            " (repeat)" if lab[2] else "")
        missing = [label(lab) + ": " + r.answer.reason for lab, r in runs if not r.answer.ok]
        add(pname, "every run has an answer", not missing, "; ".join(missing))
        if missing:
            continue
        ref_run = next(r for lab, r in runs if lab[0] == "ref")
        if prof["mode"] in ("g1", "g2"):
            kind = "g1" if prof["mode"] == "g1" else "g2"
            known = k.get(kind) if not prof["elim"] else k.get("e", {}).get(str(prof["elim"]), {}).get("full")
            keys = {lab: _key(r, c, prof) for lab, r in runs}
            ref_key = keys[next(lab for lab in keys if lab[0] == "ref")]
            if known is not None:
                bad = [label(lab) for lab, key in keys.items() if key != known]
                add(pname, "basis = known (%s)" % ("unit" if known == "unit" else "sha256 " + known[:12]), not bad,
                    "differs: " + ", ".join(bad) if bad else "")
            bad = [label(lab) for lab, key in keys.items() if key != ref_key]
            add(pname, "test = reference", not bad, "differs: " + ", ".join(bad) if bad else "")
            if prof["elim"]:
                kel = k.get("e", {}).get(str(prof["elim"]), {}).get("elim")
                if kel is not None:
                    bad = []
                    for lab, r in runs:
                        a = r.answer
                        el = basis_key(a.elimination_ideal(), a.variables, a.char) if a.status != M.UNIT else "unit"
                        if el != kel:
                            bad.append(label(lab))
                    add(pname, "elimination ideal = known", not bad, "differs: " + ", ".join(bad) if bad else "")
            if not prof["elim"] and "vdim" in k:
                bad = []
                for lab, r in runs:
                    v = r.answer.vdim()
                    if v != k["vdim"]:
                        bad.append("%s %s" % (label(lab), v))
                add(pname, "vdim = %s" % k["vdim"], not bad, ", ".join(bad))
            pts = k.get("points") or []
            if pts and prof["mode"] == "g2":
                vals = [[Fraction(x) for x in p] if not c.char else p for p in pts]
                bad = [label(lab) for lab, r in runs for p in vals
                       if r.answer.status != M.UNIT and not vanishes(r.answer.basis, r.answer.variables, c.char, p)]
                bad += [label(lab) + " says UNIT" for lab, r in runs if r.answer.status == M.UNIT]
                add(pname, "the %d known zeros are zeros of the basis" % len(pts), not bad,
                    "fails: " + ", ".join(sorted(set(bad))) if bad else "")
        else:
            if polys is None:
                with open(c.path, encoding="utf-8") as fh:
                    polys = M.parse_input(fh.read()).polys
            summ = {}
            for lab, r in runs:
                try:
                    summ[lab] = _solve_summary(r, c, polys)
                except (ValueError, M.NoAnswerError) as e:
                    summ[lab] = None
                    add(pname, "parametrisation of %s satisfies the equations" % label(lab), False, str(e)[:200])
            ref_s = summ[next(lab for lab in summ if lab[0] == "ref")]
            bad = [label(lab) for lab, s in summ.items() if s != ref_s]
            add(pname, "test = reference (dimension, degree, points, orbits)", not bad,
                ("differs: " + ", ".join(bad) + "; ref %r" % ((ref_s[:4] if ref_s else None),)) if bad else "")
            dim = k.get("dim")
            want_dim = -1 if dim == -1 else (0 if dim == 0 else (1 if dim is not None else None))
            if want_dim is not None:
                bad = [label(lab) for lab, s in summ.items() if s is None or s[0] != want_dim]
                add(pname, "dimension = %d" % want_dim, not bad, ", ".join(bad))
            if dim == 0 and "vdim" in k:
                bad = [label(lab) for lab, s in summ.items() if s is None or s[1] != k["vdim"]]
                add(pname, "degree = vdim %d" % k["vdim"], not bad, ", ".join(bad))
            if dim == 0 and k.get("n_points") is not None:
                bad = [label(lab) for lab, s in summ.items() if s is None or s[2] != k["n_points"]]
                add(pname, "distinct solutions = %d" % k["n_points"], not bad, ", ".join(bad))
            if dim == 0 and c.char and k.get("orbits") is not None:
                bad = [label(lab) for lab, s in summ.items() if s is None or list(s[3]) != k["orbits"]]
                add(pname, "orbit degrees = known", not bad, ", ".join(bad))
            if dim == 0 and c.char and k.get("points_complete") and k.get("points"):
                want = tuple(sorted(tuple(p) for p in k["points"]))
                bad = [label(lab) for lab, s in summ.items() if s is None or s[4] != want]
                add(pname, "rational solutions = the %d planted points" % len(want), not bad, ", ".join(bad))
            if dim == 0 and not c.char and k.get("points") and prof["param"]:
                bad = []
                for lab, r in runs:
                    par = r.answer.parametrization()
                    errs = _check_char0_points(par, c, k["points"]) if par else ["no parametrisation"]
                    bad += ["%s: %s" % (label(lab), e) for e in errs]
                add(pname, "the known rational zeros satisfy the parametrisation", not bad, "; ".join(bad[:3]))
    return out


# ---------------------------------------------------------------------------------------------------------------------
# parser pins
# ---------------------------------------------------------------------------------------------------------------------

def _classify(exe, name, text, variables, intended, pinned_answer, d):
    """'refused', 'misread', 'correct' or 'answer <basis>' for one pitfall input (as swarm/M84/pitfalls_master.py)."""
    import sympy
    bad = os.path.join(d, name.replace("^", "p") + ".bad.ms")
    with open(bad, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    r = M.run_msolve(bad, timeout=PITFALL_TIMEOUT, lint=False, executable=exe, require_pass=False,
                     max_rss_gb=PITFALL_CAP_MB / 1024)
    secs, n = r.seconds, 1
    if not r.answer.ok:
        return "refused", secs, n
    good = None
    if intended:
        char = int(next(ln for ln in text.split("\n") if ln.strip().isdigit()))
        try:
            good = M.write_input(os.path.join(d, name.replace("^", "p") + ".good.ms"),
                                 [sympy.sympify(s) for s in intended], char, variables.split(","),
                                 keep_unused=True).path
        except ValueError:
            good = None
    if good is None:
        got = ",".join(r.answer.basis)
        if pinned_answer is not None:
            return ("correct" if got == pinned_answer else "answer " + got[:60]), secs, n
        return "answer " + got[:60], secs, n
    g = M.run_msolve(good, timeout=20, executable=exe, require_pass=False, max_rss_gb=PITFALL_CAP_MB / 1024)
    secs, n = secs + g.seconds, n + 1
    if not g.answer.ok:
        return "canonical input failed", secs, n
    same = basis_key(r.answer.basis, r.answer.variables, r.answer.char) == basis_key(
        g.answer.basis, g.answer.variables, g.answer.char) and r.answer.status == g.answer.status
    return ("correct" if same else "misread"), secs, n


def _pitfall_checks(ref, test, tmp, workers, budget_mb):
    mod = _load_pitfalls()
    rows = [(n, t, v, i, {"misread": "misread", "none": "refused"}[b], mod.MASTER_PITFALLS[n])
            for n, t, v, i, b in mod.PITFALLS]
    rows += [(n, t, v, i, b011, bm) for n, t, v, i, b011, bm in mod.EXTRA_PITFALLS]
    pinned = getattr(mod, "PINNED_ANSWERS", {})
    d = os.path.join(tmp, "pitfalls")
    os.makedirs(d, exist_ok=True)
    jobs = [((role, exe, tuple(map(lambda x: tuple(x) if isinstance(x, list) else x, row))), PITFALL_CAP_MB, 1)
            for row in rows for role, exe in (("ref", ref), ("test", test))]

    def work(j):
        role, exe, (n, t, v, i, b011, bm) = j
        sub = os.path.join(d, role)
        os.makedirs(sub, exist_ok=True)
        return _classify(exe, n, t, v, list(i), pinned.get(n), sub)

    done = schedule(jobs, work, budget_mb=budget_mb, workers=workers)
    checks, secs = [], {"ref": [0.0, 0], "test": [0.0, 0]}
    for (role, exe, (n, t, v, i, b011, bm)), (got, s_, k) in sorted(done, key=lambda x: (x[0][2][0], x[0][0])):
        want = b011 if role == "ref" else bm
        secs[role][0] += s_
        secs[role][1] += k
        checks.append(Check("pitfall " + n, "parser pins", role, "%s: %s" % (role, want), got == want,
                            "" if got == want else "got %s" % got))
    return checks, secs


# ---------------------------------------------------------------------------------------------------------------------
# report and registry
# ---------------------------------------------------------------------------------------------------------------------

def _host() -> str:
    """The node name for logs and the registry: the short host name; 'workstation' for a DHCP name or an address."""
    h = socket.gethostname().split(".")[0]
    return "workstation" if re.match(r"(dhcp|dyn|ip)[-_]|\d+[-.]\d+", h) else h


def format_report(rep: Report) -> str:
    """The pass table: binaries, then one line per family (cases, checks, failures, seconds of msolve), then every
    failure."""
    lines = ["%s; manifest sha256 %s; %d cases; host %s; cpu %s (build type %s); %s" % (
        SUITE, rep.manifest[:16], rep.n_cases, _host(), M.cpu_model() or "?", M.cpu_type(),
        datetime.datetime.now().strftime("%Y-%m-%d %H:%M"))]
    for role, b in (("ref ", rep.ref), ("test", rep.test)):
        lines.append("%s: %-10s %s  sha256 %s  fingerprint %s  libs %s" % (
            role, b["version"], b["path"], (b["sha256"] or "?")[:16], (b["fingerprint"] or "?")[:16],
            ",".join(sorted(x.split(".so")[0] for x in (b["libs"] or {})))))
    fams = {}
    for ch in rep.checks:
        f = fams.setdefault(ch.family, [set(), 0, 0])
        f[0].add(ch.case)
        f[1] += 1
        f[2] += not ch.ok
    lines.append("%-22s %6s %7s %9s" % ("family", "cases", "checks", "failures"))
    for name in sorted(fams):
        cs, n, bad = fams[name]
        lines.append("%-22s %6d %7d %9d" % (name, len(cs), n, bad))
    lines.append("msolve runs: ref %d (%.0f s), test %d (%.0f s); wall %.0f s" % (
        rep.runs["ref"], rep.seconds["ref"], rep.runs["test"], rep.seconds["test"], rep.wall))
    for ch in rep.failures:
        lines.append("FAIL %s [%s] %s: %s" % (ch.case, ch.profile, ch.what, ch.detail))
    lines.append("RESULT: %s (%d checks, %d failures)" % ("PASS" if rep.passed else "FAIL", len(rep.checks),
                                                         len(rep.failures)))
    return "\n".join(lines)


def pass_record(rep: Report, test, commit=MASTER_COMMIT) -> dict:
    """The registry line for a PASS of the build `test` (no user names or home paths: paths with ~)."""
    ident = M.build_identity(test)
    return {"result": "PASS" if rep.passed else "FAIL", "fingerprint": ident["fingerprint"],
            "sha256": ident["sha256"], "libs": ident["libs"], "path": M.display_path(ident["path"]),
            "build": os.path.basename(os.path.dirname(os.path.dirname(ident["path"]))),
            "version": M.msolve_version(test), "commit": commit, "cpu": M.cpu_model(), "cpu_type": M.cpu_type(),
            "host": _host(), "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "suite": rep.manifest[:16], "cases": rep.n_cases, "checks": len(rep.checks),
            "runs": rep.runs["test"], "seconds": round(rep.wall, 1),
            "ref": {"path": rep.ref["path"], "sha256": rep.ref["sha256"], "fingerprint": rep.ref["fingerprint"]}}


def record_pass(rep: Report, test, path=None, commit=MASTER_COMMIT) -> dict:
    """Append the PASS line of `test` to the registry (default qslib/msolve_passes.jsonl).  ValueError if the
    report is not a PASS."""
    if not rep.passed:
        raise ValueError("only a PASS is recorded")
    rec = pass_record(rep, test, commit)
    with open(path or M.REGISTRY, "a", encoding="utf-8") as fh:
        fh.write(M.json_dumps(rec) + "\n")
    return rec


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(prog="python -m qslib.msolve suite", description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ref", default=None, help="msolve 0.11.0 (default: reference_executable())")
    ap.add_argument("--test", default=None, help="the build under test (default: this machine's master build)")
    ap.add_argument("--workers", type=int, default=None, help="cores for parallel runs (default: the CPUs of this "
                                                              "process, at most 4)")
    ap.add_argument("--mem-mb", type=float, default=DEFAULT_BUDGET_MB,
                    help="memory budget of all msolve runs together, MB (default %d); each run is capped at its "
                         "case's measured mem_mb" % DEFAULT_BUDGET_MB)
    ap.add_argument("--cases", default=None, help="regular expression: only these cases (no record then)")
    ap.add_argument("--no-pitfalls", action="store_true", help="skip the parser pins (no record then)")
    ap.add_argument("--log", default=None, help="file for one JSON line per run")
    ap.add_argument("--record", nargs="?", const=M.REGISTRY, default=None,
                    help="on PASS append the build's line to this registry (default qslib/msolve_passes.jsonl)")
    ap.add_argument("--commit", default=MASTER_COMMIT, help="the commit the build was made from (recorded)")
    args = ap.parse_args(argv)
    ref = args.ref or reference_executable()
    test = args.test or next((c for c in M.master_candidates() if os.path.isfile(c)), None)
    for role, exe in (("ref", ref), ("test", test)):
        if not exe or not M._resolve(exe) or M.msolve_version(exe) is None:
            print("suite: the %s binary %s cannot be run" % (role, exe), file=sys.stderr)
            return 3
    ref, test = M._resolve(ref), M._resolve(test)
    if M.msolve_version(ref) != "0.11.0":
        print("suite: the reference %s is not the msolve 0.11.0 release" % M.display_path(ref), file=sys.stderr)
        return 2
    workers = args.workers or min(4, len(os.sched_getaffinity(0)))
    logf = open(args.log, "w", encoding="utf-8") if args.log else None
    try:
        rep = run_suite(ref, test, workers=workers, budget_mb=args.mem_mb, pattern=args.cases, log=logf,
                        pitfalls=not args.no_pitfalls)
    finally:
        if logf:
            logf.close()
    print(format_report(rep))
    if rep.passed:
        rec = pass_record(rep, test, args.commit)
        print("PASS-RECORD " + M.json_dumps(rec))
        if args.record:
            if args.cases or args.no_pitfalls:
                print("suite: a partial run (--cases, --no-pitfalls) is not recorded", file=sys.stderr)
            else:
                record_pass(rep, test, args.record, args.commit)
                print("recorded in %s" % M.display_path(os.path.abspath(args.record)))
    return 0 if rep.passed else 1
