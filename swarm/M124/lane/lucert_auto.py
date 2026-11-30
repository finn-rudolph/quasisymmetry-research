"""M124 copy of M122's lucert_auto.py (swarm/M122/lane/lucert_auto.py), with the defects of M122's REVIEW fixed:
  - (Errors 1) every run writes the QUESTION it answers into the probe log, in its `=== start ..` line: a key (sha256
    of which, D, the sha256 of the --raw file's content, --mult, --zero, --extra, --newvars, --prime, the parity) and
    the arguments in clear.  RESULT lines are reused only from runs of the same question.  A log that holds a run of
    another question makes this script stop (exit 3, nothing written): one OUT_DIR per question.  A log written by
    M120's or M122's code (no key) is reused only with --reuse-probe (as M120 did) and only if its luprobe header line
    (which, zero, extra, the system's file name, degree, multiplier, prime) matches.
  - (Errors 3) a finished parity's checkpoint left behind by a kill between its RESULT lines and its removal
    (WORK/ck_p<parity>/E.bin, up to 240 GB at degree 21) is removed when the parity is reused.
  - --lu-chunk: the certificate step's LU is M124's resumable row-incremental LU (maccert.py --lu-chunk); another
    certificate than M120's/M122's (another choice of rows R), checked exactly as before.  Not the default.
  - the probe and the certificate step are M124's copies (luprobe.py: messages; dixon_abcd.c: exit status 4 for an
    unusable checkpoint, a hash in the LU file, the resumable LU).
Without --lu-chunk the files, RESULT lines and certificates are M122's (= M120's), byte for byte.

M122 copy of M120's lucert_auto.py, RESUMABLE: the same command run again continues where the last run stopped.
Changes to M120's file (swarm/M120/lane/lucert_auto.py):
  - the probe is swarm/M122/lane/luprobe.py (chunked, checkpointed in OUT_DIR/work_probe_D<D>/ck_p<parity>/);
  - a parity whose log OUT_DIR/luprobe_D<D>_p<parity>.log has its RESULT lines is never probed again (M120 did this
    only with --reuse-probe; the flag is still accepted);
  - the probe logs are appended to, with a line `=== start ..` per run (M120 overwrote them);
  - the certificate step is M120's with M122's copy of maccert.py (it keeps the LU in a file, so that a restart of
    the lifting does not compute the LU again; the same certificate) and M120's certcheck.py.
The log names, the RESULT lines and the files (cols_D<D>_p<parity>.txt, forms_D<D>_p<parity>.txt) are M120's, so
M120's lucert_auto.py --reuse-probe (CERT21B) reads an OUT_DIR written by this script.

M120: probe by elimination, choose a target, build its certificate, check it: one job, no Groebner basis.

1. lane/luprobe.py WHICH D (mod p; one z-parity at a time, in the order --parity-order, stopping at the first
   parity with a monomial unless --all-parities): dim I_D, K_D = the forms phi in the parameters with
   phi * MULT in the degree-D piece of the ideal, and the pivot columns.            [CLAIM level: one prime]
2. If K_D contains monomials: the one with the smallest exponent of b (then of kappa) is the target.
3. lane/maccert.py WHICH D "<mu>*MULT" .. --cols <pivot columns> --solver abcd: the explicit identity
   DEN * mu * MULT = sum NUM_i m_i F_{j_i} over Z (Dixon lifting, exact check).       [exact]
4. lane/certcheck.py on the certificate (independent checker, standard library).     [exact]
The certificate is the proof; steps 1-2 only choose.  Exit status 0 only after `CERTIFICATE OK`.
Endings: `RESULT: K_D = 0 ..` (no form at this degree, mod p); `RESULT: K_D has dimension N but no monomial ..`
(the forms are in OUT_DIR/forms_D<D>.txt); `CERTIFICATE OK ..` (proved); anything else is not a result.

MULT = r2: part (ii-a), the first target (r2 = 0 where the monomial does not vanish);
MULT = 1:  part (i) (no jet where the monomial does not vanish); needs a system with a = -2 s0 (raw_i_*.json).

The certificate step checkpoints its lifting (maccert.py --ckpt-every): the SAME command run again, with
--reuse-probe, continues an interrupted run from the probe logs and the checkpoint in OUT_DIR.

Usage: python3 swarm/M120/lane/lucert_auto.py WHICH D OUT_DIR --raw FILE [--mult r2|1] [--threads 32]
       [--prime 2147483647] [--batch 500] [--probe-only] [--reuse-probe]
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import socket
import subprocess
import sys
from pathlib import Path

M120 = Path(__file__).resolve().parents[2] / "M120" / "lane"     # certcheck.py (M120's, unchanged)
PROBE = Path(__file__).resolve().parent / "luprobe.py"          # M124's copy of M122's resumable probe
MACCERT = Path(__file__).resolve().parent / "maccert.py"        # M124's copy: M120's maccert.py with the LU file
ap = argparse.ArgumentParser()
ap.add_argument("which"); ap.add_argument("D", type=int); ap.add_argument("out_dir")
ap.add_argument("--raw", required=True); ap.add_argument("--mult", default="r2")
ap.add_argument("--threads", type=int, default=32); ap.add_argument("--prime", type=int, default=2147483647)
ap.add_argument("--batch", type=int, default=500); ap.add_argument("--probe-only", action="store_true")
ap.add_argument("--zero", default=""); ap.add_argument("--extra", default=""); ap.add_argument("--newvars", default="")
ap.add_argument("--parity-order", default="1,0", help="z-parities of the degree-D piece, in the order they are probed")
ap.add_argument("--all-parities", action="store_true", help="probe every parity even after a monomial target is found")
ap.add_argument("--reuse-probe", action="store_true", help="do not probe a parity whose log luprobe_D<D>_p<parity>.log with its "
                "RESULT lines is already in OUT_DIR (from an earlier --probe-only run): go on to the certificate; M124: needed only "
                "for a log written by M120's or M122's code (no question key); M124's logs of the same question are always reused")
ap.add_argument("--lu-chunk", action="store_true", help="M124: the certificate step's LU is row-incremental and resumable "
                "(maccert.py --lu-chunk); another certificate than M120's, checked exactly as before")
args = ap.parse_args()
out = Path(args.out_dir)
out.mkdir(parents=True, exist_ok=True)
D = args.D
tag = f"D{D}"
zero = (["--zero", args.zero] if args.zero else []) + (["--extra", args.extra] if args.extra else []) \
    + (["--newvars", args.newvars] if args.newvars else [])
raw_sha = hashlib.sha256(Path(args.raw).read_bytes()).hexdigest()


def question(parity):
    """M124: the question a probe log answers, and its key (the order of --zero etc. is kept: another order is
    treated as another question, which is safe)."""
    q = {"which": args.which, "D": D, "raw_sha256": raw_sha, "mult": args.mult, "zero": args.zero, "extra": args.extra,
         "newvars": args.newvars, "prime": args.prime, "parity": parity}
    key = hashlib.sha256(json.dumps(q, sort_keys=True).encode()).hexdigest()[:24]
    clear = (f"which {args.which} D {D} raw {Path(args.raw).name} sha256 {raw_sha[:16]} mult {args.mult} zero {args.zero or '-'} "
             f"extra {args.extra or '-'} newvars {args.newvars or '-'} prime {args.prime} parity {parity}")
    return key, clear


def legacy_header_ok(seg):
    """a run without key (M120's or M122's code): its luprobe header line must name this question"""
    zt = tuple(v for v in args.zero.split(",") if v)
    et = tuple(v for v in args.extra.split(",") if v)
    head = f"] {args.which}, zero {zt}, extra {et}, system {Path(args.raw).name}: "
    tail = f" degree {D}, multiplier {args.mult}, prime {args.prime}\n"
    lines = [ln for ln in seg.splitlines(keepends=True) if ", zero (" in ln and ", system " in ln]
    return bool(lines) and all(head in ln and ln.endswith(tail) for ln in lines)


def runs_of(text):
    """the runs in a probe log: (key or None, text); a run starts at a line `=== start`, text before the first such
    line is one run of M120's code (it overwrote its logs)"""
    out, cur, key = [], [], None
    for ln in text.splitlines(keepends=True):
        if ln.startswith("=== start"):
            if cur:
                out.append((key, "".join(cur)))
            m = re.search(r" question ([0-9a-f]+)", ln)
            key, cur = (m.group(1) if m else None), [ln]
        else:
            cur.append(ln)
    if cur:
        out.append((key, "".join(cur)))
    return out


