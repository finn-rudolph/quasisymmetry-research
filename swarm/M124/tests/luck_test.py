"""M124: the resumable (chunked) LU of dixon_abcd.c's certificate mode (ABCD_LUCK=CKDIR), on synthetic inputs.

For random full-rank sparse integer matrices with a triangular block and a sparse right-hand side (the generator of
M122's referee, swarm/M122/review/lu_test.py), with a random chunk size h (1 to nrest + 3):
  a. M124's program with the chunked LU: 3 batches of lifting steps; every step is checked by the program itself
     (x A[R, :] = d mod p on the sparse rows: "FAIL the solve mod p is wrong" otherwise);
  a'. independent checks in Python: A[R, :] is regular mod p (flint rank), and y = sum_s x_s p^s satisfies
     y A[R, :] = e_t mod p^S on every column, in Python integers;
  b. again on the complete checkpoint: the LU is read ("RESUME LU checkpoint"), the output is byte-identical to (a);
  c. a run stopped after a random chunk (ABCD_STOP_AFTER), random junk appended to LU.bin, then resumed with another
     ABCD_BLOCK, thread count and ABCD_CHUNK (ignored: the checkpoint's h is kept), possibly stopped and resumed again:
     output byte-identical to (a);
  d. a fresh run with another ABCD_BLOCK and thread count: byte-identical to (a);
  e. the checkpoint with one committed byte changed: refused, exit status 4;
  f. the checkpoint of (a) with another input (another right-hand side): refused, exit status 4;
  g. M120's program (right-looking LU) on the same input: the same number of digits per step; its R differs in
     general (another choice of rows), both solve their systems;
  h. one chunk (h >= nrest): the chunked LU is then M120's elimination (first non-zero pivot, the same row swaps), so
     its output (R and every digit) must be byte-identical to M120's.
Usage: python luck_test.py NCASES SEED BINDIR   (BINDIR/new built from swarm/M124/lane/dixon_abcd.c, BINDIR/ref from
swarm/M120/lane/dixon_abcd.c)
"""
import os
import random
import shutil
import struct
import subprocess
import sys
from pathlib import Path

import flint

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lu_test import gen, write  # noqa: E402

SCR = Path(__file__).resolve().parent.parent / "scratch" / "luck_test"


def run(exe, fin, fout, cmds, env=None, threads=None):
    e = {k: v for k, v in os.environ.items() if not k.startswith("ABCD_")}
    e.update(env or {})
    pr = subprocess.run([str(exe), str(fin), str(fout), str(threads or random.randint(1, 4))],
                        input="".join(f"{n}\n" for n in cmds) + "0\n", env=e, capture_output=True, text=True, timeout=600)
    return pr.returncode, pr.stdout + pr.stderr


def check_solution(out, rows, rhs, p, r):
    """A[R, :] regular mod p, and y A[R, :] = e_t mod p^S with y from the digits"""
    b = out
    rr, pp = struct.unpack_from("<2q", b, 0)
    R = list(struct.unpack_from(f"<{r}q", b, 16))
    nd = (len(b) - 16 - 8 * r) // (4 * r)
    if sorted(set(R)) != sorted(R) or len(R) != r:
        return "R not distinct"
    M = flint.nmod_mat(r, r, p)
    for a, i in enumerate(R):
        for c, x in rows[i].items():
            M[a, c] = x % p
    if M.rank() != r:
        return "A[R, :] singular"
    y = [0] * r
    for s in range(nd):
        dig = struct.unpack_from(f"<{r}I", b, 16 + 8 * r + 4 * r * s)
        for k in range(r):
            y[k] += dig[k] * p ** s
    mod = p ** nd
    acc = [0] * r
    for a, i in enumerate(R):
        if y[a]:
            for c, x in rows[i].items():
                acc[c] += y[a] * x
    for c in range(r):
        if (acc[c] - rhs.get(c, 0)) % mod:
            return f"y A[R,:] != e_t mod p^{nd} at column {c}"
    return None


