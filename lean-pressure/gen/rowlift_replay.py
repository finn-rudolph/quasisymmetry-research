"""M200 (after M193's `gen/rowlift_alt_replay.py`, revision ac420cd). Replay lean4export exports of the reduced
rows with the six independent kernels of the toolchain; wall time, CPU time, peak RSS and peak virtual memory.

The exports (not in git, 28-35 MB each) are written from the repository root with the comparator's roots:

    STD="Quot Quot.mk Quot.lift Quot.ind propext Quot.sound Classical.choice Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd
         Nat.div Nat.mod Nat.beq Nat.ble Nat.land Nat.lor Nat.xor Nat.shiftLeft Nat.shiftRight String.ofList Char.ofNat
         List eagerReduce Nat String String.mk Char optParam autoParam semiOutParam outParam"
    swarm/sw lean-pressure M200 lake env leanexport QS.Lib.RowLiftRowN -- QS.RowLift.row_N QS.RowLift.row_N_model $STD \\
        | grep -v '^\\[sw\\]' > lean-pressure/scratch/M200_replay/new_N.ndjson
    # the original revision ac420cd, built in lean-pressure/scratch/M200_base: `lake -d scratch/M200_base env ...`

(inside `swarm/sw run`, leanexport cannot create its threads under the address-space cap). Then:

    swarm/sw run M200 lean-pressure/gen/rowlift_replay.py replay <name> [kernel ...]
    swarm/sw run M200 lean-pressure/gen/rowlift_replay.py tamper <name> <row> [<data file stem>]

`replay` runs the kernels on lean-pressure/scratch/M200_replay/<name>.ndjson, one process each (M191's kernel
commands, `--jobs=1` for con-*, `LEAN_NUM_THREADS=1`). `tamper` writes <name>_wrong.ndjson: the export with one
natural-number literal raised by one: the largest code of row <row>'s multipliers (`QS/Data/RowLiftMult<row>.lean`)
of at least 2^32 that occurs once in all row data files and once in the export (the export shares literals, so a
small code such as 1 would corrupt every use of that number). The statement's own data is corrupted. Row C's six
multiplier terms have small codes only; there the data file stem `RowLiftJetC32` (its base row) is used.
"""
import hashlib
import json
import os
import re
import resource
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rowlift_measure import status, tree  # noqa: E402

BIN = os.path.abspath("lean-pressure/.lake/toolchain/bin")
OUT = os.path.abspath("lean-pressure/scratch/M200_replay")
DATA = "lean-pressure/QS/Data"
# one Lean worker thread: the default count cannot be created under the address-space cap of `swarm/sw run`
ENV = dict(os.environ, PATH=BIN + os.pathsep + os.environ.get("PATH", ""), LEAN_ABORT_ON_PANIC="1",
           LEAN_NUM_THREADS="1")
LIMIT = 1800
KERNELS = ["lean4lean", "nanoda", "leanchecker", "leanchecker-paranoid", "con-leche", "con-ron"]


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def kernels(exp, jobs=1):
    cfg = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
    json.dump({"use_stdin": False, "export_file_path": exp,
               "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
               "unpermitted_axiom_hard_error": False, "num_threads": 4,
               "nat_extension": True, "string_extension": True}, cfg)
    cfg.close()
    return cfg.name, {
        "lean4lean": ["lean4lean", "--import", exp],
        "nanoda": ["nanoda_bin", cfg.name],
        "leanchecker": ["leanchecker", "--silent", "--from-export", exp],
        # not in the default set: leanchecker without --silent, which names the declaration it rejects
        "leanchecker-verbose": ["leanchecker", "--from-export", exp],
        "leanchecker-paranoid": ["leanchecker-paranoid", "--silent", "--from-export", exp],
        "con-leche": ["con-leche", f"--jobs={jobs}", exp],
        "con-ron": ["con-ron", f"--jobs={jobs}", exp],
    }


