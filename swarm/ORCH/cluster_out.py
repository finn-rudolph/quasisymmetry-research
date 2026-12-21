#!/usr/bin/env python3
"""Draft the OUT row of finished cluster jobs and copy their small logs, stripped (orchestrator; rules/CLUSTER.md).

Usage (from the repository root; python 3.12, standard library only):

  swarm/ORCH/cluster_out.py LANE/REQUEST JOBID [JOBID ...] [-o OUTDIR ...] [--dest DIR] [--meaning "TEXT" [--append]]
  swarm/ORCH/cluster_out.py M52/IIA10 29682733 -o M52/IIA10_65519_B           # prints the draft row, copies the logs

  -o OUTDIR      the job's output directory on the cluster, relative to ~/orcd/scratch/orch/out/ (absolute or ~/...
                 also accepted; a path ending in .out names the Slurm log itself); once for all jobs or once per job,
                 in order. Not needed when sacct reports the job's StdOut path.
  --dest DIR     where the logs go (default rounds/<current>/cluster_out/<lane>_<request>/): one <outdir>_<jobid>.txt
                 per job (sacct record, Slurm log, answer heads, msolve log tails; never inputs, never over 1 MB)
  --meaning TXT  replaces the closing placeholder "MEANING: <orchestrator>" of the row
  --append       append the row to rounds/<current>/JOBS.md (only with --meaning, only for jobs that have ended)
  --from-dir D   offline (tests): D/whoami.txt, D/sacct.txt (`sacct -P` output with its header line) and D/fs/, a copy
                 of the cluster's files at their absolute paths (X.out and X.log may be stored as X.out.txt, X.log.txt)
  --now, --jobs-md  for tests: the row's time (default: the workstation clock), the JOBS.md that --append writes

On the cluster it only reads (`timeout 90 ssh -o BatchMode=yes engaging`): whoami, sacct, and a fixed reader script
(READER below: stat, head, tail, cat). The copies and the row are stripped with exactly the substitutions of
rules/CLUSTER.md plus the cluster user name (from `whoami`); the written files are then scanned, and the run is refused
if a user name, a /home/ path or an e-mail address remains. GB = kB / 10^6, as in earlier rows. Exit status: 0 done;
1 error (ssh, sacct, no log found); 2 usage; 3 refused by the scan (the files just written are deleted).
"""
from __future__ import annotations

import argparse
import dataclasses
import datetime
import getopt
import os
import posixpath
import re
import secrets
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SSH = ("timeout", "90", "ssh", "-o", "BatchMode=yes", "engaging")
OUT_ROOT = "~/orcd/scratch/orch/out"
CHECKOUT = "~/orcd/scratch/orch/mhd"          # the orchestrator's checkout: the jobs' working directory
COPY_LIMIT = 1_000_000                        # no copied file above 1 MB
PLACEHOLDER = "MEANING: <orchestrator>"
SACCT_FIELDS = ("JobID", "JobName", "Partition", "State", "ExitCode", "Elapsed", "Timelimit", "Start", "End",
                "Restarts", "NodeList", "AllocCPUS", "ReqMem", "MaxRSS", "WorkDir", "StdOut")
NOT_ENDED = ("PENDING", "RUNNING", "REQUEUED", "REQUEUE_FED", "REQUEUE_HOLD", "RESIZING", "SUSPENDED", "CONFIGURING",
             "COMPLETING", "STOPPED", "SIGNALING", "STAGE_OUT")

# The only script run on the cluster besides `whoami` and `sacct`. READ-ONLY: stat, head, tail, cat and a glob.
# Arguments: a nonce, then OP:PATH items; OP is ls (size, name and first line of each *.out file of a directory), cat
# (the whole file, or its first 200 kB and last 600 kB if it is larger than 900 kB), head (first 1200 bytes) or tail
# (last 60 lines, from the last 30 kB). Each item is printed between "@@<nonce> BEGIN <i>" and "@@<nonce> END <i> <status>".
READER = r"""set -u
n=$1; shift
i=0
for a in "$@"; do
  op=${a%%:*}; p=${a#*:}
  case $p in "~") p=$HOME ;; "~/"*) p=$HOME/${p#"~/"} ;; esac
  echo "@@$n BEGIN $i"
  st=missing
  if [ "$op" = ls ]; then
    if [ -d "$p" ]; then
      st=ok
      for f in "$p"/*.out; do
        [ -f "$f" ] || continue
        printf '%s\t%s\t%s\n' "$(stat -c %s -- "$f")" "${f##*/}" "$(head -c 300 -- "$f" | head -n 1)"
      done
    fi
  elif [ -f "$p" ] && [ -r "$p" ]; then
    sz=$(stat -c %s -- "$p"); st="ok $sz"
    case $op in
      cat) if [ "$sz" -le 900000 ]; then cat -- "$p"; else head -c 200000 -- "$p"; echo; echo "@@$n GAP"; tail -c 600000 -- "$p"; fi ;;
      head) head -c 1200 -- "$p" ;;
      tail) tail -c 30000 -- "$p" | tail -n 60 ;;
      *) st=badop ;;
    esac
  fi
  echo
  echo "@@$n END $i $st"
  i=$((i + 1))
done
"""


class Fail(Exception):
    def __init__(self, msg: str, code: int = 1):
        super().__init__(msg)
        self.code = code


# ---------------------------------------------------------------------------------------------------------------------
# stripping and scanning
# ---------------------------------------------------------------------------------------------------------------------

