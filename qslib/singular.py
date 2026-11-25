"""Singular: a fail-closed runner, polynomials as Singular text, and a tested Groebner-basis check.

The counterpart of qslib.msolve for Singular (P1 of rounds/R11/qslib_check/PROPOSALS.md).  Singular carries on after
an error (it prints `   ? ...` lines and still reaches the end of the script, with exit status 0) and after an
allocation failure ("trying to restart": X41's run generic10Q_dp went on with an empty basis and printed its success
markers).  So positive markers are not enough: a run is `ok` only if

    Singular exited with status 0, was not killed (timeout, RSS watchdog, output limit),
    printed the end marker that run() appends (as its last line, once),
    printed no line that starts with `?` (an error) and no fatal text (FATAL: allocation failure, signal, restart,
    segmentation fault, flint exception, ...), in standard output or standard error,
    and every value emitted with emit() is complete and printed once.

Public:
    run(script, timeout=600, max_rss_gb=None, cores=None, log_path=None, ...) -> Run      (no `ulimit -v`: K31)
    emit(key, expr)        Singular code that prints string(expr) as the value `key` (Run.values[key])
    ring(char, variables, order='dp', params=())   'ring r = (0,t), (x,y), dp; short = 0;'
    poly(p, variables=None, char=None)   flint mpoly / {exponents: coefficient} / sympy / strict msolve string -> text
    ideal(polys, variables=None, char=None, name='I')   'ideal I = ...;'
    from_msolve_input(path)  ring and ideal of a strict .ms file (replaces the lanes' ms2sing.py)
    check_basis(G, F, char=, variables=, order=, params=(), both_ways=True)  -> BasisCheck: (G'1)-(G'3)
    singular_version(executable='Singular')   '4.4.1' (Singular --dump-versiontuple); None if it cannot be run
Command line:  python -m qslib.singular run SCRIPT --timeout S [--max-rss-gb G] [--log FILE]   (exit 3 if not ok)

Evidence level: what Singular computes over Q, Q(t) or F_p is exact when the run is ok; it is ONE engine.  The runner
is shared by lanes and referees for running and parsing (as qslib.msolve is); the mathematics of a referee's check
stays in the referee's own code (K57).  Only the standard library is imported at module level.
"""
from __future__ import annotations

import dataclasses
import hashlib
import os
import re
import resource
import select
import signal
import subprocess
import sys
import tempfile
import time
from fractions import Fraction

from . import exact
from .msolve import _capture, _file_id, _resolve, display_path

__all__ = ["FATAL", "Run", "SingularError", "BasisCheck", "run", "emit", "ring", "poly", "ideal",
           "from_msolve_input", "check_basis", "singular_version"]

#: texts that mark a failed run wherever they occur (lower case; from X41's singular_log_audit.py, plus K31's
#: "no more memory"): Singular prints some of them and then carries on
FATAL = ("flint exception", "unable to allocate memory", "segment fault", "segmentation fault", "bus error",
         "trying to restart", "singular : signal", "out of memory", "cannot allocate memory", "aborted (core dumped)",
         "no more memory", "killed")
_BEGIN, _END = "QSLIB_VALUE_BEGIN ", "QSLIB_VALUE_END "
_KEY = re.compile(r"[A-Za-z0-9_.:+-]+\Z")
_NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]*\Z")
OUTPUT_LIMIT = 256 * 2**20      # bytes of standard output and error kept; more: the run is killed (not ok)


class SingularError(RuntimeError):
    """A result was asked of a Singular run that is not ok."""


