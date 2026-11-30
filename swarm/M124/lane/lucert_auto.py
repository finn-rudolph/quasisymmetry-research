"""M122 copy of M120's lucert_auto.py, RESUMABLE: the same command run again continues where the last run stopped.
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
import os
import re
import socket
import subprocess
import sys
from pathlib import Path

M120 = Path(__file__).resolve().parents[2] / "M120" / "lane"     # certcheck.py (M120's, unchanged)
PROBE = Path(__file__).resolve().parent / "luprobe.py"          # M122's resumable probe
MACCERT = Path(__file__).resolve().parent / "maccert.py"        # M122's copy: M120's maccert.py with the LU file
ap = argparse.ArgumentParser()
ap.add_argument("which"); ap.add_argument("D", type=int); ap.add_argument("out_dir")
ap.add_argument("--raw", required=True); ap.add_argument("--mult", default="r2")
ap.add_argument("--threads", type=int, default=32); ap.add_argument("--prime", type=int, default=2147483647)
ap.add_argument("--batch", type=int, default=500); ap.add_argument("--probe-only", action="store_true")
ap.add_argument("--zero", default=""); ap.add_argument("--extra", default=""); ap.add_argument("--newvars", default="")
ap.add_argument("--parity-order", default="1,0", help="z-parities of the degree-D piece, in the order they are probed")
ap.add_argument("--all-parities", action="store_true", help="probe every parity even after a monomial target is found")
ap.add_argument("--reuse-probe", action="store_true", help="do not probe a parity whose log luprobe_D<D>_p<parity>.log with its "
                "RESULT lines is already in OUT_DIR (from an earlier --probe-only run): go on to the certificate")
args = ap.parse_args()
out = Path(args.out_dir)
out.mkdir(parents=True, exist_ok=True)
D = args.D
tag = f"D{D}"
zero = (["--zero", args.zero] if args.zero else []) + (["--extra", args.extra] if args.extra else []) \
    + (["--newvars", args.newvars] if args.newvars else [])
dims, found = [], []                               # found: (parity, monomial)
for parity in map(int, args.parity_order.split(",")):
    log = out / f"luprobe_{tag}_p{parity}.log"
    cmd = [sys.executable, str(PROBE), args.which, str(D), str(out / f"forms_{tag}_p{parity}.txt"), "--raw", args.raw,
           "--mult", args.mult, "--prime", str(args.prime), "--threads", str(args.threads), "--parity", str(parity),
           "--work", str(out / f"work_probe_{tag}"), "--cols", str(out / f"cols_{tag}")] + zero
    if log.exists() and f"RESULT parity {parity}: monomials" in log.read_text():
        print(f"parity {parity}: finished earlier; the probe log {log} is reused", flush=True)
    else:
        print(" ".join(cmd), flush=True)
        with open(log, "a") as fh:                 # M122: appended (a restart continues from the checkpoint)
            fh.write(f"=== start {datetime.datetime.now().isoformat(timespec='seconds')} host {socket.gethostname()} "
                     f"pid {os.getpid()}\n")
            fh.flush()
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            for ln in proc.stdout:
                fh.write(ln); fh.flush()
                print(ln, end="", flush=True)
        if proc.wait() != 0:
            print(f"RESULT: luprobe.py ended with status {proc.returncode} (parity {parity}): not a result")
            sys.exit(3)
    text = log.read_text()
    dl = re.findall(r"RESULT parity \d: .*K_D: dimension (\d+)", text)
    ml = re.findall(r"RESULT parity (\d): monomials mu with mu \* \S+ in the ideal: (.*)", text)
    if not dl or not ml:
        print(f"RESULT: no RESULT lines in {log} (parity {parity}): not a result")
        sys.exit(3)
    dims += [int(dl[-1])]                          # M122: the last finished run (there is only one)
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
       "--cols", str(out / f"cols_{tag}_p{parity}.txt")] + zero
print(" ".join(cmd), flush=True)
rc = subprocess.run(cmd).returncode
if rc != 0:
    print(f"RESULT: maccert.py ended with status {rc}; no certificate")
    sys.exit(3)
rc = subprocess.run([sys.executable, str(M120 / "certcheck.py"), str(cert), args.raw]).returncode
subprocess.run(["sha256sum", str(cert), args.raw])
sys.exit(rc)