_SUBST = ((re.compile(r"/home/[^ ]*"), "~"),                                        # rules/CLUSTER.md, sed -E,
          (re.compile(r"/orcd/scratch/orcd/[0-9]+/[a-z0-9]+"), "~/orcd/scratch"),   # line by line, in this order
          (re.compile(r"/orcd/pool/[0-9]+/[a-z0-9]+"), "~/orcd/pool"),
          (re.compile(r"CANCELLED by [0-9]+"), "CANCELLED by <uid>"))             # slurm prints the numeric uid
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")


def strip_text(text: str, user: str) -> str:
    """The substitutions of rules/CLUSTER.md (per line, as sed does), then every occurrence of the cluster user name
    (any case) -> <user>."""
    lines = text.split("\n")
    for k, line in enumerate(lines):
        for pat, rep in _SUBST:
            line = pat.sub(rep, line)
        lines[k] = line
    text = "\n".join(lines)
    if user:
        text = re.sub(re.escape(user), "<user>", text, flags=re.IGNORECASE)
    return text


def find_leaks(text: str, user: str) -> list[str]:
    """What must not be committed and is still in `text` (line numbers only, never the text itself)."""
    found = []
    for no, line in enumerate(text.split("\n"), 1):
        if user and user.lower() in line.lower():
            found.append("line %d: the cluster user name" % no)
        if "/home/" in line:
            found.append("line %d: a /home/ path" % no)
        if re.search(r"/orcd/scratch/orcd/[0-9]+/(?!<user>)", line):
            found.append("line %d: a scratch path with a user directory" % no)
        # Our own result directories (cluster_out/X330_shared/ for request X330/shared) are not group directories.
        probe = re.sub(r"cluster_out/[A-Za-z0-9]+_[A-Za-z0-9_-]+/", "cluster_out/", line)
        if re.search(r"/orcd/pool/[0-9]+/[A-Za-z0-9]", line) or "_shared/" in probe:
            found.append("line %d: a pool path with a user or group directory" % no)
        if EMAIL.search(line):
            found.append("line %d: an e-mail address" % no)
    return found


# ---------------------------------------------------------------------------------------------------------------------
# cluster access (read-only)
# ---------------------------------------------------------------------------------------------------------------------

@dataclasses.dataclass
class Item:
    status: str           # ok, missing, badop
    size: int | None
    text: str


def parse_reader(out: str, nonce: str, n: int) -> list[Item]:
    items, pos = [], 0
    for i in range(n):
        begin = "@@%s BEGIN %d\n" % (nonce, i)
        k = out.find(begin, pos)
        end = "\n@@%s END %d " % (nonce, i)
        j = out.find(end, k + len(begin)) if k >= 0 else -1
        if j < 0:
            raise Fail("the reader's output is incomplete (item %d)" % i)
        start = k + len(begin)
        eol = out.find("\n", j + len(end))
        status = out[j + len(end):eol if eol >= 0 else len(out)].split()
        pos = j + len(end)
        text = out[start:j].replace("\n@@%s GAP\n" % nonce,
                                    "\n[... cluster_out.py: the middle of this file (over 900 kB) is omitted ...]\n")
        size = int(status[1]) if len(status) > 1 and status[1].isdigit() else None
        items.append(Item(status[0] if status else "missing", size, text))
    return items


def _check_op(op: str, path: str):
    """Only the logs are read: never an input (.ms), answers only by their head, msolve logs only by their tail."""
    ok = {"ls": True, "cat": not path.endswith(".ms"), "head": path.endswith(".answer"), "tail": path.endswith(".log")}
    if not ok.get(op, False):
        raise Fail("refusing to read %r with %r" % (path, op))


class RemoteCluster:
    """`timeout 90 ssh -o BatchMode=yes engaging ...`: whoami, sacct and READER, nothing else."""

    def _ssh(self, command: str, stdin: bytes | None = None) -> subprocess.CompletedProcess:
        try:
            r = subprocess.run([*SSH, command], input=stdin, capture_output=True, timeout=120)
        except subprocess.TimeoutExpired:
            raise Fail("ssh engaging did not answer in 120 s")
        if r.returncode in (124, 255):
            err = r.stderr.decode("utf-8", "replace").strip().splitlines()
            why = re.sub(r"\S+@", "", err[-1]) if err else "status %d" % r.returncode      # no user@host in messages
            raise Fail("ssh engaging failed (%s). If the login is down, the user must run `! ssh engaging true` "
                       "(two-factor login)." % why)
        return r

    def whoami(self) -> str:
        r = self._ssh("whoami")
        return r.stdout.decode().strip()

    def sacct(self, ids: list[str]) -> str:
        fields = list(SACCT_FIELDS)
        while True:
            r = self._ssh("sacct -P -j %s -o %s" % (",".join(ids), ",".join(fields)))
            out, err = r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace")
            if r.returncode == 0 and out.strip():
                return out
            bad = re.search(r'[Ii]nvalid field[^"]*"?(\w+)', err)
            if bad and bad.group(1) in fields and bad.group(1) in ("StdOut", "WorkDir", "Restarts"):
                fields.remove(bad.group(1))        # an older Slurm without this field
                continue
            raise Fail("sacct failed: %s" % (err.strip() or "empty output"))

    def read(self, ops: list[tuple[str, str]]) -> list[Item]:
        for op, p in ops:
            _check_op(op, p)
        nonce = secrets.token_hex(8)
        args = [nonce] + ["%s:%s" % (op, p) for op, p in ops]
        r = self._ssh("bash -s -- " + " ".join(shlex.quote(a) for a in args), READER.encode())
        return parse_reader(r.stdout.decode("utf-8", "replace"), nonce, len(ops))

    def close(self):
        pass


