"""The line check for guard weights (calibrator): an msolve run of a family at guard weight g = 1 against g = 4 on one
or two random generic lines of its parameters, in the run's own msolve mode, with a verdict.

Why (K70; swarm/M105/PRIOR_ART.md Sec. 4-5): substituting each guard (Rabinowitsch) variable z -> z^g made plane runs
2-20x cheaper, but no rule predicts g: the median unknown weight missed in both directions, and on some families
g = 1 is best.  g = 4 was within 1.7x of the best on every object where it ran, g = 1 was out of memory or 1.9-20x
slower on ten of them.  So the default is g = 4, overruled by this check: minutes on a line.  Lines give the sign, not
the size: a plane can gain far more (or less) than its line, and a line's peak memory says little about a
memory-bound plane (its largest matrix says more).

    python -m qslib.calibrate IN.ms --par P1[,P2,...] [--mode g2] [--linalg 2] [--pairs 0] [--threads 4] [options]

Every variant is a Kummer substitution of the input (or of the input with its guards written at weight 1), so a
`[1]` of any variant is a `[1]` of the input (fact 7ec0b7a5); the check reads costs and decides nothing about the
mathematics.  Its runs are calibration: a `[1]` here is a CLAIM mod p in another formulation.

Public:
    Settings, Variant, Verdict, Calibration     (dataclasses)
    make_lines(parsed, params, count=1, seed=104, specs=None)   [(label, description, line ParsedInput)]
    variant_polys(line, params, guards, g, scale=1)              the line's polynomials at guard weight g, scale
    calibrate(src, params, ...)                 runs the check, returns a Calibration (no printing; progress callback)
    verdict(cpu1, cpu4, mat1=None, mat4=None)  the rule (RULE_FACTOR, TWIN_MATRIX), a pure function
    cluster_command(argv, lane, out, cores=16, mem_gb=128, hours=6)   the shell_job.sbatch command for the cluster
"""
from __future__ import annotations

import dataclasses
import json
import os
import shlex
import shutil
import sys
import tempfile
import time

from . import msolve
from . import weights as W

__all__ = ["Settings", "Variant", "Verdict", "Calibration", "make_lines", "variant_polys", "calibrate", "verdict",
           "cluster_command", "DEFAULT_GUARDS", "GRID_GUARDS", "RULE_FACTOR", "TWIN_MATRIX"]

DEFAULT_GUARDS = (1, 4)
GRID_GUARDS = (1, 2, 4, 8)
RULE_FACTOR = 1.2        # g = 1 must take less CPU by more than this factor to overrule the default g = 4
TWIN_MATRIX = 1.5        # with a plain verdict: g = 4's largest matrix this much smaller -> g = 4 as a twin
MAX_GUARD = 64           # --grid doubles the heaviest guard weight while it is the best, up to this


@dataclasses.dataclass
class Settings:
    """msolve settings of the check, which should be the run's own (K60: rankings change with the pair cap): mode
    'g1' / 'g2', linalg (`-l`; None = msolve's default, exact), pairs (`-m`; 0 = none), threads; timeout per variant
    (s); cap_gb: a cap on msolve's resident memory per variant (None: none; a variant above it is unfinished); slack:
    a variant is stopped at slack x the best wall time so far on its line, but not before min_stop seconds (0: only
    the timeout); executable / require_pass as in qslib.msolve.run_msolve."""
    mode: str = "g2"
    linalg: int | None = None
    pairs: int = 0
    threads: int = 4
    timeout: float = 600.0
    cap_gb: float | None = 2.6
    slack: float = 3.0
    min_stop: float = 60.0
    executable: str | None = None
    require_pass: bool = True