def finished_run(parity):
    """M124: the text of this question's finished run of `parity` in its log (None: not finished); stops (exit 3)
    if the log holds a run of another question, or RESULT lines without question key and no --reuse-probe"""
    log = out / f"luprobe_{tag}_p{parity}.log"
    key, clear = question(parity)
    has_result = f"RESULT parity {parity}: monomials"
    reuse = None
    for k, seg in (runs_of(log.read_text()) if log.exists() else []):
        if k is not None and k != key:
            print(f"RESULT: {log} holds a run of another question (key {k}; this one: {key}, {clear}): not a result; "
                  f"use a fresh OUT_DIR for each question")
            sys.exit(3)
        if k is None:
            if ", zero (" in seg and not legacy_header_ok(seg):
                print(f"RESULT: {log} holds a run (without question key, M120's or M122's code) of another question "
                      f"({clear} expected): not a result; use a fresh OUT_DIR for each question")
                sys.exit(3)
            if has_result in seg and not args.reuse_probe:
                print(f"RESULT: {log} holds RESULT lines of a run without question key (M120's or M122's code); they are "
                      f"reused only with --reuse-probe (its header line names this question; the system file is checked "
                      f"by name only): not a result")
                sys.exit(3)
        if has_result in seg:
            reuse = seg
    return reuse