class LocalCluster:
    """Offline: the same reader run on a temporary copy of D/fs (X.out.txt, X.log.txt renamed to X.out, X.log)."""

    def __init__(self, d: str | Path):
        self.d = Path(d)
        self._tmp = None
        self._user = None

    def whoami(self) -> str:
        if self._user is None:
            self._user = (self.d / "whoami.txt").read_text().strip()
        return self._user

    def sacct(self, ids: list[str]) -> str:
        return (self.d / "sacct.txt").read_text()

    def _root(self) -> str:
        if self._tmp is None:
            self._tmp = tempfile.TemporaryDirectory(prefix="cluster_out_")
            fs = self.d / "fs"
            for src in sorted(fs.rglob("*")) if fs.is_dir() else []:
                if not src.is_file():
                    continue
                rel = src.relative_to(fs)
                name = rel.name[:-4] if rel.name.endswith((".out.txt", ".log.txt")) else rel.name
                dst = Path(self._tmp.name) / rel.parent / name
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)
        return self._tmp.name

    def _map(self, p: str) -> str:
        root = self._root()
        if p == "~" or p.startswith("~/"):
            p = "/home/" + self.whoami() + p[1:]
        q = os.path.normpath(os.path.join(root, p.lstrip("/")))
        if q != root and not q.startswith(root + os.sep):
            raise Fail("path outside the offline tree: %r" % p)
        return q

    def read(self, ops: list[tuple[str, str]]) -> list[Item]:
        for op, p in ops:
            _check_op(op, p)
        nonce = secrets.token_hex(8)
        args = [nonce] + ["%s:%s" % (op, self._map(p)) for op, p in ops]
        r = subprocess.run(["bash", "-s", "--", *args], input=READER.encode(), capture_output=True, cwd=self._root(),
                           env=dict(os.environ, HOME=self._map("~")))
        return parse_reader(r.stdout.decode("utf-8", "replace"), nonce, len(ops))

    def close(self):
        if self._tmp is not None:
            self._tmp.cleanup()
            self._tmp = None


# ---------------------------------------------------------------------------------------------------------------------
# sacct and formatting
# ---------------------------------------------------------------------------------------------------------------------

def parse_sacct(text: str) -> tuple[list[str], dict[str, dict], dict[str, str]]:
    """`sacct -P` output with its header -> (header, rows by JobID, raw line by JobID)."""
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if not lines or "JobID" not in lines[0].split("|"):
        raise Fail("sacct output without a header line")
    header = lines[0].split("|")
    rows, raw = {}, {}
    for ln in lines[1:]:
        parts = ln.split("|", len(header) - 1)
        parts += [""] * (len(header) - len(parts))
        row = dict(zip(header, parts))
        rows[row["JobID"]] = row
        raw[row["JobID"]] = ln
    return header, rows, raw


def expand_stdout(pattern: str, jobid: str, jobname: str, user: str) -> str | None:
    """Slurm's stdout file name patterns that can be filled in afterwards; None if others remain."""
    if not pattern or pattern.lower() in ("none", "unknown", "/dev/null"):
        return None
    arr, _, idx = jobid.partition("_")
    table = {"j": jobid, "A": arr, "a": idx or "4294967294", "x": jobname, "u": user, "%": "%"}
    ok = True

    def sub(m):
        nonlocal ok
        if m.group(1) in table:
            return table[m.group(1)]
        ok = False
        return m.group(0)
    path = re.sub(r"%(?:\d+)?([A-Za-z%])", sub, pattern)
    return path if ok else None


def parse_elapsed(s: str) -> int | None:
    m = re.fullmatch(r"(?:(\d+)-)?(?:(\d+):)?(\d+):(\d+)(?:\.\d+)?", (s or "").strip())
    if not m:
        return None
    d, h, mi, se = (int(x) if x else 0 for x in m.groups())
    return ((d * 24 + h) * 60 + mi) * 60 + se


def parse_mem_kb(s: str) -> int | None:
    """sacct memory (130324936K, 84.5G, 1040K, 512M, bare bytes) -> kB."""
    m = re.fullmatch(r"([\d.]+)([KMGTP]?)", (s or "").strip())
    if not m:
        return None
    return int(float(m.group(1)) * {"": 1 / 1024, "K": 1, "M": 1024, "G": 1024 ** 2, "T": 1024 ** 3,
                                    "P": 1024 ** 4}[m.group(2)])


def fmt_gb(kb: int | None) -> str:
    if kb is None:
        return "? GB"
    gb = kb / 1e6
    if gb < 1:
        return "%.2f GB" % gb
    return ("%.1f GB" % gb) if gb < 100 else ("%d GB" % round(gb))


def fmt_secs(s: float | None) -> str:
    """796 s; 45 min; 8 h 04 (as in earlier rows)."""
    if s is None:
        return "? s"
    if s < 1000:
        return "%d s" % round(s)
    m = round(s / 60)
    if m < 60:
        return "%d min" % m
    return "%d h %02d" % divmod(m, 60)


def fmt_when(iso: str) -> str:
    m = re.match(r"\d{4}-(\d\d)-(\d\d)T(\d\d):(\d\d)", iso or "")
    return "%s-%s %s:%s" % m.groups() if m else (iso or "?")


# ---------------------------------------------------------------------------------------------------------------------
# gen_solve's log
# ---------------------------------------------------------------------------------------------------------------------