@dataclasses.dataclass
class Variant:
    """One run of the check: line label, scale k of the unknowns, guard weight g, the input file and its sha256;
    finished (msolve gave an answer within the limits), status ('unit', 'basis', or 'unfinished: <why>'); wall s, cpu
    s (user + system of the msolve process, all threads; None if msolve did not start), f4_cpu (sum of the F4 rounds'
    CPU in the log), gb (peak resident memory), degree (highest degree of pairs selected: the closing degree when
    finished), zero reductions, rounds, the largest matrix (rows, cols, degree) from the log, stop (the time limit it
    ran under), summary (qslib.msolve's provenance line: input hash, build, binary)."""
    line: str
    scale: int
    g: int
    file: str
    sha256: str | None
    finished: bool
    status: str
    wall: float
    cpu: float | None
    f4_cpu: float
    gb: float | None
    degree: int
    zero: int
    rounds: int
    largest: tuple | None
    stop: float
    summary: str

    @property
    def cost(self) -> float:
        """CPU seconds: the process's, or the log's F4 sum when that is missing."""
        return self.cpu if self.cpu is not None else self.f4_cpu

    @property
    def matrix(self) -> int:
        """rows x cols of the largest matrix (0 if none was logged)."""
        return self.largest[0] * self.largest[1] if self.largest else 0


@dataclasses.dataclass(frozen=True)
class Verdict:
    """The rule's verdict: code 'weighted' (send g = 4), 'plain' (g = 1), 'plain+twin' (g = 1, and g = 4 as a twin
    when the run is likely memory-bound), 'both' (the line did not finish: send both forms, or check on the cluster),
    or 'none' (g = 1 and g = 4 were not both tried); send: the guard weights to send; text: one line with the
    reason."""
    code: str
    send: tuple
    text: str


def verdict(cpu1, cpu4, mat1=None, mat4=None) -> Verdict:
    """The rule (M105's draft for rules/CLUSTER.md): CPU seconds of g = 1 and g = 4 summed over the lines (None:
    unfinished on some line) and their largest matrices (rows x cols, the maximum over the lines; None or 0:
    unknown).  g = 1 only when it takes less CPU by more than RULE_FACTOR (1.2), with g = 4 as a twin when g = 4's
    largest matrix is at least TWIN_MATRIX (1.5) times smaller (a memory-bound plane may gain from it: the line's CPU
    sign is not the plane's memory); both forms when neither finished; g = 4 otherwise.  A heuristic for costs only."""
    if cpu1 is None and cpu4 is None:
        return Verdict("both", (1, 4), "BOTH: undecided, neither g = 1 nor g = 4 finished on the line; send both "
                                       "forms, or run the check on the cluster (--print-cluster)")
    if cpu1 is None:
        return Verdict("weighted", (4,), "WEIGHTED g = 4: g = 1 did not finish (g = 4 took %.0f CPU s)" % cpu4)
    if cpu4 is None:
        return Verdict("plain", (1,), "PLAIN g = 1: g = 4 did not finish (g = 1 took %.0f CPU s)" % cpu1)
    r = cpu4 / cpu1 if cpu1 > 0 else float("inf")
    if r > RULE_FACTOR:
        m = (mat1 / mat4) if mat1 and mat4 else None
        if m is not None and m >= TWIN_MATRIX:
            return Verdict("plain+twin", (1, 4), "PLAIN g = 1 (%.2fx less CPU than g = 4); g = 4 as a twin if the run "
                                                 "is likely memory-bound: its largest matrix is %.1fx smaller" % (r, m))
        return Verdict("plain", (1,), "PLAIN g = 1: %.2fx less CPU than g = 4%s" % (
            r, "" if m is None else " (g = 4's largest matrix %.1fx %s)" % (m if m >= 1 else 1 / m,
                                                                            "smaller" if m >= 1 else "larger")))
    return Verdict("weighted", (4,), "WEIGHTED g = 4: %s" % (
        "%.2fx less CPU than g = 1" % (1 / r) if r < 1 else "within %.2fx of g = 1 (the default holds)" % r))


