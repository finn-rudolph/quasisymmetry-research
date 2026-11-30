"""M124 copy of M122's luprobe.py (swarm/M122/lane/luprobe.py).  Changes (M122's REVIEW, Errors 2), nothing else:
  - the C program is M124's copy of dixon_abcd.c; it ends with status 4 when the checkpoint cannot be used (another
    input, or damaged); the message then says so (the same command fails again: remove the checkpoint directory);
    a stop by a signal or a time limit says that the same command continues; any other failure says what it was.
The files and the RESULT lines are M122's, byte for byte.

M122 copy of M120's luprobe.py: the same probe, RESUMABLE (a killed run, started again with the same command,
continues from its checkpoint).  Changes to M120's file (swarm/M120/lane/luprobe.py), nothing else:
  - the elimination is lane/dixon_abcd.c's chunked probe (row-incremental, append-only checkpoint in
    WORK/ck_p<parity>/; see the comment above probe_chunked there); --no-ckpt runs M120's right-looking probe;
  - maccert.py (the generators, monomials, rows) is imported from swarm/M120/lane/ unchanged;
  - the cols file and the forms file are written BEFORE the RESULT lines, so that a log with its RESULT lines means
    a finished parity; the checkpoint is deleted after them.
The outputs (dim I_D, K_D, the monomials, the cols file, the forms file) are the same as M120's: they are
invariants of the row space (the comment in dixon_abcd.c), and the forms are its reduced echelon form.

M120: the pure-degree probe by linear algebra mod p (CLAIM level), without a Groebner basis.

For the ideal of maccert.line_generators (a line, or "univ") and a degree D: the Macaulay matrix of all products
m * F_j of degree D (one z-parity at a time), columns = all monomials of that degree and parity with the TARGET
columns last (mu * MULT for the monomials mu in the parameters; MULT = r2 for part (ii-a), 1 for part (i)).
lane/dixon_abcd.c in probe mode eliminates mod p with column skipping.  Printed per parity:
  - dim I_D = the rank (the number univ_probe.py gets from Singular's leading monomials);
  - K_D = { forms phi in the parameters : phi * MULT in I_D }: its dimension and the monomials in it; a basis goes
    to OUT (same format as univ_probe.py: coefficients mod p);
  - with --cols PREFIX: the pivot columns (exponent tuples) to PREFIX_p<parity>.txt, for
    `maccert.py .. --cols FILE --solver abcd` (they replace the leading monomials of a Groebner basis).
Memory: 8 bytes x (rows - triangular) x (columns - triangular); the line `abcd probe: ..` gives the sizes before
the allocation.

Usage: swarm/sw run M120 swarm/M120/lane/luprobe.py WHICH D OUT [--raw FILE] [--mult r2|1] [--parity 0|1|both]
       [--prime P] [--threads N] [--work DIR] [--cols PREFIX] [--zero ..] [--extra ..]
"""
import argparse
import array
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

M120LANE = Path(__file__).resolve().parents[2] / "M120" / "lane"
sys.path.insert(0, str(M120LANE))
import maccert  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("which"); ap.add_argument("D", type=int); ap.add_argument("out")
ap.add_argument("--raw", default=None)
ap.add_argument("--mult", default="r2", help="r2 (default), 1, or any monomial in the unknowns, e.g. t2j1 or r2^2")
ap.add_argument("--parity", default="both"); ap.add_argument("--prime", type=int, default=2147483647)
ap.add_argument("--threads", type=int, default=1); ap.add_argument("--work", default=None)
ap.add_argument("--cols", default=None); ap.add_argument("--zero", default=""); ap.add_argument("--extra", default="")
ap.add_argument("--sizes", action="store_true", help="print the sizes of the matrices and stop (no elimination)")
ap.add_argument("--newvars", default="", help="extra variables used by --extra (z: weight 1, odd); they count as parameters")
ap.add_argument("--no-ckpt", action="store_true", help="M120's right-looking probe (no checkpoint; for comparisons)")
ap.add_argument("--keep-input", action="store_true", help="keep WORK/probe_p<parity>.in (tests: rerun dixon_abcd on it)")
args = ap.parse_args()
t0 = time.time()


def say(msg):
    print(f"[{time.time() - t0:7.0f} s] {msg}", flush=True)


if args.raw:
    maccert.RAW = Path(args.raw)