@dataclasses.dataclass
class Target:
    path: str
    ident: str = ""
    status: str = "NO BLOCK"     # UNIT, BASIS, SOLUTIONS, NO ANSWER, NO BLOCK (job ended before its block was printed)
    answer: str = ""             # gen_solve's answer text
    seconds: float | None = None
    maxrss_kb: int | None = None
    cmd: str = ""
    answer_path: str | None = None
    log_path: str | None = None
    last_messages: str = ""
    lint: str = ""
    note: str = ""

    @property
    def name(self) -> str:
        b = posixpath.basename(self.path.rstrip(":"))
        return b if b and b != "~" else "?"


@dataclasses.dataclass
class GenSolve:
    starts: int = 0              # runs in this log (a requeued job may append)
    host: str = ""
    command: str = ""            # shell_job's command line
    n_targets: int | None = None
    settings: str = ""
    generator: str | None = None
    generator_rc: int | None = None
    generator_seconds: int | None = None
    generator_failed: bool = False
    targets: list = dataclasses.field(default_factory=list)
    ended: bool = False
    elapsed: int | None = None
    without_answer: tuple | None = None
    rc: int | None = None
    notes: list = dataclasses.field(default_factory=list)
    last_line: str = ""

    @property
    def found(self) -> bool:
        return self.n_targets is not None or bool(self.targets) or self.generator is not None


RE_START = re.compile(r"^host (\S+) job (\S+) start (\S+): (.*)$")
RE_GS_HOST = re.compile(r"^gen_solve: host (\S+) job (\S+) start (\S+) msolve (.*)$")
RE_GS_N = re.compile(r"^gen_solve: (\d+) target\(s\), (.*)$")
RE_GS_GEN = re.compile(r"^gen_solve: generator: (.*)$")
RE_GS_GENRC = re.compile(r"^gen_solve: generator rc=(-?\d+) seconds=(\d+)")
RE_GS_END = re.compile(r"^gen_solve: end (\S+) elapsed (\d+)s; targets without answer: (\d+) of (\d+)")
RE_RC_END = re.compile(r"^rc=(-?\d+) end ")
RE_TARGET = re.compile(r"^== target (.+?): (sha256 [0-9a-f]+, \d+ bytes|unreadable \(.*\)|MISSING|STALE.*)$")
RE_TARGET_ANY = re.compile(r"^== target (\S+):? ?(.*)$")
RE_RUN = re.compile(r"^   rc=(\S+) seconds=([\d.]+) maxrss_kb=(\S+) timed_out=(\d) timeout=(\S+?)s\b")
RE_SUMMARY = re.compile(r"^   (.+): ((?:UNIT|BASIS|SOLUTIONS|NO ANSWER)\b.*)$")
PROB = "[probabilistic linear algebra: a non-unit answer is not sound]"


def _classify(t: Target, answer: str):
    t.answer = answer.strip()
    t.status = "NO ANSWER" if t.answer.startswith("NO ANSWER") else t.answer.split(" ", 1)[0]


def _declared_targets(command: str):
    """Targets and -o of a gen_solve.sh command line (None if the line does not call gen_solve.sh directly)."""
    try:
        toks = shlex.split(command)
    except ValueError:
        return None, None
    k = next((i for i, t in enumerate(toks) if t.endswith("gen_solve.sh")), None)
    if k is None:
        return None, None
    try:
        opts, rest = getopt.getopt(toks[k + 1:], "g:t:j:m:G:e:l:o:x:nSh")
    except getopt.GetoptError:
        return None, None
    return rest, dict(opts).get("-o")


def parse_gen_solve(text: str) -> GenSolve:
    lines = text.split("\n")
    starts = [i for i, ln in enumerate(lines) if RE_START.match(ln)]
    if not starts:
        starts = [i for i, ln in enumerate(lines) if RE_GS_HOST.match(ln)]
    gs = GenSolve(starts=len(starts))
    seg = lines[starts[-1]:] if starts else lines
    nonempty = [ln for ln in seg if ln.strip() and not RE_RC_END.match(ln)]
    gs.last_line = nonempty[-1] if nonempty else ""
    cur, in_summary, summary = None, False, []
    for ln in seg:
        m = RE_START.match(ln)
        if m:
            gs.host, gs.command = m.group(1), m.group(4)
            continue
        if ln.startswith("gen_solve: "):
            cur = None
            in_summary = ln.startswith("gen_solve: summary")
            if (m := RE_GS_HOST.match(ln)):
                gs.host = gs.host or m.group(1)
            elif (m := RE_GS_N.match(ln)):
                gs.n_targets, gs.settings = int(m.group(1)), m.group(2)
            elif (m := RE_GS_GEN.match(ln)):
                gs.generator = m.group(1)
            elif (m := RE_GS_GENRC.match(ln)):
                gs.generator_rc, gs.generator_seconds = int(m.group(1)), int(m.group(2))
            elif ln.startswith("gen_solve: GENERATOR FAILED"):
                gs.generator_failed = True
            elif (m := RE_GS_END.match(ln)):
                gs.ended, gs.elapsed = True, int(m.group(2))
                gs.without_answer = (int(m.group(3)), int(m.group(4)))
            elif not (in_summary or ln.startswith("gen_solve: Slurm time limit")):
                gs.notes.append(ln[len("gen_solve: "):].strip())
            continue
        if (m := RE_RC_END.match(ln)):
            gs.rc = int(m.group(1))
            cur, in_summary = None, False
            continue
        if ln.startswith("== target "):
            in_summary = False
            m = RE_TARGET.match(ln) or RE_TARGET_ANY.match(ln)
            cur = Target(path=m.group(1), ident=m.group(2))
            gs.targets.append(cur)
            continue
        if in_summary:
            if (m := RE_SUMMARY.match(ln)):
                summary.append((m.group(1), m.group(2)))
            continue
        if cur is None:
            continue
        if ln.startswith("   cmd: "):
            cur.cmd = ln[8:]
            mo = re.search(r"(?:^| )-o (\S+)", cur.cmd)
            if mo:
                cur.answer_path = mo.group(1)
                if cur.answer_path.endswith(".answer"):
                    cur.log_path = cur.answer_path[:-len(".answer")] + ".log"
        elif (m := RE_RUN.match(ln)):
            cur.seconds = float(m.group(2))
            cur.maxrss_kb = int(m.group(3)) if m.group(3).isdigit() else None
        elif ln.startswith("   answer: "):
            _classify(cur, ln[11:])
        elif ln.startswith("   last messages: "):
            cur.last_messages = ln[18:]
        elif ln.startswith("   input: "):
            cur.lint = ln[10:]
    # the summary covers a target whose runner failed (no answer line in its block)
    by_path = {t.path: t for t in gs.targets}
    for path, ans in summary:
        t = by_path.get(path)
        if t is None:
            t = Target(path=path, note="only in gen_solve's summary")
            gs.targets.append(t)
            by_path[path] = t
        if not t.answer:
            _classify(t, ans)
    # targets of the command line without a block: the job ended while one ran (gen_solve prints a block afterwards)
    declared, out_opt = _declared_targets(gs.command)
    if declared:
        first = True
        for path in declared:
            if path in by_path:
                continue
            base = posixpath.join(out_opt or posixpath.dirname(path), posixpath.basename(path))
            t = Target(path=path, answer_path=base + ".answer", log_path=base + ".log")
            t.note = "no block: the job ended while it ran" if first and not gs.ended else (
                "no block: not reached" if not gs.ended else "no block")
            first = False
            gs.targets.append(t)
            by_path[path] = t
    return gs