@dataclasses.dataclass
class Calibration:
    """What calibrate() measured: the input (path, sha256), parameters, guards (Guard objects), the unknowns' weights,
    their median and lambda* (LambdaStar); the lines [(label, description)]; the variants (Variant, in run order); the
    settings; warnings (non-unit answers under -l 44, inconsistent answers, refused or skipped steps); the output
    directory (None if it was temporary and removed)."""
    source: str
    sha256: str
    params: tuple
    guards: tuple
    unknown_weights: dict
    median: int | None
    lam: W.LambdaStar
    lines: list
    variants: list
    settings: Settings
    warnings: list
    out_dir: str | None

    def score(self, scale: int, g: int):
        """CPU seconds summed over the lines of the variant (scale, g); None unless it finished on every line."""
        vs = [self._get(lab, scale, g) for lab, _ in self.lines]
        if any(v is None or not v.finished for v in vs):
            return None
        return sum(v.cost for v in vs)

    def matrix(self, scale: int, g: int):
        """The largest matrix (rows x cols) of the variant over the lines; None if it did not run on every line."""
        vs = [self._get(lab, scale, g) for lab, _ in self.lines]
        if any(v is None for v in vs):
            return None
        return max(v.matrix for v in vs)

    def _get(self, line, scale, g):
        for v in self.variants:
            if (v.line, v.scale, v.g) == (line, scale, g):
                return v
        return None

    @property
    def tried(self) -> list:
        """The (scale, g) pairs that ran, sorted."""
        return sorted({(v.scale, v.g) for v in self.variants})

    @property
    def pick(self):
        """(scale, g) with the least CPU summed over the lines among the variants finished on every line; None."""
        fin = [(self.score(*kg), kg) for kg in self.tried if self.score(*kg) is not None]
        return min(fin)[1] if fin else None

    @property
    def verdict(self) -> Verdict:
        """The rule's verdict (verdict()) on g = 1 against g = 4 at scale 1; code 'none' if either was not tried."""
        if (1, 1) not in self.tried or (1, 4) not in self.tried:
            return Verdict("none", (), "NONE: g = 1 and g = 4 at scale 1 were not both tried")
        return verdict(self.score(1, 1), self.score(1, 4), self.matrix(1, 1), self.matrix(1, 4))

    @property
    def complete(self) -> bool:
        """True if on every line at least one variant finished (the check has an answer)."""
        return all(any(v.finished for v in self.variants if v.line == lab) for lab, _ in self.lines)

    def to_json(self) -> dict:
        """A JSON-able record of the check (settings, lines, variants, pick, verdict, warnings)."""
        return dict(source=self.source, sha256=self.sha256, params=list(self.params),
                    guards=[dataclasses.asdict(g) for g in self.guards], unknown_weights=self.unknown_weights,
                    median=self.median, lambda_star=str(self.lam.value), K=self.lam.K, lines=self.lines,
                    settings=dataclasses.asdict(self.settings), variants=[dataclasses.asdict(v) for v in self.variants],
                    scores={"k%d_g%d" % kg: self.score(*kg) for kg in self.tried}, pick=self.pick,
                    verdict=dataclasses.asdict(self.verdict), warnings=self.warnings)


def make_lines(parsed, params, count: int = 1, seed: int = 104, specs=None) -> list:
    """The lines of the check: [(label, description, ParsedInput of the family on the line)].  No parameter: the input
    itself (label 'P0'); one parameter: the input is its own line ('L0'); two or more: `specs` [(a, b)] if given,
    else `count` lines random_lines(len(params), p, seed) (seed 104: the lines of swarm/M104/cal104.py and of M105's
    prior-art check).  ValueError (from restrict_to_line) for a line on which a row becomes constant.  Exact."""
    params = list(params)
    if len(params) <= 1:
        return [("P0" if not params else "L0", "the input itself (%d parameter%s)" % (len(params), "" if len(params)
                                                                                      == 1 else "s"), parsed)]
    lines = list(specs) if specs else W.random_lines(len(params), parsed.char, seed, count)
    out = []
    for n, (a, b) in enumerate(lines):
        L = W.restrict_to_line(parsed, params, a, b)
        desc = "(%s) = (%s)" % (", ".join(params), ", ".join("%s + %s t" % (x, y) for x, y in zip(a, b)))
        out.append(("L%d" % n, desc, L))
    return out