@dataclasses.dataclass(frozen=True)
class Run:
    """Record of one Singular run.

    ok          : True only if every condition of the module docstring holds; `reason` says which failed
    output      : standard output (the end marker included);  errors: standard error
    raw_values  : {key: text} of the emit() blocks as printed (also when the run is not ok, for diagnosis);
                  `values` returns the same but raises SingularError unless ok
    error_lines : the lines that start with `?`;  fatal_lines: the lines with a FATAL text
    returncode  : exit status (negative: killed by that signal); None if Singular was not started
    killed      : '' or why the runner killed it: 'timeout', 'rss' (the watchdog), 'output' (OUTPUT_LIMIT)
    seconds, peak_rss_kb (the child's peak resident memory), rlimit_as (inherited address-space limit; -1 none)
    script_sha256: sha256 of the file Singular ran (the script with the end marker and `quit;`)
    script_path : where it was kept (None: a temporary file, removed);  command: what was run
    binary      : the Singular executable, resolved;  version: singular_version of it (e.g. '4.4.1')"""
    ok: bool
    reason: str
    output: str
    errors: str
    raw_values: dict
    error_lines: tuple
    fatal_lines: tuple
    returncode: int | None
    killed: str
    seconds: float
    peak_rss_kb: int | None
    rlimit_as: tuple
    script_sha256: str
    script_path: str | None
    command: tuple
    binary: str | None
    version: str | None

    @property
    def timed_out(self) -> bool:
        """True if the timeout killed the run."""
        return self.killed == "timeout"

    @property
    def values(self) -> dict:
        """{key: text} of the values the script emitted; SingularError unless the run is ok."""
        if not self.ok:
            raise SingularError("the Singular run is not ok (%s)" % self.reason)
        return dict(self.raw_values)

    def value(self, key: str) -> str:
        """One emitted value; SingularError unless the run is ok, KeyError if the script did not emit it."""
        return self.values[key]

    def __bool__(self):
        raise TypeError("a Singular Run has no truth value: use .ok")

    def summary(self) -> str:
        """One line for a log: OK or FAILED (reason), the script's sha256 (16 hex digits), the Singular build and
        binary ($HOME written as ~), wall time and peak memory."""
        return "%s; script sha256 %s; Singular %s %s; %.1f s; peak %s" % (
            "OK" if self.ok else "FAILED (%s)" % self.reason, self.script_sha256[:16], self.version or "unknown",
            display_path(self.binary) if self.binary else "(not found)", self.seconds,
            "%.2f GB" % (self.peak_rss_kb / 2**20) if self.peak_rss_kb else "?")


_VERSIONS = {}


def singular_version(executable: str = "Singular"):
    """Version of the Singular binary `executable` (default: the one on PATH), e.g. '4.4.1', from
    `Singular --dump-versiontuple`; None if it cannot be run.  Probed once per binary file per process (20 s at most)."""
    path = _resolve(executable)
    ident = _file_id(path) if path else None
    if ident is None:
        return None
    key = (path, ident)
    if key not in _VERSIONS:
        out = _capture([path, "--dump-versiontuple"])
        m = re.search(r"(\d+\.\d+(?:\.\d+)?)", out or "")
        _VERSIONS[key] = m.group(1) if m else None
    return _VERSIONS[key]


def _rss_kb(pid):
    try:
        with open("/proc/%d/status" % pid) as fh:
            for line in fh:
                if line.startswith("VmRSS:"):
                    return int(line.split()[1])
    except (OSError, ValueError, IndexError):
        pass
    return 0


def _parse_values(lines):
    """{key: text} of the emit() blocks, and a list of problems (a key twice, a block not closed)."""
    values, problems, key, buf = {}, [], None, []
    for line in lines:
        if line.startswith(_BEGIN):
            if key is not None:
                problems.append("value %r is not closed" % key)
            key, buf = line[len(_BEGIN):].strip(), []
        elif line.startswith(_END):
            k = line[len(_END):].strip()
            if key is None or k != key:
                problems.append("value %r ends without its beginning" % k)
            else:
                if key in values:
                    problems.append("value %r printed twice" % key)
                values[key] = "\n".join(buf)
            key = None
        elif key is not None:
            buf.append(line)
    if key is not None:
        problems.append("value %r is not closed" % key)
    return values, problems