F4_FULL = re.compile(r"^\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*x\s*(\d+)\s+(\d+(?:\.\d+)?)%")
F4_INLINE = re.compile(r"(?<![\d.])(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*x\s*(\d+)\s+(\d+(?:\.\d+)?)%")
F4_PART = re.compile(r"^\s*(\d+)\s+(\d+)(?:\s+\d+)*\s*$")


def f4_summary(log_tail: str = "", last_messages: str = "") -> str | None:
    """Degree, pairs and matrix size of the last F4 rounds, from msolve -v 2 lines
    (deg, pairs selected, pairs in the list, rows x columns, density, new, zero, time), else from gen_solve's
    "last messages". A killed run's log ends in a cut line: the round then in progress."""
    rounds, cut, where = [], None, ""        # rounds: (deg, sel, pairs, rows, cols, complete)
    if log_tail.strip():
        lines = [ln for ln in log_tail.split("\n") if ln.strip()]
        for ln in lines:
            if (m := F4_FULL.match(ln)):
                rounds.append(tuple(int(m.group(i)) for i in range(1, 6)) + ("zero" in ln,))
        last = lines[-1]
        if not F4_FULL.match(last) and (m := F4_PART.match(last)):
            cut = int(m.group(1))
        where = "last %d lines of the msolve log" % len(lines)
    if not rounds and cut is None and last_messages:
        rounds = [tuple(int(x) for x in m.groups()[:5]) + (True,) for m in F4_INLINE.finditer(last_messages)]
        end = last_messages.split("|")[-1]
        if (m := F4_PART.match(end)) and not F4_FULL.match(end):
            cut = int(m.group(1))
        where = "gen_solve's last messages"
    if not rounds and cut is None:
        return None
    parts = []
    done = [r for r in rounds if r[5]]
    if done:
        parts.append("last complete round degree %d, %d pairs selected, %d in the list, matrix %d x %d" % done[-1][:5])
    if rounds and not rounds[-1][5]:
        parts.append("cut round degree %d, %d pairs selected, %d in the list, matrix %d x %d" % rounds[-1][:5])
    if cut is not None:
        parts.append("cut line: degree %d started" % cut)
    degs = [r[0] for r in rounds] + ([cut] if cut is not None else [])
    big = max(rounds, key=lambda r: r[3] * r[4]) if rounds else None
    parts.append("highest degree %d%s (%s)" % (max(degs), ", largest matrix %d x %d" % big[3:5] if big else "", where))
    return "F4: " + "; ".join(parts)


# ---------------------------------------------------------------------------------------------------------------------
# one job
# ---------------------------------------------------------------------------------------------------------------------

@dataclasses.dataclass
class Job:
    id: str
    alloc: dict
    batch: dict
    sacct_lines: list
    workdir: str
    slurm_path: str = ""
    slurm_via: str = ""
    slurm: Item | None = None
    outdir: str = ""
    gs: GenSolve | None = None
    reads: list = dataclasses.field(default_factory=list)      # (kind, cluster path, Item)
    tails: dict = dataclasses.field(default_factory=dict)      # target path -> log tail text
    notes: list = dataclasses.field(default_factory=list)
    copy_name: str = ""

    @property
    def ended(self) -> bool:
        return not any(self.alloc.get("State", "").startswith(s) for s in NOT_ENDED)


def cpath(p: str, workdir: str) -> str:
    """A path printed by the job, on the cluster: relative paths are relative to the job's working directory."""
    if p.startswith(("/", "~")):
        return p
    return posixpath.normpath(posixpath.join(workdir or CHECKOUT, p))