def variant_polys(line, params, guards, g: int, scale: int = 1) -> list:
    """The polynomials of `line` (a ParsedInput) with every guard (names of detected guards) at weight g (exponent set
    to g: weights.guard_reweighted) and every unknown's exponents times `scale` (Kummer).  The line's parameter (the
    first of `params`, if present) keeps weight 1.  Exact."""
    names = list(line.variables)
    polys = W.guard_reweighted(line, g, list(guards)) if guards else [dict(f) for f in line.polys]
    if scale != 1:
        skip = set(params) | set(guards)
        polys = W.kummer(polys, {v: scale for v in names if v not in skip}, names, line.char)
    return polys


def _run_variant(path, st: Settings, stop: float):
    ans_path, log_path = path[:-3] + ".answer", path[:-3] + ".log"
    run = msolve.run_msolve(path, ans_path, timeout=stop, mode=st.mode, threads=st.threads, linalg=st.linalg,
                            max_pairs=st.pairs, verbose=2, log_path=log_path, max_rss_gb=st.cap_gb,
                            executable=st.executable, require_pass=st.require_pass)
    try:
        prof = msolve.f4_profile(log_path, 60.0)
        t = prof.totals()
    except OSError:
        t = msolve.F4Segment()
    a = run.answer
    status = a.status if a.ok else "unfinished: %s" % a.reason
    return run, t, status