parities = list(map(int, args.parity_order.split(",")))
for parity in parities:                            # M124: every log of this OUT_DIR is checked before anything runs
    finished_run(parity)
dims, found = [], []                               # found: (parity, monomial)
for parity in parities:
    log = out / f"luprobe_{tag}_p{parity}.log"
    ckdir = out / f"work_probe_{tag}" / f"ck_p{parity}"
    key, clear = question(parity)
    cmd = [sys.executable, str(PROBE), args.which, str(D), str(out / f"forms_{tag}_p{parity}.txt"), "--raw", args.raw,
           "--mult", args.mult, "--prime", str(args.prime), "--threads", str(args.threads), "--parity", str(parity),
           "--work", str(out / f"work_probe_{tag}"), "--cols", str(out / f"cols_{tag}")] + zero
    reuse = finished_run(parity)                   # M124: the run whose RESULT lines are reused
    if reuse is not None:
        print(f"parity {parity}: finished earlier; the probe log {log} is reused (question {key}: {clear})", flush=True)
        if ckdir.exists():                         # M124 (Errors 3): a kill after the RESULT lines left it behind
            shutil.rmtree(ckdir, ignore_errors=True)
            print(f"parity {parity}: the checkpoint {ckdir} of the finished probe was left behind: removed", flush=True)
    else:
        print(" ".join(cmd), flush=True)
        with open(log, "a") as fh:                 # M122: appended (a restart continues from the checkpoint)
            fh.write(f"=== start {datetime.datetime.now().isoformat(timespec='seconds')} host {socket.gethostname()} "
                     f"pid {os.getpid()} question {key} ({clear})\n")
            fh.flush()
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            for ln in proc.stdout:
                fh.write(ln); fh.flush()
                print(ln, end="", flush=True)
        if proc.wait() != 0:
            print(f"RESULT: luprobe.py ended with status {proc.returncode} (parity {parity}): not a result")
            sys.exit(3)
        reuse = runs_of(log.read_text())[-1][1]
    text = reuse                                   # M124: the RESULT lines of this question's finished run only
    dl = re.findall(r"RESULT parity \d: .*K_D: dimension (\d+)", text)
    ml = re.findall(r"RESULT parity (\d): monomials mu with mu \* \S+ in the ideal: (.*)", text)
    if not dl or not ml:
        print(f"RESULT: no RESULT lines in {log} (parity {parity}): not a result")
        sys.exit(3)
    dims += [int(dl[-1])]                          # the last finished run of this question (there is only one)
    for par, lst in ml[-1:]:
        if lst.strip() != "none":
            found += [(int(par), m.strip()) for m in lst.split(",")]
    if found and not args.all_parities:
        break                                      # a monomial target: the other parity is not probed
done = f"parities probed: {len(dims)} of {len(args.parity_order.split(','))}"
if sum(dims) == 0:
    print(f"RESULT: K_D = 0 at degree {D} (mod {args.prime}; {done}): no form in the parameters times {args.mult} in the ideal")
    sys.exit(3)
if not found:
    print(f"RESULT: K_D has dimension {sum(dims)} at degree {D} but no monomial ({done}); forms in {out}/forms_{tag}_p*.txt")
    sys.exit(3)


def expo(mu):
    e = {"k": 0, "a": 0, "b": 0, "g": 0, "s": 0}
    for tok in mu.split("*"):
        if tok != "1":
            v, _, pw = tok.partition("^")
            e[v] = int(pw or 1)
    return e


found.sort(key=lambda pm: (expo(pm[1])["b"], expo(pm[1])["k"]))
parity, mu = found[0]
target = mu if args.mult == "1" else (mu + "*" + args.mult if mu != "1" else args.mult)
print(f"K_D: dimension {sum(dims)} ({done}); {len(found)} monomials; target chosen: {target} (degree {D}, parity {parity})", flush=True)
if args.probe_only:
    sys.exit(0)
name = "cert_" + tag + "_" + re.sub(r"[^a-z0-9]+", "_", target)
cert = out / f"{name}.cert"
cmd = [sys.executable, str(MACCERT), args.which, str(D), target, str(cert), "--raw", args.raw, "--prime", str(args.prime),
       "--threads", str(args.threads), "--solver", "abcd", "--batch", str(args.batch), "--work", str(out / f"work_{name}"),
       "--cols", str(out / f"cols_{tag}_p{parity}.txt")] + zero + (["--lu-chunk"] if args.lu_chunk else [])
print(" ".join(cmd), flush=True)
rc = subprocess.run(cmd).returncode
if rc != 0:
    print(f"RESULT: maccert.py ended with status {rc}; no certificate")
    sys.exit(3)
rc = subprocess.run([sys.executable, str(M120 / "certcheck.py"), str(cert), args.raw]).returncode
subprocess.run(["sha256sum", str(cert), args.raw])
sys.exit(rc)