def resolve_outdir(arg: str) -> str:
    if arg.startswith(("/", "~")):
        return arg.rstrip("/") or "/"
    return posixpath.join(OUT_ROOT, arg.strip("/"))


def _choose_log(listing: str, jobid: str, d: str) -> tuple[str, str]:
    cands = []
    for ln in listing.splitlines():
        parts = ln.split("\t", 2)
        if len(parts) >= 2:
            cands.append((parts[1], parts[2] if len(parts) > 2 else ""))
    mine = [c for c in cands if re.search(r"\bjob %s\b" % re.escape(jobid), c[1]) or jobid in c[0]]
    if len(mine) == 1:
        return posixpath.join(d, mine[0][0]), ""
    if len(mine) > 1:
        raise Fail("several logs in %s name job %s (%s): give the log itself with -o"
                   % (d, jobid, ", ".join(c[0] for c in mine)))
    slurm = [c for c in cands if c[0].endswith(".slurm.out")]
    if len(slurm) == 1:
        return posixpath.join(d, slurm[0][0]), "the first line of %s does not name job %s" % (slurm[0][0], jobid)
    raise Fail("no Slurm log of job %s in %s (*.out files: %s); give it with -o"
               % (jobid, d, ", ".join(c[0] for c in cands) or "none"))


def collect_job(cluster, jobid: str, header: list, rows: dict, raw: dict, outdir_arg: str | None, user: str) -> Job:
    if jobid not in rows:
        raise Fail("sacct has no record of job %s" % jobid)
    alloc = rows[jobid]
    steps = [k for k in raw if k == jobid or k.startswith(jobid + ".")]
    job = Job(id=jobid, alloc=alloc, batch=rows.get(jobid + ".batch", {}), workdir=alloc.get("WorkDir") or CHECKOUT,
              sacct_lines=["|".join(header)] + [raw[k] for k in steps])
    so = expand_stdout(alloc.get("StdOut", ""), jobid, alloc.get("JobName", ""), user)
    if so:
        path = cpath(so, job.workdir)
        item = cluster.read([("cat", path)])[0]
        if item.status == "ok":
            job.slurm_path, job.slurm_via, job.slurm = path, "sacct StdOut", item
        else:
            job.notes.append("sacct's StdOut path is not readable")
    od = resolve_outdir(outdir_arg) if outdir_arg else ""
    if job.slurm is None:
        if not od:
            raise Fail("job %s: sacct gives no readable stdout path; give the job's output directory with -o "
                       "(relative to %s/)" % (jobid, OUT_ROOT))
        if od.endswith(".out"):
            path, why = od, ""
        else:
            ls = cluster.read([("ls", od)])[0]
            if ls.status != "ok":
                raise Fail("job %s: no directory %s on the cluster" % (jobid, od))
            path, why = _choose_log(ls.text, jobid, od)
        item = cluster.read([("cat", path)])[0]
        if item.status != "ok":
            raise Fail("job %s: cannot read %s" % (jobid, path))
        job.slurm_path, job.slurm_via, job.slurm = path, "-o", item
        if why:
            job.notes.append(why)
    if od and not od.endswith(".out"):
        job.outdir = od
    else:
        job.outdir = posixpath.dirname(job.slurm_path)
    base = re.sub(r"[^A-Za-z0-9_.-]", "_", posixpath.basename(job.outdir.rstrip("/")))
    job.copy_name = ("%s_%s.txt" % (base, jobid)) if base.strip("_.") else "%s.txt" % jobid
    job.gs = parse_gen_solve(job.slurm.text)
    ops = []
    for t in job.gs.targets:                    # answers by their head, msolve logs by their tail; nothing else
        if t.answer_path and t.answer_path.endswith(".answer"):
            ops.append(("head", cpath(t.answer_path, job.workdir), t))
        if t.log_path and t.log_path.endswith(".log"):
            ops.append(("tail", cpath(t.log_path, job.workdir), t))
    items = cluster.read([(k, p) for k, p, _ in ops]) if ops else []
    for (kind, p, t), item in zip(ops, items):
        job.reads.append((kind, p, item))
        if kind == "tail" and item.status == "ok":
            job.tails[t.path] = item.text
    return job


def copy_text(job: Job, request: str, now: str) -> str:
    """The text of the job's copied log (before stripping)."""
    s = job.slurm
    out = ["cluster_out.py copy of job %s (request %s), %s (workstation clock); stripped as in rules/CLUSTER.md"
           % (job.id, request, now), ""]
    out += ["== sacct -P"] + job.sacct_lines + [""]
    # file names before paths: the stripping turns a /home/... path into "~" up to the next space
    out += ["== Slurm log %s (%s bytes, found via %s); path %s" % (posixpath.basename(job.slurm_path), s.size,
                                                                  job.slurm_via, job.slurm_path),
            s.text.rstrip("\n"), ""]
    for kind, path, item in job.reads:
        what = "answer head (first 1200 bytes)" if kind == "head" else "msolve log tail (last 60 lines)"
        name = posixpath.basename(path)
        if item.status == "ok":
            out += ["== %s of %s (%s bytes); path %s" % (what, name, item.size, path), item.text.rstrip("\n"), ""]
        else:
            out += ["== %s of %s: %s; path %s" % (what, name, item.status, path), ""]
    text = "\n".join(out) + "\n"
    data = text.encode()
    if len(data) > COPY_LIMIT:
        cut = "\n[... cluster_out.py: cut at %d bytes ...]\n" % COPY_LIMIT
        text = data[:COPY_LIMIT - len(cut) - 8].decode("utf-8", "ignore") + cut
    return text