def run(script: str, timeout: float = 600, max_rss_gb: float | None = None, cores: str | None = None,
        log_path=None, script_path=None, executable: str = "Singular", output_limit: int | None = None) -> Run:
    """Run a Singular script, fail-closed.  Returns a Run; never raises for a failed run.

    script     : Singular code.  The runner appends `print("<end marker>"); quit;` and runs
                 `Singular -q --no-warn --no-rc FILE` with standard input closed, in a process group of its own.
    timeout    : seconds (default 600); at expiry the process group is killed (not ok).
    max_rss_gb : RSS watchdog: the process group is killed when Singular's resident memory exceeds it (polled every
                 0.1 s; not ok).  None: no watchdog.  No `ulimit -v` is ever set (K31: Singular hangs or aborts
                 under an address-space limit); an inherited one is recorded in Run.rlimit_as.
    cores      : CPU list for `taskset -c` (e.g. '12-15').
    log_path   : file for everything Singular prints, written as it arrives (standard output and error
                 interleaved; at most output_limit bytes), so that a long run can be watched.
    script_path: where to write the script (kept); default a temporary file, removed after the run.
    output_limit: bytes of output kept before the run is killed (default OUTPUT_LIMIT, 256 MB).
    Emit results with emit(key, expr) inside the script and read them from Run.values after checking Run.ok."""
    if not timeout or timeout <= 0:
        raise ValueError("a positive timeout is required")
    limit = OUTPUT_LIMIT if output_limit is None else int(output_limit)
    marker = "QSLIB_END_" + hashlib.sha256(script.encode()).hexdigest()[:16]
    text = script.rstrip() + "\n" + 'print("%s");\nquit;\n' % marker
    data = text.encode()
    sha = hashlib.sha256(data).hexdigest()
    binary = _resolve(executable)
    version = singular_version(binary) if binary else None
    rl = resource.getrlimit(resource.RLIMIT_AS)
    rlimit = tuple(-1 if v == resource.RLIM_INFINITY else int(v) for v in rl)
    tmpdir = None
    if script_path is None:
        tmpdir = tempfile.mkdtemp(prefix="qslib_singular_")
        path = os.path.join(tmpdir, "script.sing")
    else:
        path = os.fspath(script_path)
    with open(path, "wb") as fh:
        fh.write(data)
    cmd = (["taskset", "-c", str(cores)] if cores else []) + [executable, "-q", "--no-warn", "--no-rc", path]

    def record(ok, reason, out=b"", err=b"", rc=None, killed="", seconds=0.0, rss=None, values=None, errl=(),
               fatl=()):
        return Run(ok, reason, out.decode("utf-8", "replace"), err.decode("utf-8", "replace"), values or {},
                   tuple(errl), tuple(fatl), rc, killed, seconds, rss, rlimit, sha,
                   None if tmpdir else path, tuple(cmd), binary, version)

    logf = open(os.fspath(log_path), "wb") if log_path is not None else None
    try:
        t0 = time.monotonic()
        try:
            proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                    start_new_session=True)
        except OSError as e:
            return record(False, "cannot start %s: %s" % (cmd[0], e.strerror))
        out_fd, err_fd = proc.stdout.fileno(), proc.stderr.fileno()
        streams = {out_fd: bytearray(), err_fd: bytearray()}
        for fd in streams:
            os.set_blocking(fd, False)
        open_fds, killed, total, last_poll = set(streams), "", 0, 0.0
        deadline = t0 + timeout
        rss_limit = None if max_rss_gb is None else max_rss_gb * 2**20
        while True:
            if open_fds:
                ready = select.select(list(open_fds), [], [], 0.05)[0]
                for fd in ready:
                    try:
                        chunk = os.read(fd, 1 << 16)
                    except BlockingIOError:
                        continue
                    if not chunk:
                        open_fds.discard(fd)
                        continue
                    streams[fd] += chunk
                    if logf is not None and total < limit:
                        logf.write(chunk[:limit - total])
                        logf.flush()
                    total += len(chunk)
            else:
                time.sleep(0.02)
            pid, status, ru = os.wait4(proc.pid, os.WNOHANG)
            if pid:
                break
            now = time.monotonic()
            if now >= deadline:
                killed = "timeout"
            elif total > limit:
                killed = "output"
            elif rss_limit is not None and now - last_poll >= 0.1:
                last_poll = now
                if _rss_kb(proc.pid) > rss_limit:
                    killed = "rss"
            if killed:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                pid, status, ru = os.wait4(proc.pid, 0)
                break
        rc = os.waitstatus_to_exitcode(status)
        proc.returncode = rc
        seconds = time.monotonic() - t0
        for fd in list(open_fds):                 # what is left in the pipes (bounded)
            for _ in range(64):
                try:
                    chunk = os.read(fd, 1 << 16)
                except BlockingIOError:
                    break
                if not chunk:
                    break
                streams[fd] += chunk
                if logf is not None and total < limit:
                    logf.write(chunk[:limit - total])
                total += len(chunk)
        proc.stdout.close()
        proc.stderr.close()
    finally:
        if logf is not None:
            logf.close()
        if tmpdir is not None:
            try:
                os.remove(path)
                os.rmdir(tmpdir)
            except OSError:
                pass
    out, err = bytes(streams[out_fd][:limit]), bytes(streams[err_fd][:limit])
    out_s, err_s = out.decode("utf-8", "replace"), err.decode("utf-8", "replace")
    lines = out_s.split("\n")
    all_lines = lines + err_s.split("\n")
    errl = [ln.strip() for ln in all_lines if ln.lstrip().startswith("?")]
    fatl = [ln.strip() for ln in all_lines if any(f in ln.lower() for f in FATAL)]
    values, problems = _parse_values(lines)
    tail = [ln for ln in lines if ln.strip()]
    rss = int(ru.ru_maxrss)
    reasons = []
    if killed:
        reasons.append({"timeout": "timeout after %g s (killed)" % timeout,
                        "rss": "resident memory above %g GB (killed by the watchdog)" % (max_rss_gb or 0),
                        "output": "more than %d bytes of output (killed)" % limit}[killed])
    elif rc != 0:
        reasons.append("exit status %d" % rc if rc > 0 else "killed by signal %d" % -rc)
    if errl:
        reasons.append("%d error line(s) starting with '?', first: %s" % (len(errl), errl[0][:120]))
    if fatl:
        reasons.append("fatal text: %s" % fatl[0][:120])
    if not killed and rc == 0:
        if sum(1 for ln in lines if ln.strip() == marker) != 1 or not tail or tail[-1].strip() != marker:
            reasons.append("the end marker is missing or not the last line (the script stopped early?)")
    reasons += problems
    return record(not reasons, "; ".join(reasons), out, err, rc, killed, seconds, rss, values, errl, fatl)