P, D = args.prime, args.D
zero = tuple(v for v in args.zero.split(",") if v)
extra = tuple(v for v in args.extra.split(",") if v)
names, w, odd, gens = maccert.line_generators(args.which, zero, extra, tuple(v for v in args.newvars.split(",") if v))
n = len(names)
pos = {v: i for i, v in enumerate(names)}
par = [v for v in ("k", "a", "b", "g", "s", "z") if v in names]
# multipliers: a comma-separated list of monomials in the unknowns ("1" for none); "linear" = 1 and every unknown
mult_list = (["1"] + [v for v in names if v not in par]) if args.mult == "linear" else args.mult.split(",")


def forms_of(DM):
    out = []

    def rec(i, left, cur):
        if i == len(par) - 1:
            out.append(tuple(cur + [left]))
            return
        for e in range(left + 1):
            rec(i + 1, left - e, cur + [e])
    if DM >= 0:
        rec(0, DM, [])
    return out


targets_all = []                                  # (exponent tuple, text)
for mt in mult_list:
    mult_e = [0] * n
    if mt != "1":
        for tok in mt.split("*"):
            v, _, pw = tok.partition("^")
            mult_e[pos[v]] += int(pw or 1)
    DM = D - sum(a * b for a, b in zip(w, mult_e))
    for mu in forms_of(DM):
        e = list(mult_e)
        for v, x in zip(par, mu):
            e[pos[v]] += x
        txt = "*".join(f"{v}^{x}" for v, x in zip(par, mu) if x) or "1"
        targets_all.append((tuple(e), txt if len(mult_list) == 1 else (txt + "*" + mt if mt != "1" else txt)))
work = Path(args.work or (args.out + ".work"))
work.mkdir(parents=True, exist_ok=True)
exe = work / "dixon_abcd"
subprocess.run(["cc", "-O3", "-march=native", "-fopenmp", str(Path(__file__).resolve().parent / "dixon_abcd.c"),
                "-o", str(exe)], check=True)
say(f"{args.which}, zero {zero}, extra {extra}, system {Path(maccert.RAW).name}: {n} variables, {len(gens)} generators, "
    f"degree {D}, multiplier {args.mult}, prime {P}")