def target_text(t: Target, tail: str | None) -> str:
    """'<name> <ANSWER> (<details>; <seconds>, <GB>[; F4 ...])'."""
    res = []
    if t.status in ("UNIT", "BASIS", "SOLUTIONS"):
        head = t.status
        m = re.match(r"\w+ \((.*)\)", t.answer.replace(PROB, "").strip())
        if m and t.status != "UNIT":
            res.append(m.group(1))
        if PROB in t.answer:
            res.append("probabilistic linear algebra: NOT sound")
    elif t.status == "NO ANSWER":
        head = "NO ANSWER"
        res.append(t.answer[len("NO ANSWER"):].strip().removeprefix("(").removesuffix(")") or "no reason given")
    else:
        head = "NO ANSWER"
        res.append(t.note or "no block")
    if t.seconds is not None:
        res.append("%s, %s" % (fmt_secs(t.seconds), fmt_gb(t.maxrss_kb)))
    if t.status not in ("UNIT", "BASIS", "SOLUTIONS"):
        f4 = f4_summary(tail or "", t.last_messages)
        if f4:
            res.append(f4)
        elif t.status == "NO BLOCK" and tail is None:
            res.append("no msolve log found")
    return "%s %s (%s)" % (t.name, head, "; ".join(res)) if res else "%s %s" % (t.name, head)


def job_text(job: Job) -> str:
    a = job.alloc
    where = [x for x in (a.get("Partition"), a.get("NodeList")) if x]
    if a.get("AllocCPUS"):
        where.append("%s cores" % a["AllocCPUS"])
    if a.get("ReqMem"):
        where.append(a["ReqMem"])
    rs = a.get("Restarts", "")
    restarts = int(rs) if rs.isdigit() else None
    el = parse_elapsed(a.get("Elapsed", ""))
    s = "%s (exit %s)%s" % (a.get("State", "?"), a.get("ExitCode", "?"), " on " + ", ".join(where) if where else "")
    s += "; %s %s, end %s, elapsed %s (limit %s)" % ("last start" if restarts else "start", fmt_when(a.get("Start")),
                                                      fmt_when(a.get("End")), fmt_secs(el) if el is not None else "?",
                                                      a.get("Timelimit") or "?")
    if restarts is None:
        s += "; restarts unknown"
    elif restarts:
        s += "; Restarts=%d (preempted or requeued; each restart from scratch)" % restarts
    else:
        s += "; no restart"
    kb = parse_mem_kb(job.batch.get("MaxRSS", ""))
    s += "; batch step peak %s." % fmt_gb(kb) if kb else "; batch step peak memory not recorded."
    if not job.ended:
        s += " NOT FINISHED."
    gs = job.gs
    if gs.starts > 1:
        s += " The log holds %d starts; the last one is read." % gs.starts
    if not gs.found:
        last = gs.last_line.strip()
        s += " No gen_solve output in the log%s%s." % (
            "; it ends: `%s`" % last[:200].replace("`", "'") if last else "",
            "; shell_job rc=%d" % gs.rc if gs.rc is not None else "")
        return s
    n = gs.n_targets
    head = "gen_solve (%s target%s%s" % ("?" if n is None else n, "" if n == 1 else "s",
                                         ", " + gs.settings if gs.settings else "")
    if gs.generator_seconds is not None:
        head += "; generator %s" % fmt_secs(gs.generator_seconds)
    head += ")"
    if gs.generator_failed:
        return s + " %s: GENERATOR FAILED (rc=%s), no target solved." % (head, gs.generator_rc)
    tt = [target_text(t, job.tails.get(t.path)) for t in gs.targets]
    s += " %s: %s" % (head, "; ".join(tt) if tt else "no target block")
    if gs.ended and gs.without_answer:
        s += "; %d of %d without answer." % gs.without_answer
    else:
        s += "; gen_solve did not finish (no end line)."
    if gs.notes:
        s += " gen_solve says: %s." % "; ".join(gs.notes)[:300]
    if job.notes:
        s += " Note: %s." % "; ".join(job.notes)
    return s


def draft_row(now: str, request: str, jobs: list[Job], logs: str, meaning: str | None) -> str:
    if len(jobs) == 1:
        details = job_text(jobs[0])
    else:
        details = " ".join("Job %s (%s): %s" % (j.id, posixpath.basename(j.outdir.rstrip("/")) or "?", job_text(j))
                           for j in jobs)
    details += " Logs %s. %s" % (logs, meaning if meaning else PLACEHOLDER)
    details = re.sub(r"\s+", " ", details).replace("|", "\\|")
    return "| %s | %s | OUT | %s | %s |" % (now, request, ", ".join(j.id for j in jobs), details)


# ---------------------------------------------------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------------------------------------------------

def current_round() -> str:
    return (REPO / "rounds" / "CURRENT").read_text().strip()


def _display(p: Path) -> str:
    try:
        return str(p.resolve().relative_to(REPO))
    except ValueError:
        return str(p)


def write_copies(dest: Path, texts: dict[str, str], user: str) -> list[Path]:
    """Write the stripped copies under temporary names, scan the written files, then move them into place."""
    created = not dest.exists()
    dest.mkdir(parents=True, exist_ok=True)
    tag = secrets.token_hex(4)
    tmps = {}
    try:
        for name, text in texts.items():
            tmp = dest / (".%s.%s.tmp" % (name, tag))
            tmp.write_text(text)
            tmps[name] = tmp
        problems = []
        for name, tmp in tmps.items():
            data = tmp.read_bytes()
            if len(data) > COPY_LIMIT:
                problems.append("%s: larger than 1 MB" % name)
            problems += ["%s %s" % (name, w) for w in find_leaks(data.decode("utf-8", "replace"), user)]
        if problems:
            raise Fail("REFUSED: after stripping, %s. Nothing was kept." % "; ".join(problems[:10]), 3)
    except BaseException:
        for tmp in tmps.values():
            tmp.unlink(missing_ok=True)
        if created:
            try:
                dest.rmdir()
            except OSError:
                pass
        raise
    final = []
    for name, tmp in tmps.items():
        os.replace(tmp, dest / name)
        final.append(dest / name)
    return final