def emit(key: str, expr: str) -> str:
    """Singular code that prints `string(expr)` as the value `key` of Run.values (polynomials with `*` and `^`:
    short = 0 is set in the current ring first).  key: letters, digits and `_.:+-`; expr: any Singular expression.
    A key emitted twice makes the run not ok."""
    if not _KEY.match(key):
        raise ValueError("a value key is made of letters, digits and _.:+- : %r" % (key,))
    return ('if (defined(basering)) { short = 0; } print("%s%s"); print(string(%s)); print("%s%s");\n'
            % (_BEGIN, key, expr, _END, key))


def _check_names(names, what):
    names = tuple(names)
    bad = [n for n in names if not isinstance(n, str) or not _NAME.match(n)]
    if bad or len(set(names)) != len(names):
        raise ValueError("%s must be distinct identifiers: %r" % (what, names))
    return names


def ring(char: int, variables, order: str = "dp", params=(), name: str = "r") -> str:
    """Singular text that defines a ring and makes it print polynomials with `*` and `^`:
    ring(0, ['x', 'y'], params=['t']) == 'ring r = (0,t), (x,y), dp; short = 0;'.
    char: 0 or a prime; order: a Singular ordering such as 'dp', 'lp', '(dp(3),dp(1))'; params: names of the
    parameters (coefficient field Q(t) or F_p(t))."""
    if not isinstance(char, int) or isinstance(char, bool) or char < 0 or (char and not exact.is_prime(char)):
        raise ValueError("characteristic must be 0 or a prime: %r" % (char,))
    variables = _check_names(variables, "variables")
    params = _check_names(params, "parameters")
    if not variables or set(variables) & set(params):
        raise ValueError("a ring needs variables, distinct from its parameters")
    _check_names([name], "the ring name")
    if name in variables or name in params:
        raise ValueError("the ring name %r is also a variable or parameter" % name)
    if not re.fullmatch(r"[A-Za-z0-9_(), ]+", order):
        raise ValueError("not a Singular ordering: %r" % (order,))
    field = "(%s)" % ",".join((str(char),) + params) if params else str(char)
    return "ring %s = %s, (%s), %s; short = 0;" % (name, field, ",".join(variables), order)


def _coef_text(c):
    return "%d" % c.numerator if c.denominator == 1 else "(%d/%d)" % (c.numerator, c.denominator)


def poly(p, variables=None, char: int | None = None) -> str:
    """Singular text of one polynomial.  p: a python-flint mpoly, a sympy expression / Poly, a dict
    {exponent tuple: coefficient} or a string in the strict msolve grammar (dict and string need `variables`).
    Rational coefficients are written as `(a/b)*monomial` (Singular reads `x^2/3` as x^(2/3)); integers of any size
    are written in full (Singular reads them exactly, also in characteristic p).  char: if given (a prime), the
    coefficients are reduced mod char first (ZeroDivisionError if char divides a denominator); a flint polynomial
    over Z/m needs char = m or None.  The zero polynomial is '0'."""
    from .msolve import _terms_of
    names, terms, modulus = _terms_of(p, variables)
    _check_names(names, "variables")
    if char is not None and modulus is not None and modulus != char:
        raise ValueError("a polynomial over Z/%d cannot be written in characteristic %d" % (modulus, char))
    if char:
        terms = {m: Fraction(exact.mod_p(c, char)) for m, c in terms.items()}
        terms = {m: c for m, c in terms.items() if c}
    if not terms:
        return "0"
    out = []
    for mon in sorted(terms, key=lambda m: (-sum(m), tuple(-e for e in m))):
        c = terms[mon]
        vs = "*".join(n if e == 1 else "%s^%d" % (n, e) for n, e in zip(names, mon) if e)
        a = abs(c)
        body = (_coef_text(a) if not vs else vs if a == 1 else _coef_text(a) + "*" + vs)
        out.append(("-" if c < 0 else "+") + body)
    s = "".join(out)
    return s[1:] if s.startswith("+") else s