def calibrate(src, params, *, guards=None, guard_weights=DEFAULT_GUARDS, grid: bool = False, scales=None,
              lines: int = 1, seed: int = 104, line_specs=None, settings: Settings | None = None, out_dir=None,
              tag=None, keep_files: bool = True, progress=None) -> Calibration:
    """Run the line check on the msolve input `src` (strict format) with parameters `params` (names).

    guards       : names of guard variables (default: all detected by guard_variables; ValueError if none).
    guard_weights: the guard weights to compare at scale 1 (default (1, 4); the verdict needs 1 and 4).
    grid         : swarm/M104/cal104.py's grid instead: scales (default 1 and K = ceil(lambda*), 2 if K = 1) x guard
                   weights 1, 2, 4, 8, each scale's heaviest doubled while it is the best (up to 64).
    lines, seed, line_specs: make_lines (two or more parameters; one random line by default).
    settings     : Settings (the run's own msolve mode: mode, linalg, pairs, threads; limits).
    out_dir      : where the line inputs, answers and logs go; None: a temporary directory, removed at the end (the
                   Calibration's out_dir is then None).  keep_files=False removes the variants' inputs and answers
                   after each run (logs stay).
    progress     : called as progress(kind, payload) with kind 'start' (the Calibration before any run: input, guards,
                   weights, lambda*), 'line' ((label, description, ParsedInput)), 'variant' (Variant) or 'warning'
                   (text), for a caller that prints.
    Variants run in order g = 1, 4 (or the grid's) per line; each is stopped at slack x the best wall time so far
    on its line (Settings): a stopped variant is unfinished and never ranked.  Under -l 42 / 44 a non-unit answer is
    warned about (not sound); under exact linear algebra answers that differ between variants of one line ([1] and a
    basis: a Kummer substitution keeps [1]) are warned about as INCONSISTENT.  Evidence: measurements; single runs on
    one machine.  Does NOT check that the plane behaves as its line (K70: lines give the sign, not the size)."""
    st = settings or Settings()
    parsed, sha = W.read_input(src)
    params = list(params)
    found = W.guard_variables(parsed)
    gnames = [g.name for g in found] if guards is None else list(guards)
    if not gnames:
        raise ValueError("no guard variable: the input has no row z^d G - c (name them with guards=[...] only if "
                         "they have that shape)")
    gobjs = {g.name: g for g in found}
    missing = [g for g in gnames if g not in gobjs]
    if missing:
        raise ValueError("%s: not guard rows of the shape z^d G - c (z in no other row)" % missing)
    wts = W.read_weights(parsed)
    unk = W.unknown_variables(parsed, params, gnames)
    lam = W.lambda_star(parsed, params, gnames)
    med = W.median_unknown_weight(parsed, params, gnames)
    tag = tag or os.path.basename(os.fspath(src)).rsplit(".", 1)[0]
    tmp = out_dir is None
    out = tempfile.mkdtemp(prefix="qscal_") if tmp else os.fspath(out_dir)
    os.makedirs(out, exist_ok=True)
    warnings = []

    def warn(text):
        warnings.append(text)
        if progress:
            progress("warning", text)

    cal = Calibration(os.fspath(src), sha, tuple(params), tuple(gobjs[g] for g in gnames), {v: wts[v] for v in unk},
                      med, lam, [], [], st, warnings, None if tmp else out)
    if progress:
        progress("start", cal)
    try:
        if len(params) == 1 and lines > 1:
            warn("one parameter: the input is its own line; --lines %d ignored" % lines)
        L = make_lines(parsed, params, lines, seed, line_specs)
        del parsed
        for lab, desc, lp in L:
            cal.lines.append((lab, desc))
            if progress:
                progress("line", (lab, desc, lp))
        best = {}
        lpar = params[:1]

        def run(lab, lp, k, g):
            if cal._get(lab, k, g) is not None:
                return cal._get(lab, k, g)
            fn = os.path.join(out, "%s_%s_k%d_g%d.ms" % (tag, lab, k, g))
            info = msolve.write_input(fn, variant_polys(lp, lpar, gnames, g, k), lp.char, lp.variables,
                                      keep_unused=True)
            stop = st.timeout
            if st.slack and lab in best:
                stop = min(stop, max(st.min_stop, st.slack * best[lab]))
            r, t, status = _run_variant(fn, st, stop)
            v = Variant(lab, k, g, fn, info.sha256, r.answer.ok, status, round(r.seconds, 2),
                        None if r.cpu_seconds is None else round(r.cpu_seconds, 2), round(t.f4_cpu, 2),
                        None if not r.max_rss_kb else round(r.max_rss_kb / 2**20, 3), t.max_degree, t.zero, t.rounds,
                        t.largest[:3] if t.largest else None, stop, r.summary())
            if not keep_files:
                for f in (fn, fn[:-3] + ".answer"):
                    if os.path.exists(f):
                        os.remove(f)
            cal.variants.append(v)
            if v.finished:
                best[lab] = min(best.get(lab, float("inf")), r.seconds)
                if st.linalg in (42, 44) and v.status != msolve.UNIT:
                    warn("%s k=%d g=%d: a non-unit answer under -l %d is not sound; rerun with -l 2 before believing "
                         "it" % (lab, k, g, st.linalg))
                if st.linalg not in (42, 44):
                    others = {w.status for w in cal.variants if w.line == lab and w.finished}
                    if len(others) > 1:
                        warn("INCONSISTENT on %s: answers %s under exact linear algebra; a Kummer substitution keeps "
                             "[1], so one of these runs is wrong" % (lab, sorted(others)))
            if progress:
                progress("variant", v)
            return v

        if not grid:
            for lab, _, lp in L:
                for g in guard_weights:
                    run(lab, lp, 1, int(g))
        else:
            ks = list(scales) if scales else sorted({1, lam.K if lam.K > 1 else 2})
            for k in ks:
                for g in GRID_GUARDS:
                    for lab, _, lp in L:
                        run(lab, lp, k, g)
                while True:
                    tried = sorted(g for (kk, g) in cal.tried if kk == k)
                    fin = [g for g in tried if cal.score(k, g) is not None]
                    if not fin or min(fin, key=lambda g: cal.score(k, g)) != tried[-1] or tried[-1] >= MAX_GUARD:
                        break
                    for lab, _, lp in L:
                        run(lab, lp, k, 2 * tried[-1])
    finally:
        if tmp:
            shutil.rmtree(out, ignore_errors=True)
    return cal


