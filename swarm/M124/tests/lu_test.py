"""M124: the LU file of dixon_abcd.c's certificate mode with M124's checks (hash, permutation, range), on synthetic
inputs.  Adapted from M122's referee test (swarm/M122/review/lu_test.py).

For random full-rank sparse integer matrices with a triangular block and a sparse right-hand side:
  a. M120's program (bin/ref): 3 batches of lifting steps -> reference output (R and the digits);
  b. M124's program (bin/new) with ABCD_NO_LUFILE=1: byte-identical to (a), no LU file;
  c. M124's program, fresh: writes OUT.lu; output byte-identical to (a);
  d. M124's program again: reads OUT.lu ("LU read"); output byte-identical to (a);
  e. resume: M120's program for 1 batch (its residual OUT.d), then M124's `resume OUT.d` with the LU file: its digits
     equal the reference digits of batches 2-3;
  f. damaged LU files (one entry changed in range, one entry >= p, two entries of P swapped, an entry of P duplicated,
     an entry of P out of range, the header, the file cut short, the LU file of another input with the same sizes,
     a file in M122's format): each must be refused at reading ("removed" or "ignored"), the LU computed again, the
     output byte-identical to (a), and a good LU file written again (the next run reads it);
  g. a forged file (one entry of L or U changed, the hash recomputed so that it passes): the run either ends in
     "FAIL the solve mod p is wrong" and removes the file, or gives (a) (the entry was not used); a rerun gives (a).
Usage: python lu_test.py NCASES SEED BINDIR   (BINDIR holds ref, new and m122, built from swarm/M120/lane/,
swarm/M124/lane/ and swarm/M122/lane/dixon_abcd.c)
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
SCR = HERE.parent / "scratch" / "lu_test"
MASK = (1 << 64) - 1
OFF = 1469598103934665603


def hmix(h, v):
    return (((h ^ v) * 0x100000001b3) + (h >> 29)) & MASK


def lu_hash(P, rows):
    h = OFF
    for x in P:
        h = hmix(h, x & MASK)
    for i, row in enumerate(rows):
        x = OFF ^ i
        for v in row:
            x = hmix(x, v)
        h = hmix(h, x)
    return h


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


def run(exe, fin, fout, cmds, extra=(), env=None):
    e = dict(os.environ)
    e.pop("ABCD_NO_LUFILE", None)
    e.update(env or {})
    pr = subprocess.run([str(exe), str(fin), str(fout), str(random.randint(1, 4))] + list(extra),
                        input="".join(f"{n}\n" for n in cmds) + "0\n", env=e, capture_output=True, text=True, timeout=600)
    return pr.returncode, pr.stdout + pr.stderr


def main():
    n, seed, bindir = int(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
    rng = random.Random(seed)
    random.seed(seed)
    SCR.mkdir(parents=True, exist_ok=True)
    fails, tally = 0, {}
    HDR = 72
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
        rc, log = run(bindir / "ref", fin, d / "a.out", steps)
        assert rc == 0, log
        A = (d / "a.out").read_bytes()
        head = 16 + 8 * r
        rc, log = run(bindir / "new", fin, d / "b.out", steps, env={"ABCD_NO_LUFILE": "1"})
        if rc or (d / "b.out").read_bytes() != A or (d / "b.out.lu").exists():
            bad.append("b")
        rc, log = run(bindir / "new", fin, d / "c.out", steps)
        if rc or (d / "c.out").read_bytes() != A or "LU saved" not in log:
            bad.append("c")
        lu = (d / "c.out.lu").read_bytes()
        rc, log = run(bindir / "new", fin, d / "c.out", steps)
        if rc or (d / "c.out").read_bytes() != A or "LU read" not in log:
            bad.append("d")
        rc, log = run(bindir / "ref", fin, d / "e.out", steps[:1])
        assert rc == 0
        shutil.copy(d / "e.out.d", d / "e.dres")
        shutil.copy(d / "c.out.lu", d / "e2.out.lu")
        rc, log = run(bindir / "new", fin, d / "e2.out", steps[1:], extra=["resume", str(d / "e.dres")])
        if rc or "LU read" not in log or (d / "e2.out").read_bytes()[head:] != A[head + 4 * r * steps[0]:] \
                or (d / "e2.out").read_bytes()[:head] != A[:head]:
            bad.append("e")
        nrest, r2 = N - len(pl), r - len(pl)
        P = list(struct.unpack_from(f"<{nrest}q", lu, HDR))
        U0 = HDR + 8 * nrest
        LU = [list(struct.unpack_from(f"<{r2}I", lu, U0 + 4 * r2 * i)) for i in range(r2)]
        assert lu_hash(P, LU) == struct.unpack_from("<Q", lu, 64)[0], "the Python hash differs from the C hash"

        def with_P(P2):
            return lu[:HDR] + struct.pack(f"<{nrest}q", *P2) + lu[U0:]
        damages = {}
        if r2 > 1:
            off = U0 + 4 * (rng.randint(0, r2 - 1) * r2 + rng.randint(0, r2 - 1))
            v = struct.unpack_from("<I", lu, off)[0]
            damages["entry"] = lu[:off] + struct.pack("<I", (v + 1) % p) + lu[off + 4:]
            damages["entry_ge_p"] = lu[:off] + struct.pack("<I", p + rng.randint(0, 5)) + lu[off + 4:]
        if nrest > 1:
            i, j = rng.sample(range(nrest), 2)
            P2 = P[:]; P2[i], P2[j] = P2[j], P2[i]
            damages["perm_swap"] = with_P(P2)
            P2 = P[:]; P2[i] = P2[j]
            damages["perm_dup"] = with_P(P2)
        P3 = P[:]; P3[rng.randint(0, nrest - 1)] = nrest + 12345
        damages["perm_out_of_range"] = with_P(P3)
        damages["header"] = lu[:8] + bytes([lu[8] ^ 1]) + lu[9:]
        damages["short"] = lu[:len(lu) - 4]
        rhs2 = dict(rhs); k0 = next(iter(rhs2)); rhs2[k0] += 1
        write(d / "in2", p, r, rows, pl, rhs2)
        rc, log = run(bindir / "new", d / "in2", d / "o2.out", [1])
        damages["other_input"] = (d / "o2.out.lu").read_bytes()
        rc, log = run(bindir / "m122", fin, d / "m.out", [1])
        damages["m122_format"] = (d / "m.out.lu").read_bytes()
        for name, blob in damages.items():
            (d / "f.out.lu").write_bytes(blob)
            rc, log = run(bindir / "new", fin, d / "f.out", steps)
            out = (d / "f.out").read_bytes() if (d / "f.out").exists() else b""
            refused = ("removed" in log or "ignored" in log) and "LU read" not in log
            ok = rc == 0 and out == A and refused and "LU saved" in log and (d / "f.out.lu").read_bytes() == lu
            kind = ("refused-recomputed" if ok else f"BAD rc={rc} same={out == A} refused={refused}")
            if not ok:
                bad.append("f:" + name)
            tally.setdefault(name, {}).setdefault(kind, 0)
            tally[name][kind] += 1
            (d / "f.out").unlink(missing_ok=True)
        # g: a forged file that passes every check (hash recomputed) but holds a wrong entry
        if r2 > 1:
            i, j = rng.randint(0, r2 - 1), rng.randint(0, r2 - 1)
            LU2 = [row[:] for row in LU]
            LU2[i][j] = (LU2[i][j] + 1 + rng.randint(0, p - 3)) % p
            if i == j and LU2[i][j] == 0:
                LU2[i][j] = 1
            blob = bytearray(lu)
            for k in range(r2):
                struct.pack_into(f"<{r2}I", blob, U0 + 4 * r2 * k, *LU2[k])
            struct.pack_into("<Q", blob, 64, lu_hash(P, LU2))
            (d / "g.out.lu").write_bytes(bytes(blob))
            rc, log = run(bindir / "new", fin, d / "g.out", steps)
            out = (d / "g.out").read_bytes() if (d / "g.out").exists() else b""
            if "LU read" not in log:
                kind = "BAD not read"
            elif "FAIL the solve mod p is wrong" in log:
                kind = "FAIL+removed" if ("LU file" in log and "removed" in log and not (d / "g.out.lu").exists()) else "BAD FAIL kept"
            elif rc == 0 and out == A:
                kind = "identical (entry unused)"
            else:
                kind = f"BAD rc={rc} other output"
            rc2, log2 = run(bindir / "new", fin, d / "g.out", steps)
            if kind.startswith("FAIL") and (rc2 or (d / "g.out").read_bytes() != A or "LU saved" not in log2):
                kind = "BAD rerun"
            if kind.startswith("BAD"):
                bad.append("g")
            tally.setdefault("forged", {}).setdefault(kind, 0)
            tally["forged"][kind] += 1
        if bad:
            fails += 1
            print(f"FAIL case {case}: p={p} r={r} r1={len(pl)} N={N} steps={steps}: {bad}", flush=True)
        else:
            shutil.rmtree(d)
    print(f"seed {seed}: {n} cases; damaged LU files: {tally}")
    print(f"FAILS {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