def ideal(polys, variables=None, char: int | None = None, name: str = "I") -> str:
    """'ideal I = f1,\\nf2,...;' with each polynomial written by poly().  ValueError if `name` is a variable of the
    generators: Singular would read that variable as the new, still empty ideal (`ideal I = I - 1;` is the ideal
    (-1)), silently."""
    _check_names([name], "the ideal name")
    gens = [poly(f, variables, char) for f in polys]
    word = re.compile(r"(?<![A-Za-z0-9_])%s(?![A-Za-z0-9_])" % re.escape(name))
    if any(word.search(g) for g in gens):
        raise ValueError("the ideal name %r is a variable of its generators: choose another name" % name)
    return "ideal %s = %s;" % (name, ",\n".join(gens) if gens else "0")


def from_msolve_input(path, ring_name: str = "r", ideal_name: str = "I", order: str = "dp"):
    """(ring text, ideal text) of a strict msolve input file: the same variables in the same order, the same
    characteristic, the polynomials as written (qslib.msolve.parse_input).  ValueError if the file has lint errors
    (its meaning for msolve is then not known)."""
    from .msolve import parse_input
    path = os.fspath(path)
    with open(path, encoding="utf-8", errors="replace", newline="") as fh:
        parsed = parse_input(fh.read(), path)
    if not parsed.report.ok:
        raise ValueError("%s is not a strict msolve input: %s" % (path, parsed.report.summary()))
    if ideal_name in parsed.variables:
        raise ValueError("%s has a variable %r: pass another ideal_name" % (path, ideal_name))
    return (ring(parsed.char, parsed.variables, order, name=ring_name),
            ideal(parsed.polys, parsed.variables, None, ideal_name))


@dataclasses.dataclass(frozen=True)
class BasisCheck:
    """Result of check_basis.  is_gb, F_in_G, G_in_F: True / False, or None if not computed (G_in_F without
    both_ways) or if the run is not ok; remainders: {name: number of non-zero remainders}; run: the Singular Run.
    holds: G is a Groebner basis and generates the same ideal as F (F_in_G and, with both_ways, G_in_F);
    SingularError if the run is not ok."""
    is_gb: bool | None
    F_in_G: bool | None
    G_in_F: bool | None
    remainders: dict
    run: Run

    @property
    def ok(self) -> bool:
        """True if Singular gave a complete answer."""
        return self.run.ok

    @property
    def holds(self) -> bool:
        """is_gb and F_in_G (and G_in_F if it was checked); SingularError if the run is not ok."""
        if not self.run.ok:
            raise SingularError("the Singular check did not finish (%s)" % self.run.reason)
        return bool(self.is_gb and self.F_in_G and self.G_in_F is not False)


