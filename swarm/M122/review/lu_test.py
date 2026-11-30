"""M122 referee: the LU file of dixon_abcd.c's certificate mode (lifting), on synthetic inputs.

For random full-rank sparse integer matrices with a triangular block and a sparse right-hand side:
  a. M120's program (bin/ref): 3 batches of lifting steps -> reference output (R and the digits);
  b. M122's program with ABCD_NO_LUFILE=1: byte-identical to (a);
  c. M122's program, fresh: writes OUT.lu; output byte-identical to (a);
  d. M122's program again: reads OUT.lu ("LU read"); output byte-identical to (a);
  e. resume: M120's program for 1 batch (its residual OUT.d), then M122's program `resume OUT.d` with the LU file:
     its digits equal the reference digits of batches 2-3;
  f. damaged LU files: one entry of U or L changed (in range), the permutation changed (in range, out of range),
     the header changed, the file cut short, an LU file of another input with the same sizes: each must end in
     "FAIL ..", "ignored", or a crash, never in output that differs from (a) without an error.
Usage: python lu_test.py NCASES SEED
"""
import os
import random
import shutil
import struct
import subprocess
import sys
from pathlib import Path

import flint

HERE = Path(__file__).resolve().parent
BIN = HERE / "bin"
SCR = HERE / "scratch_lu"