def cluster_command(argv, lane: str, out: str, cores: int = 16, mem_gb: int = 128, hours: float = 6.0,
                    name: str | None = None) -> str:
    """The commands that run the same check on the cluster (rules/CLUSTER.md: the orchestrator submits): `argv` is
    the calibrator's own argument list (input and options, without --print-cluster / --out / --json / --threads /
    --cap); `out` the output directory on the cluster (e.g. ../out/<lane>/cal_<tag>).  Threads = cores, the memory cap
    per variant = mem_gb - 8, the job's limit `hours`; without --timeout in argv the time limit per variant is 45 % of
    the job's (two variants then fit; the workstation's default of 600 s would stop a line that needs the cluster
    again).  Returns the text (two lines: mkdir, sbatch through swarm/ORCH/cluster/shell_job.sbatch).  The input must
    exist in the cluster's checkout (regenerate it in the same command line, before the check, with a sha256 check).
    Reads nothing; checks nothing."""
    keep = []
    skip_next = False
    for x in argv:
        if skip_next:
            skip_next = False
            continue
        if x in ("--print-cluster",):
            continue
        if x in ("--out", "--json", "--threads", "--cap", "--lane", "--cores", "--mem", "--hours"):
            skip_next = True
            continue
        if x.split("=", 1)[0] in ("--out", "--json", "--threads", "--cap", "--lane", "--cores", "--mem", "--hours"):
            continue
        keep.append(x)
    if not any(x == "--timeout" or x.startswith("--timeout=") for x in keep):
        keep += ["--timeout", "%d" % max(600, int(0.45 * hours * 3600))]
    inner = "python -B -m qslib.calibrate %s --threads %d --cap %d --out %s --json %s/cal.json" % (
        " ".join(shlex.quote(x) for x in keep), cores, max(1, mem_gb - 8), shlex.quote(out), shlex.quote(out))
    h = int(hours)
    m = int(round((hours - h) * 60))
    name = name or "%s-cal" % lane
    return ("mkdir -p %s\nsbatch -p mit_preemptable -c %d --mem=%dG -t %02d:%02d:00 -J %s -o %s/cal.slurm.out "
            "swarm/ORCH/cluster/shell_job.sbatch %s %s" % (shlex.quote(out), cores, mem_gb, h, m, name,
                                                           shlex.quote(out), lane, shlex.quote(inner)))


def _fmt_variant(v: Variant) -> str:
    st = "UNIT" if v.status == msolve.UNIT else ("BASIS" if v.status == msolve.BASIS else "unfinished")
    return ("  %-3s k=%-2d g=%-3d %-10s wall %7.1f  cpu %8s  %6s GB  deg %-3d zero %-7d rounds %-6d largest %s%s"
            % (v.line, v.scale, v.g, st, v.wall, "%.1f" % v.cpu if v.cpu is not None else "-",
               "%.2f" % v.gb if v.gb is not None else "?", v.degree, v.zero, v.rounds,
               "%d x %d (deg %d)" % v.largest if v.largest else "-",
               "" if v.finished else "  [%s; limit %.0f s]" % (v.status.split(": ", 1)[-1], v.stop)))