def check_basis(G, F, *, char: int, variables, order: str = "dp", params=(), both_ways: bool = True,
                timeout: float = 600, max_rss_gb: float | None = None, cores: str | None = None,
                log_path=None) -> BasisCheck:
    """Is G a Groebner basis of the ideal generated by F, for `order`?  Singular over Q, F_p, Q(params) or
    F_p(params): the checks (G'1)-(G'3) of M85's frecon.py in one function.

        is_gb  (G'1): lead(std(G)) and lead(G) generate the same monomial ideal (both inclusions are tested), i.e.
                      G is a Groebner basis of the ideal (G);
        F_in_G (G'2): every element of F reduces to 0 modulo std(G), i.e. (F) is contained in (G) (with is_gb this
                      is the reduction modulo G itself);
        G_in_F       : (both_ways) every element of G reduces to 0 modulo std(F), i.e. (G) is contained in (F).
    (G'3) of M85 is check_basis(G mod q, F mod q, char=q, ...) at a hold-out prime q.

    G, F: lists of polynomials in any form poly() accepts (dicts and strings over variables + params); a
    coefficient in the parameters is written as a polynomial in them (clear denominators in Q[params] first).
    Returns a BasisCheck; `holds` raises SingularError when Singular did not finish (timeout, memory, error).
    With params the statement is over the FIELD Q(params) (F_p(params)): every non-zero polynomial in the parameters
    is a unit, so it holds for all but finitely many parameter values and says nothing at the others ((t*x) = (x)
    over Q(t), not at t = 0); for a statement over Q[params] put the parameters among the variables.
    Evidence: exact (one engine, Singular) when the run is ok; for a decisive claim the referee checks in its own
    code (K57).  Not checked: that G is reduced or monic."""
    names = _check_names(tuple(variables) + tuple(params), "variables and parameters")
    if any(n.startswith("QSLIB_") for n in names):
        raise ValueError("names starting with QSLIB_ are reserved for check_basis's own identifiers")
    char_poly = char if (char and not params) else None
    # the script's identifiers carry the prefix QSLIB_: an ideal named like a ring variable (G, F, ...) would shadow
    # it while later generators are read (referee of M90: variables x, G gave holds True for (x) = (x, G))
    script = "\n".join([
        ring(char, variables, order, params, name="QSLIB_r"),
        ideal(G, names, char_poly, "QSLIB_G"),
        ideal(F, names, char_poly, "QSLIB_F"),
        "ideal QSLIB_LG = lead(QSLIB_G); ideal QSLIB_S = std(QSLIB_G); ideal QSLIB_LS = lead(QSLIB_S);",
        'attrib(QSLIB_LS, "isSB", 1); ideal QSLIB_LGs = std(QSLIB_LG);',
        emit("lead_G_outside_lead_stdG", "size(reduce(QSLIB_LG, QSLIB_LS))"),
        emit("lead_stdG_outside_lead_G", "size(reduce(QSLIB_LS, QSLIB_LGs))"),
        emit("F_outside_G", "size(reduce(QSLIB_F, QSLIB_S))"),
        emit("n_F", "ncols(QSLIB_F)"), emit("n_G", "ncols(QSLIB_G)"),
    ] + (["ideal QSLIB_SF = std(QSLIB_F);", emit("G_outside_F", "size(reduce(QSLIB_G, QSLIB_SF))")]
         if both_ways else []))
    r = run(script, timeout=timeout, max_rss_gb=max_rss_gb, cores=cores, log_path=log_path)
    if not r.ok:
        return BasisCheck(None, None, None, {}, r)
    try:
        rem = {k: int(v) for k, v in r.values.items()}
    except ValueError:
        return BasisCheck(None, None, None, {}, dataclasses.replace(r, ok=False, reason="a count is not an integer"))
    is_gb = rem["lead_G_outside_lead_stdG"] == 0 and rem["lead_stdG_outside_lead_G"] == 0
    return BasisCheck(is_gb, rem["F_outside_G"] == 0, (rem["G_outside_F"] == 0) if both_ways else None, rem, r)


def _main(argv=None) -> int:
    """run SCRIPT --timeout S [--max-rss-gb G] [--cores LIST] [--log FILE]: run a Singular script with the
    fail-closed runner and print its summary and emitted values; exit status 0 if the run is ok, 3 if not."""
    import argparse
    ap = argparse.ArgumentParser(prog="python -m qslib.singular", description=_main.__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("run", help="run a Singular script fail-closed")
    pr.add_argument("script")
    pr.add_argument("--timeout", type=float, required=True, help="seconds (required)")
    pr.add_argument("--max-rss-gb", type=float, default=None)
    pr.add_argument("--cores", default=None)
    pr.add_argument("--log", default=None, help="file for Singular's output")
    pr.add_argument("--singular", default="Singular", help="Singular executable")
    args = ap.parse_args(argv)
    with open(args.script, encoding="utf-8") as fh:
        script = fh.read()
    r = run(script, timeout=args.timeout, max_rss_gb=args.max_rss_gb, cores=args.cores, log_path=args.log,
            executable=args.singular)
    print("singular: %s" % r.summary())
    for k, v in r.raw_values.items():
        v1 = " ".join(v.split())
        print("   value %s: %s" % (k, v1[:300] + (" ..." if len(v1) > 300 else "")))
    if not r.ok:
        print("   last output: %s" % " | ".join(ln for ln in r.output.strip().split("\n")[-3:])[:300])
    return 0 if r.ok else 3


if __name__ == "__main__":
    sys.exit(_main())