forms = []
for parity in ((0, 1) if args.parity == "both" else (int(args.parity),)):
    target = {}                                  # packed target monomial -> text of mu
    for e, txt in targets_all:
        if sum(a * b for a, b in zip(odd, e)) % 2 == parity:
            target[maccert.pack(e)] = txt
    cols = maccert.monomials(w, odd, D, parity)
    colset = set(cols)
    assert all(m in colset for m in target)
    del colset
    order = sorted((m for m in cols if m not in target), key=lambda m: maccert.lead_key(m, n)) + list(target)
    cpos = {m: i for i, m in enumerate(order)}
    rows, row = maccert.rows_of(names, w, odd, gens, D, parity)
    piv, data = {}, array.array("q")
    for i in range(len(rows)):
        ent = [(cpos[m], c) for m, c in row(i)]
        lead = min((j for j, c in ent if c % P), default=None)
        if lead is not None and lead not in piv:
            piv[lead] = i
        if args.sizes:
            continue
        data.append(len(ent))
        for j, c in ent:
            if abs(c) >> 78:
                raise RuntimeError("a coefficient of 78 bits or more")
            data.append(j); data.append(c >> 32); data.append(c & 0xFFFFFFFF)
    pl = sorted(piv.items())
    nt = len(target)
    tri_k = []                                   # triangular pivot rows that lie in the target columns: elements of K_D
    for lead, i in pl:
        if lead >= len(order) - nt:
            v = [0] * nt
            for m, c in row(i):
                v[cpos[m] - (len(order) - nt)] = c % P
            tri_k.append(v)
    fin, fout = work / f"probe_p{parity}.in", work / f"probe_p{parity}.out"
    if not args.sizes:
        with open(fin, "wb") as fh:
            array.array("q", [len(rows), len(order), len(pl), P, 1, 0, 1]).tofile(fh)   # dummy right-hand side
            array.array("q", [x for pr in pl for x in pr]).tofile(fh)
            data.tofile(fh)
    del data
    nr, nc = len(rows) - len(pl), len(order) - len(pl)
    say(f"parity {parity}: abcd probe: {len(rows)} rows, {len(order)} columns ({len(target)} target columns), "
        f"{len(pl)} triangular pivot rows; dense block {nr} x {nc} = {8 * nr * nc / 2**30:.1f} GB")
    if args.sizes:
        continue
    ckdir = work / f"ck_p{parity}"
    ckarg = [] if args.no_ckpt else [str(ckdir)]
    if not args.no_ckpt:
        ckdir.mkdir(parents=True, exist_ok=True)
    proc = subprocess.Popen([str(exe), str(fin), str(fout), str(args.threads), "probe", str(len(target))] + ckarg,
                            stdout=subprocess.PIPE, text=True)
    last = ""
    for ln in proc.stdout:
        last = ln.strip()
        say("  " + last)                         # the C program prints a progress line every 10000 pivots
    rc = proc.wait()
    if rc != 0 or not last.startswith("PROBE rank"):
        if rc == 4:                              # M124: the C program refused the checkpoint (its message is above)
            say(f"parity {parity}: the checkpoint {ckdir} cannot be used (another input, or damaged; status 4): not a "
                f"result; the same command fails again: remove {ckdir} (its work is lost) or use another --work")
        elif rc < 0 or rc == 9:
            say(f"parity {parity}: the probe was stopped ({'signal ' + str(-rc) if rc < 0 else 'ABCD_STOP_AFTER'}; last "
                f"line: {last}): not a result; the same command continues from the last commit"
                f"{'' if args.no_ckpt else ' in ' + str(ckdir)}")
        else:
            say(f"parity {parity}: the probe failed (status {rc}; last line: {last}; the program's message is above): not "
                f"a result; once the cause is removed, the same command continues from the last commit")
        sys.exit(3)
    with open(fout, "rb") as fh:
        head = array.array("q"); head.fromfile(fh, 4)
        rank, r1, rank2, nk = head
        pc = array.array("q"); pc.fromfile(fh, rank)
        kk = array.array("q"); kk.fromfile(fh, nk * len(target))
    if not args.keep_input:
        fin.unlink()
    fout.unlink()
    tl = list(target.values())
    # reduced echelon form of the rows on the target columns (dense pivots there, and the triangular rows there)
    M = tri_k + [list(kk[i * nt:(i + 1) * nt]) for i in range(nk)]
    nk = len(M)
    red, pivcols = [], []
    for v in M:
        for rv, c in zip(red, pivcols):
            if v[c]:
                f = v[c]
                v = [(x - f * y) % P for x, y in zip(v, rv)]
        c = next((j for j, x in enumerate(v) if x), None)
        if c is None:
            continue
        inv = pow(v[c], -1, P)
        v = [x * inv % P for x in v]
        red = [[(x - rv[c] * y) % P for x, y in zip(rv, v)] if rv[c] else rv for rv in red]
        red.append(v); pivcols.append(c)
    assert len(red) == nk
    inside = [tl[c] for v, c in zip(red, pivcols) if sum(1 for x in v if x) == 1]
    for v in red:
        forms.append(" + ".join(f"{x}*{tl[j]}" for j, x in enumerate(v) if x))
    if args.cols:                                # M122: the files first, then the RESULT lines (they mark a finished parity)
        f = Path(f"{args.cols}_p{parity}.txt")
        f.write_text("\n".join(",".join(map(str, maccert.unpack(order[j], n))) for j in sorted(pc)) + "\n")
        say(f"pivot columns (maccert.py --cols) written to {f}")
    Path(args.out).write_text("\n".join(forms) + "\n")
    say(f"RESULT parity {parity}: {len(order)} monomials of degree {D}, dim I_D = {rank} (triangular {r1}); "
        f"K_D: dimension {nk} (of {nt} target monomials (forms in {par} times the multiplier) with this parity; multiplier {args.mult})")
    say(f"RESULT parity {parity}: monomials mu with mu * {args.mult} in the ideal: {', '.join(inside) or 'none'}")
    if os.environ.get("LUPROBE_KILL_AFTER_RESULT"):   # M124, tests: a kill between the RESULT lines and the removal
        os.kill(os.getpid(), signal.SIGKILL)
    if not args.no_ckpt:
        shutil.rmtree(ckdir, ignore_errors=True)
if args.sizes:
    sys.exit(0)
Path(args.out).write_text("\n".join(forms) + "\n")
say(f"K_D: total dimension {len(forms)}; basis written to {args.out}")