def main(argv=None, _require_pass: bool = True) -> int:
    """Command line; exit status 0 (an answer on every line), 2 (refused: a non-generic line, no guard, bad
    options), 3 (some line had no finished variant: no answer).  _require_pass=False lets the tests run a stand-in
    msolve (qslib.msolve.run_msolve's require_pass); the command line has no such option."""
    import argparse
    argv = sys.argv[1:] if argv is None else list(argv)
    ap = argparse.ArgumentParser(prog="python -m qslib.calibrate", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", help="msolve input of the family (strict format), in the weighting to start from")
    ap.add_argument("--par", required=True, help="the parameters, comma-separated (weight 1 throughout)")
    ap.add_argument("--guard", default=None, help="guard variables (default: every row z^d G - c detected)")
    ap.add_argument("--guards", default=None, help="guard weights to compare (default 1,4)")
    ap.add_argument("--grid", action="store_true", help="cal104's grid: scales 1, ceil(lambda*) x g = 1, 2, 4, 8 (+)")
    ap.add_argument("--scales", default=None, help="with --grid: the scales (default 1 and ceil(lambda*))")
    ap.add_argument("--lines", type=int, default=1, help="random generic lines (two or more parameters)")
    ap.add_argument("--seed", type=int, default=104)
    ap.add_argument("--line", action="append", default=[],
                    help="a line a1,b1,a2,b2,... for (P_i) = (a_i + b_i t); repeatable; replaces the random ones")
    ap.add_argument("--mode", choices=["g1", "g2"], default="g2", help="the run's msolve mode (-g)")
    ap.add_argument("--linalg", type=int, default=None, help="msolve -l of the run (default msolve's, exact)")
    ap.add_argument("--pairs", type=int, default=0, help="msolve -m of the run (0: none)")
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--timeout", type=float, default=600.0, help="seconds per variant")
    ap.add_argument("--cap", type=float, default=2.6, help="GB of resident memory per variant (0: none)")
    ap.add_argument("--slack", type=float, default=3.0, help="stop a variant at SLACK x the line's best wall time")
    ap.add_argument("--min-stop", type=float, default=60.0, help="never stop a variant by slack before this (s)")
    ap.add_argument("--out", default=None, help="directory for inputs, answers and logs (default: temporary)")
    ap.add_argument("--tag", default=None)
    ap.add_argument("--json", default=None, help="write the record of the check to this file")
    ap.add_argument("--write", nargs="?", const="verdict", default=None,
                    help="write the full input at the verdict's guard weight(s) ('verdict', the default), at the "
                         "grid's pick ('pick') or at the given guard weights ('4' or '1,4') into --out")
    ap.add_argument("--msolve", default=None, help="msolve executable (default: this machine's admitted master)")
    ap.add_argument("--print-cluster", action="store_true",
                    help="print the cluster command for the same check and stop")
    ap.add_argument("--lane", default="ORCH", help="with --print-cluster: the lane of the job")
    ap.add_argument("--cores", type=int, default=16, help="with --print-cluster")
    ap.add_argument("--mem", type=int, default=128, help="with --print-cluster: GB")
    ap.add_argument("--hours", type=float, default=6.0, help="with --print-cluster")
    a = ap.parse_args(argv)
    params = [p for p in a.par.split(",") if p]
    if a.print_cluster:
        tag = a.tag or os.path.basename(a.input).rsplit(".", 1)[0]
        print(cluster_command(argv, a.lane, "../out/%s/cal_%s" % (a.lane, tag), a.cores, a.mem, a.hours,
                              "%s-cal-%s" % (a.lane, tag)))
        return 0
    if a.write and not a.out:
        print("refused: --write needs --out (the written input must not vanish with a temporary directory)")
        return 2
    try:
        gw = tuple(int(x) for x in a.guards.split(",")) if a.guards else DEFAULT_GUARDS
        if a.write and a.write not in ("verdict", "pick"):
            [int(x) for x in a.write.split(",")]          # refused before the runs, not after them
        specs = []
        for s in a.line:
            c = [int(x) for x in s.split(",")]
            if len(c) != 2 * len(params):
                raise ValueError("--line needs a1,b1,...,an,bn for %d parameters: %r" % (len(params), s))
            specs.append((tuple(c[0::2]), tuple(c[1::2])))
        st = Settings(mode=a.mode, linalg=a.linalg, pairs=a.pairs, threads=a.threads, timeout=a.timeout,
                      cap_gb=a.cap or None, slack=a.slack, min_stop=a.min_stop, executable=a.msolve,
                      require_pass=_require_pass)
    except ValueError as e:
        print("refused: %s" % e)
        return 2
    t0 = time.time()

    def progress(kind, x):
        if kind == "start":
            print("%s: sha256 %s" % (x.source, x.sha256))
            print("unknowns (weight as written) %s; parameters %s; guards %s; median unknown weight %s; lambda* = %s "
                  "(K = %d)" % (" ".join("%s:%d" % kv for kv in x.unknown_weights.items()), list(x.params),
                                ", ".join("%s (row %d, weight %d)" % (g.name, g.row, g.weight) for g in x.guards),
                                x.median, x.lam.value, x.lam.K))
            print("settings: -g %s, -l %s, -m %s, %d threads, timeout %.0f s, cap %s GB, slack %g (min %.0f s); %s"
                  % (a.mode[1], a.linalg if a.linalg is not None else "default (2, exact)", a.pairs or "none",
                     a.threads, a.timeout, a.cap or "none", a.slack, a.min_stop,
                     "grid" if a.grid else "guard weights %s at scale 1" % ",".join(map(str, gw))), flush=True)
        elif kind == "line":
            lab, desc, lp = x
            print("%s %s: %d equations, %d variables" % (lab, desc, len(lp.polys), len(lp.variables)), flush=True)
        elif kind == "variant":
            print(_fmt_variant(x), flush=True)
        else:
            print("!! %s" % x, flush=True)

    gsel = [g for g in a.guard.split(",") if g] if a.guard else None
    try:
        cal = calibrate(a.input, params, guards=gsel, guard_weights=gw, grid=a.grid,
                        scales=[int(x) for x in a.scales.split(",")] if a.scales else None, lines=a.lines,
                        seed=a.seed, line_specs=specs or None, settings=st, out_dir=a.out, tag=a.tag,
                        progress=progress)
    except (OSError, ValueError) as e:
        print("refused: %s" % e)
        return 2
    print("summary (CPU s summed over %d line(s); '-' = unfinished on some line; largest matrix over the lines):"
          % len(cal.lines))
    for kg in cal.tried:
        sc = cal.score(*kg)
        vs = [v for v in cal.variants if (v.scale, v.g) == kg and v.largest]
        big = max(vs, key=lambda v: v.matrix).largest if vs else None
        print("  k=%-2d g=%-3d %10s   largest %s" % (kg[0], kg[1], "%.1f" % sc if sc is not None else "-",
                                                    "%d x %d" % big[:2] if big else "-"))
    pick = cal.pick
    if a.grid or (pick and pick[0] != 1):
        print("PICK (least CPU): %s" % ("scale %d, guard weight %d" % pick if pick else "none"))
    v = cal.verdict
    print("VERDICT: %s" % v.text)
    print("(a line gives the sign, not the size: K70; %.0f s in all%s)" % (
        time.time() - t0, "; files in %s" % cal.out_dir if cal.out_dir else "; temporary files removed"))
    if a.write:
        if a.write == "verdict":
            targets = [(1, g) for g in v.send]
        elif a.write == "pick":
            targets = [pick] if pick else []
        else:
            targets = [(1, int(x)) for x in a.write.split(",")]
        if not targets:
            print("nothing written: no verdict or pick")
        parsed, _ = W.read_input(a.input)
        tag = a.tag or os.path.basename(a.input).rsplit(".", 1)[0]
        gn = [g.name for g in cal.guards]
        for k, g in targets:
            fn = os.path.join(a.out, "%s_k%d_g%d.ms" % (tag, k, g))
            info = msolve.write_input(fn, variant_polys(parsed, params, gn, g, k), parsed.char, parsed.variables,
                                      keep_unused=True)
            print("wrote %s (scale %d, guard weight %d): sha256 %s, %d bytes, lint %s" % (
                fn, k, g, info.sha256, info.nbytes, msolve.lint_file(fn).summary()))
    if a.json:
        with open(a.json, "w") as fh:
            json.dump(cal.to_json(), fh, indent=1, default=str)
    if not cal.complete:
        print("NO ANSWER: on some line no variant finished (unfinished runs are not rankings: more memory or time, "
              "or the cluster)")
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