def append_row(jobs_md: Path, row: str):
    text = jobs_md.read_text()
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if not lines or not lines[-1].startswith("|"):
        raise Fail("the last line of %s is not a table row: not appended" % jobs_md)
    with open(jobs_md, "a") as fh:
        if not text.endswith("\n"):
            fh.write("\n")
        fh.write(row + "\n")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    ap.add_argument("request", help="LANE/REQUEST, e.g. M52/IIA10")
    ap.add_argument("jobs", nargs="+", help="job IDs")
    ap.add_argument("-o", "--outdir", action="append", default=[],
                    help="output directory relative to %s/ (once, or once per job)" % OUT_ROOT)
    ap.add_argument("--dest", help="directory for the copies (default rounds/<current>/cluster_out/<lane>_<request>)")
    ap.add_argument("--meaning", help="text that replaces the placeholder %r" % PLACEHOLDER)
    ap.add_argument("--append", action="store_true", help="append the row to rounds/<current>/JOBS.md")
    ap.add_argument("--jobs-md", help="the JOBS.md for --append (default rounds/<current>/JOBS.md)")
    ap.add_argument("--from-dir", help="offline: saved whoami.txt, sacct.txt and fs/")
    ap.add_argument("--now", help="row time MM-DD HH:MM (default: the workstation clock)")
    try:
        args = ap.parse_args(argv)
    except SystemExit as e:
        return 2 if e.code else 0

    def usage(msg):
        print("cluster_out: %s" % msg, file=sys.stderr)
        return 2

    if not re.fullmatch(r"[A-Z][A-Z0-9]*/[A-Za-z0-9_.-]+", args.request):
        return usage("the request must be LANE/REQUEST, e.g. M52/IIA10")
    if any(not re.fullmatch(r"\d+(?:_\d+)?", j) for j in args.jobs) or len(set(args.jobs)) != len(args.jobs):
        return usage("job IDs are numbers (array tasks 123_4), each once")
    if len(args.outdir) not in (0, 1, len(args.jobs)):
        return usage("give -o once (for all jobs) or once per job")
    if args.now and not re.fullmatch(r"\d\d-\d\d \d\d:\d\d", args.now):
        return usage("--now takes MM-DD HH:MM")
    meaning = None
    if args.meaning is not None:
        meaning = " ".join(args.meaning.split())
        if not meaning or "<orchestrator>" in meaning:
            return usage("--meaning needs the orchestrator's text")
    if args.append and meaning is None:
        return usage("--append needs --meaning (the placeholder must be replaced first)")
    now = args.now or datetime.datetime.now().strftime("%m-%d %H:%M")
    lane, req = args.request.split("/")
    dest = Path(args.dest) if args.dest else REPO / "rounds" / current_round() / "cluster_out" / ("%s_%s" % (lane, req))
    cluster = LocalCluster(args.from_dir) if args.from_dir else RemoteCluster()
    try:
        user = cluster.whoami()
        if not re.fullmatch(r"[A-Za-z0-9._-]+", user or ""):
            raise Fail("unexpected answer of whoami on the cluster")
        if len(user) < 3:
            print("cluster_out: warning: the user name is very short; every occurrence is replaced", file=sys.stderr)
        header, rows, raw = parse_sacct(cluster.sacct(args.jobs))
        jobs = []
        for k, jid in enumerate(args.jobs):
            od = args.outdir[k] if len(args.outdir) == len(args.jobs) else (args.outdir[0] if args.outdir else None)
            jobs.append(collect_job(cluster, jid, header, rows, raw, od, user))
        if args.append and any(not j.ended for j in jobs):
            raise Fail("not appended: job(s) %s have not ended" % ", ".join(j.id for j in jobs if not j.ended))
        names = [j.copy_name for j in jobs]
        if len(set(names)) != len(names):
            raise Fail("two jobs would be copied to the same file name")
        texts = {j.copy_name: strip_text(copy_text(j, args.request, now), user) for j in jobs}
        shown = _display(dest)
        logs = "`%s/%s`" % (shown, names[0]) if len(names) == 1 else "`%s/` (%s)" % (shown, ", ".join(names))
        row = strip_text(draft_row(now, args.request, jobs, logs, meaning), user)
        leaks = find_leaks(row, user)
        if leaks:
            raise Fail("REFUSED: the row still contains %s" % "; ".join(leaks), 3)
        written = write_copies(dest, texts, user)
        for p in written:
            print("cluster_out: copied %s (%d bytes)" % (_display(p), p.stat().st_size), file=sys.stderr)
        if args.append:
            jobs_md = Path(args.jobs_md) if args.jobs_md else REPO / "rounds" / current_round() / "JOBS.md"
            append_row(jobs_md, row)
            print("cluster_out: appended to %s" % _display(jobs_md), file=sys.stderr)
        print(row)
        return 0
    except Fail as e:
        print("cluster_out: %s" % e, file=sys.stderr)
        return e.code
    finally:
        cluster.close()


if __name__ == "__main__":
    sys.exit(main())