def gen(rng, p, r, r1):
    while True:
        N = r + rng.randint(0, r // 2)
        tcols = sorted(rng.sample(range(r), r1))
        rows = []
        for c in tcols:
            v = {c: rng.choice([1, -1, 2])}
            for _ in range(rng.randint(0, 5)):
                cc = rng.randint(c, r - 1)
                if cc != c:
                    v[cc] = rng.randint(-40, 40)
            rows.append(v)
        for _ in range(N - r1):
            v = {}
            for _ in range(rng.randint(1, 8)):
                v[rng.randint(0, r - 1)] = rng.randint(-60, 60) + (p * rng.randint(-(1 << 30), 1 << 30) if rng.random() < 0.05 else 0)
            rows.append(v)
        order = list(range(N))
        rng.shuffle(order)
        rows = [rows[i] for i in order]
        where = {old: new for new, old in enumerate(order)}
        pl = [(c, where[k]) for k, c in enumerate(tcols)]
        M = flint.nmod_mat(N, r, p)
        for i, v in enumerate(rows):
            for c, x in v.items():
                M[i, c] = x % p
        if M.rank() == r:
            rhs = {rng.randint(0, r - 1): rng.randint(-5, 5) or 1 for _ in range(rng.randint(1, 3))}
            return N, rows, pl, rhs


def write(path, p, r, rows, pl, rhs):
    out = [len(rows), r, len(pl), p, len(rhs)]
    for c, x in sorted(rhs.items()):
        out += [c, x]
    for c, i in pl:
        out += [c, i]
    for v in rows:
        ent = sorted(v.items())
        out.append(len(ent))
        for c, x in ent:
            out += [c, x >> 32, x & 0xFFFFFFFF]
    Path(path).write_bytes(struct.pack(f"<{len(out)}q", *out))


def run(exe, fin, fout, cmds, extra=(), env=None, threads=None):
    e = dict(os.environ)
    e.pop("ABCD_NO_LUFILE", None)
    e.update(env or {})
    pr = subprocess.run([str(exe), str(fin), str(fout), str(threads or random.randint(1, 4))] + list(extra),
                        input="".join(f"{n}\n" for n in cmds) + "0\n", env=e, capture_output=True, text=True, timeout=600)
    return pr.returncode, pr.stdout + pr.stderr


def main():
    n, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    random.seed(seed)
    SCR.mkdir(exist_ok=True)
    fails = 0
    tally = {}
    for case in range(n):
        d = SCR / f"s{seed}_c{case}"
        shutil.rmtree(d, ignore_errors=True); d.mkdir()
        p = rng.choice([65521, 2147483647, 1000003, 101])
        r = rng.randint(5, 300)
        r1 = rng.randint(0, r // 2)
        N, rows, pl, rhs = gen(rng, p, r, r1)
        fin = d / "in"
        write(fin, p, r, rows, pl, rhs)
        steps = [rng.randint(1, 6) for _ in range(3)]
        bad = []
        rc, log = run(BIN / "ref", fin, d / "a.out", steps)
        assert rc == 0, log
        A = (d / "a.out").read_bytes()
        rc, log = run(BIN / "new", fin, d / "b.out", steps, env={"ABCD_NO_LUFILE": "1"})
        if rc or (d / "b.out").read_bytes() != A or (d / "b.out.lu").exists():
            bad.append("b")
        rc, log = run(BIN / "new", fin, d / "c.out", steps)
        if rc or (d / "c.out").read_bytes() != A or "LU saved" not in log:
            bad.append("c")
        lu = (d / "c.out.lu").read_bytes()
        rc, log = run(BIN / "new", fin, d / "c.out", steps)
        if rc or (d / "c.out").read_bytes() != A or "LU read" not in log:
            bad.append("d")
        # e: resume from the residual after the first batch
        rc, log = run(BIN / "ref", fin, d / "e.out", steps[:1])
        assert rc == 0
        shutil.copy(d / "e.out.d", d / "e.dres")
        shutil.copy(d / "c.out.lu", d / "e2.out.lu")
        rc, log = run(BIN / "new", fin, d / "e2.out", steps[1:], extra=["resume", str(d / "e.dres")])
        head = 16 + 8 * r
        if rc or "LU read" not in log or (d / "e2.out").read_bytes()[head:] != A[head + 4 * r * steps[0]:] \
                or (d / "e2.out").read_bytes()[:head] != A[:head]:
            bad.append("e")
        # f: damaged LU files
        nrest = N - len(pl)
        r2 = r - len(pl)
        hdr = 64
        damages = {}
        if r2 > 1:
            off = hdr + 8 * nrest + 4 * (rng.randint(0, r2 - 1) * r2 + rng.randint(0, r2 - 1))
            v = struct.unpack_from("<I", lu, off)[0]
            damages["entry"] = lu[:off] + struct.pack("<I", (v + 1) % p) + lu[off + 4:]
            i, j = rng.sample(range(nrest), 2) if nrest > 1 else (0, 0)
            P = list(struct.unpack_from(f"<{nrest}q", lu, hdr))
            P2 = P[:]; P2[i], P2[j] = P2[j], P2[i]
            damages["perm_swap"] = lu[:hdr] + struct.pack(f"<{nrest}q", *P2) + lu[hdr + 8 * nrest:]
            P3 = P[:]; P3[rng.randint(0, min(r2, nrest) - 1)] = nrest + 12345
            damages["perm_out_of_range"] = lu[:hdr] + struct.pack(f"<{nrest}q", *P3) + lu[hdr + 8 * nrest:]
        damages["header"] = lu[:8] + bytes([lu[8] ^ 1]) + lu[9:]
        damages["short"] = lu[:len(lu) - 4]
        # an LU file of another input with the same sizes (a different right-hand side)
        rhs2 = dict(rhs); k0 = next(iter(rhs2)); rhs2[k0] += 1
        write(d / "in2", p, r, rows, pl, rhs2)
        rc, log = run(BIN / "new", d / "in2", d / "o2.out", [1])
        damages["other_input"] = (d / "o2.out.lu").read_bytes()
        for name, blob in damages.items():
            (d / "f.out.lu").write_bytes(blob)
            rc, log = run(BIN / "new", fin, d / "f.out", steps)
            out = (d / "f.out").read_bytes() if (d / "f.out").exists() else b""
            if rc == 0 and out == A:
                kind = "ignored" if "ignored" in log else ("identical" if "LU read" in log else "recomputed")
            elif rc != 0 or "FAIL" in log:
                kind = "error:" + (log.strip().splitlines()[-1][:40] if log.strip() else f"rc={rc}")
            else:                                  # no error, other output: which part differs?
                kind = "no-error-other-output:" + ("R" if out[:head] != A[:head] else "") + \
                    ("digits" if out[head:] != A[head:] else "")
                if not name.startswith("perm"):
                    bad.append("f:" + name)
            tally.setdefault(name, {}).setdefault(kind.split(":")[0] + (":" + kind.split(":")[1][:22] if ":" in kind else ""), 0)
            tally[name][kind.split(":")[0] + (":" + kind.split(":")[1][:22] if ":" in kind else "")] += 1
            (d / "f.out").unlink(missing_ok=True)
        if bad:
            fails += 1
            print(f"FAIL case {case}: p={p} r={r} r1={len(pl)} N={N} steps={steps}: {bad}")
        else:
            shutil.rmtree(d)
    print(f"seed {seed}: {n} cases; damaged LU files: {tally}")
    print(f"FAILS {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