def run(cmd):
    """Run a kernel; (exit status, wall, cpu, peak RSS in KB, sampled peak VM in KB, output)."""
    t0 = time.time()
    p = subprocess.Popen(cmd, env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
    chunks = []
    os.set_blocking(p.stdout.fileno(), False)
    vm = 0
    while True:
        r = os.wait4(p.pid, os.WNOHANG)
        try:
            b = p.stdout.read()
            if b:
                chunks.append(b)
        except (BlockingIOError, TypeError):
            pass
        if r[0] == p.pid:
            _, st, ru = r
            break
        if time.time() - t0 > LIMIT:
            os.killpg(p.pid, 9)
            _, st, ru = os.wait4(p.pid, 0)
            chunks.append(b"\nTIMEOUT (unfinished, not a result)")
            break
        for q in tree(p.pid):
            vm = max(vm, status(q).get("VmPeak", 0))
        time.sleep(0.02)
    os.set_blocking(p.stdout.fileno(), True)
    rest = p.stdout.read()
    if rest:
        chunks.append(rest)
    return (os.waitstatus_to_exitcode(st), time.time() - t0, ru.ru_utime + ru.ru_stime, ru.ru_maxrss, vm,
            b"".join(chunks).decode(errors="replace"))


def replay(name, which):
    exp = os.path.join(OUT, f"{name}.ndjson")
    soft = resource.getrlimit(resource.RLIMIT_AS)[0]
    print(f"replay {name}.ndjson, {os.path.getsize(exp)} bytes, sha256 {sha(exp)}; address-space limit (ulimit -v) "
          + ("none" if soft == resource.RLIM_INFINITY else f"{soft / 2 ** 30:.1f} GiB"), flush=True)
    cfgname, ks = kernels(exp)
    bad = 0
    for k in which or KERNELS:
        rc, wall, cpu, rss, vm, out = run([os.path.join(BIN, ks[k][0])] + ks[k][1:])
        lines = out.strip().splitlines()
        slow = [l for l in lines if "took" in l and ("sum" in l or "deriv" in l)]
        print(f"  {k:21s} exit {rc}  wall {wall:6.2f} s  cpu {cpu:6.2f} s  peak RSS {rss / 1e6:.2f} GB  "
              f"peak VM {vm / 1e6:.2f} GB (sampled)  | {(lines or [''])[-1][:110]}", flush=True)
        for l in slow[:6]:
            print(f"    {l[:200]}")
        if rc != 0:
            for l in lines[:8]:
                print(f"    | {l[:220]}")
        bad += rc != 0
    os.unlink(cfgname)
    print(f"{name}: " + ("all kernels accept" if bad == 0 else f"{bad} kernel run(s) did not accept"), flush=True)


def tamper(name, row, stem=None):
    src = os.path.join(OUT, f"{name}.ndjson")
    text = open(src).read()
    # an export stores each literal once and shares it, so the literal must be used by the multiplier only: a code of
    # at least 2^32 that occurs once in all row data (`QS/Data/RowLift*.lean`), the largest such code first
    alldata = "".join(open(os.path.join(DATA, f)).read() for f in sorted(os.listdir(DATA)) if f.startswith("RowLift"))
    counts = {}
    for c in re.findall(r"nat_lit (\d+)\)", alldata):
        counts[c] = counts.get(c, 0) + 1
    stem = stem or f"RowLiftMult{row}"
    codes = re.findall(r"nat_lit (\d+)\)", open(os.path.join(DATA, f"{stem}.lean")).read())
    for lit in sorted(codes, key=int, reverse=True):
        if int(lit) < 2 ** 32 or counts[lit] != 1:
            continue
        hits = [m.start() for m in re.finditer('"natVal":"' + lit + '"', text)]
        if len(hits) == 1:
            break
    else:
        sys.exit("no suitable multiplier code")
    i = hits[0] + len('"natVal":"')
    print(f"{name}.ndjson: literal {lit} (a code in {stem}.lean, row {row}) occurs once; context: "
          + text[max(0, i - 60):i + 30].replace("\n", " "))
    bad = text[:i] + str(int(lit) + 1) + text[i + len(lit):]
    dst = os.path.join(OUT, f"{name}_wrong.ndjson")
    open(dst, "w").write(bad)
    print(f"wrote {name}_wrong.ndjson, {os.path.getsize(dst)} bytes, sha256 {sha(dst)}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "replay":
        replay(sys.argv[2], sys.argv[3:])
    elif cmd == "tamper":
        tamper(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    else:
        sys.exit(__doc__)