def main():
    n, seed, bindir = int(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
    rng = random.Random(seed)
    random.seed(seed)
    SCR.mkdir(parents=True, exist_ok=True)
    fails, stats = 0, {"chunks": 0, "resumes": 0, "same_R_as_M120": 0}
    for case in range(n):
        d = SCR / f"s{seed}_c{case}"
        shutil.rmtree(d, ignore_errors=True); d.mkdir()
        p = rng.choice([65521, 2147483647, 1000003, 101])
        r = rng.randint(5, 300)
        r1 = rng.randint(0, r // 2)
        N, rows, pl, rhs = gen(rng, p, r, r1)
        nrest = N - len(pl)
        fin = d / "in"
        write(fin, p, r, rows, pl, rhs)
        steps = [rng.randint(1, 6) for _ in range(3)]
        h = rng.randint(1, nrest + 3)
        nchunk = (nrest + h - 1) // h
        bad = []
        env = {"ABCD_LUCK": str(d / "ck_a"), "ABCD_CHUNK": str(h)}
        (d / "ck_a").mkdir()
        rc, log = run(bindir / "new", fin, d / "a.out", steps, env)
        if rc or "LU rank=" not in log or "chunked" not in log:
            print(f"case {case}: run a failed: rc {rc}\n{log[-2000:]}", flush=True)
            fails += 1
            continue
        A = (d / "a.out").read_bytes()
        used = log.count("LUCHUNK ")
        stats["chunks"] += used
        why = check_solution(A, rows, rhs, p, r)
        if why:
            bad.append("a':" + why)
        rc, log = run(bindir / "new", fin, d / "a.out", steps, env)
        if rc or "RESUME LU checkpoint" not in log or "LUCHUNK" in log or (d / "a.out").read_bytes() != A:
            bad.append("b")
        # c: stop, junk, resume (maybe twice)
        (d / "ck_c").mkdir()
        envc = {"ABCD_LUCK": str(d / "ck_c"), "ABCD_CHUNK": str(h), "ABCD_BLOCK": str(rng.choice([2, 3, 8, 64]))}
        k = rng.randint(1, max(1, used))
        rc, log = run(bindir / "new", fin, d / "c.out", steps, dict(envc, ABCD_STOP_AFTER=str(k)))
        if k < used and (rc != 9 or "STOP after chunk" not in log):
            bad.append(f"c-stop(rc {rc})")
        if (d / "ck_c" / "LU.bin").exists():
            with open(d / "ck_c" / "LU.bin", "ab") as fh:
                fh.write(os.urandom(rng.randint(0, 5000)))
        if k + 1 < used and rng.random() < 0.5:
            k2 = rng.randint(k + 1, used - 1)
            rc, log = run(bindir / "new", fin, d / "c.out", steps,
                          dict(envc, ABCD_STOP_AFTER=str(k2), ABCD_CHUNK=str(rng.randint(1, 50)), ABCD_BLOCK="5"))
            stats["resumes"] += 1
            if rc != 9 or "RESUME LU checkpoint" not in log:
                bad.append(f"c-stop2(rc {rc})")
        rc, log = run(bindir / "new", fin, d / "c.out", steps,
                      dict(envc, ABCD_CHUNK=str(rng.randint(1, 50)), ABCD_BLOCK=str(rng.choice([2, 4, 16, 128]))))
        stats["resumes"] += 1
        if rc or (k < used and "RESUME LU checkpoint" not in log) or (d / "c.out").read_bytes() != A:
            bad.append(f"c(rc {rc})")
        # d: another block size and thread count
        (d / "ck_d").mkdir()
        rc, log = run(bindir / "new", fin, d / "d.out", steps,
                      {"ABCD_LUCK": str(d / "ck_d"), "ABCD_CHUNK": str(h), "ABCD_BLOCK": str(rng.choice([2, 7, 32]))})
        if rc or (d / "d.out").read_bytes() != A:
            bad.append("d")
        # e: one committed byte changed
        shutil.copytree(d / "ck_a", d / "ck_e")
        blob = bytearray((d / "ck_e" / "LU.bin").read_bytes())
        if blob:
            pos = rng.randrange(len(blob))
            blob[pos] ^= 1 << rng.randrange(8)
            (d / "ck_e" / "LU.bin").write_bytes(bytes(blob))
            rc, log = run(bindir / "new", fin, d / "e.out", steps, {"ABCD_LUCK": str(d / "ck_e")})
            if rc != 4:
                bad.append(f"e(rc {rc})")
        # f: another input
        rhs2 = dict(rhs); k0 = next(iter(rhs2)); rhs2[k0] += 1
        write(d / "in2", p, r, rows, pl, rhs2)
        rc, log = run(bindir / "new", d / "in2", d / "f.out", steps, {"ABCD_LUCK": str(d / "ck_a")})
        if rc != 4:
            bad.append(f"f(rc {rc})")
        # g: M120's program on the same input
        rc, log = run(bindir / "ref", fin, d / "g.out", steps)
        G = (d / "g.out").read_bytes()
        if rc or len(G) != len(A):
            bad.append("g")
        if G[:16 + 8 * r] == A[:16 + 8 * r]:
            stats["same_R_as_M120"] += 1
        (d / "ck_h").mkdir()
        rc, log = run(bindir / "new", fin, d / "h.out", steps,
                      {"ABCD_LUCK": str(d / "ck_h"), "ABCD_CHUNK": str(nrest + rng.randint(0, 3)), "ABCD_BLOCK": str(rng.choice([2, 5, 64]))})
        if rc or (d / "h.out").read_bytes() != G:
            bad.append("h")
        if bad:
            fails += 1
            print(f"FAIL case {case}: p={p} r={r} r1={len(pl)} N={N} h={h} chunks={nchunk} used={used} steps={steps}: {bad}", flush=True)
        else:
            shutil.rmtree(d)
    print(f"seed {seed}: {n} cases; {stats}")
    print(f"FAILS {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
