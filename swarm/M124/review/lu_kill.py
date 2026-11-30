"""Referee of M124: SIGKILL test of the resumable LU (ABCD_LUCK) on systems with r2 > 2048 (several column tiles).

Inputs from the referee's generator (lu_indep.gen's row kinds: fresh, dependent combinations, zero mod p, single
entries; the independent rows first, last, or shuffled), not the lane's.  Per system: an uninterrupted run (time T);
then runs killed with SIGKILL after a random delay in [0.02 s, T] (also inside appends, commits, the lifting), each
restart with another ABCD_BLOCK, thread count and ABCD_CHUNK (the checkpoint's chunk size must win), until a run ends.
The final output must be byte-identical to the uninterrupted run; the solution is checked in Python integers
(y A[R, :] = e_t mod p^S, A[R, :] regular mod p with python-flint).
Usage: python lu_kill.py NSYS SEED [FRAC [MAXKILLS]]   (delays in [0.02 s, FRAC * T]; default 1, 10)
"""
import os
import random
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

import flint

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lu_indep import NEW, parse, check_lifting, write  # noqa: E402

SCR = Path(__file__).resolve().parent.parent / "scratch" / "review_lu_kill"


def gen_large(rng, r, p, mode):
    r1 = rng.randint(0, 400)
    pcols = sorted(rng.sample(range(r), r1))
    big = lambda: rng.choice([rng.randint(-2**70, 2**70), rng.randint(-9, 9) or 1, rng.randint(1, p - 1)])
    piv_rows = []
    for c in pcols:
        row = {c: rng.randint(1, p - 1)}
        for _ in range(rng.randint(0, 8)):
            j = rng.randint(c, r - 1)
            if j != c:
                row[j] = big()
        piv_rows.append(row)
    dense, pool = [], list(piv_rows)
    for _ in range(r - r1 + rng.randint(0, (r - r1) // 3)):
        u = rng.random()
        if u < 0.6 or not pool:
            row = {rng.randint(0, r - 1): big() for _ in range(rng.randint(2, 12))}
            dense.append(("fresh", row))
        elif u < 0.9:
            row = {}
            for src in rng.sample(pool, min(len(pool), rng.randint(1, 3))):
                cf = rng.choice([-2, -1, 1, 2])
                for k, v in src.items():
                    row[k] = row.get(k, 0) + cf * v
            row = {k: v for k, v in row.items() if v} or {0: p}
            dense.append(("dep", row))
        else:
            dense.append(("pmul", {rng.randint(0, r - 1): p * rng.randint(1, 99)}))
        if dense[-1][0] == "fresh":                 # combinations only of base rows: |entries| < 2^74
            pool.append(dense[-1][1])

    def rank(rows):
        M = flint.nmod_mat(len(rows), r, p)
        for i, row in enumerate(rows):
            for k, v in row.items():
                M[i, k] = v % p
        return M.rank()
    allr = piv_rows + [d[1] for d in dense]           # complete the rank mod p: e_c for each non-pivot column c
    M = flint.nmod_mat(len(allr), r, p)                # of the reduced echelon form, plus a sparse tail
    for i, row in enumerate(allr):
        for k, v in row.items():
            M[i, k] = v % p
    E, rk = M.rref()
    piv = set()
    for i in range(rk):
        piv.add(next(j for j in range(r) if int(E[i, j])))
    for c in range(r):
        if c not in piv:
            row = {c: rng.randint(1, p - 1)}
            for _ in range(rng.randint(0, 3)):
                j = rng.randint(0, r - 1)
                if j > c:                          # leading column c: echelon with the rref rows
                    row[j] = rng.randint(1, p - 1)
            dense.append(("fresh", row))
    if mode == "early":
        dense.sort(key=lambda d: 0 if d[0] == "fresh" else 1)
    elif mode == "late":
        dense.sort(key=lambda d: 1 if d[0] == "fresh" else 0)
    else:
        rng.shuffle(dense)
    N = r1 + len(dense)
    ppos = sorted(rng.sample(range(N), r1))
    pset = set(ppos)
    rows, k = [None] * N, 0
    for i in range(N):
        if i not in pset:
            rows[i] = dense[k][1]; k += 1
    pivots = []
    for slot, kk in zip(ppos, range(r1)):
        rows[slot] = piv_rows[kk]
        pivots.append((pcols[kk], slot))
    rhs = {rng.randint(0, r - 1): rng.randint(1, 2**30) for _ in range(rng.randint(1, 3))}
    return rows, pivots, rhs


def start(fin, fout, env, threads, cmds):
    e = {k: v for k, v in os.environ.items() if not k.startswith("ABCD_")}
    e.update(env)
    pr = subprocess.Popen([str(NEW), str(fin), str(fout), str(threads)], stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=e, text=True)
    pr.stdin.write("".join(f"{n}\n" for n in cmds) + "0\n"); pr.stdin.flush()
    return pr


def main():
    nsys, seed = int(sys.argv[1]), int(sys.argv[2])
    frac = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0       # kill delays in [0.02 s, frac * T]
    maxk = int(sys.argv[4]) if len(sys.argv) > 4 else 10
    rng = random.Random(seed)
    fails, kills = 0, 0
    for s in range(nsys):
        p = rng.choice([65521, 1000003, 2147483647])
        r = rng.randint(2500, 3100)
        mode = rng.choice(["early", "late", "mixed"])
        rows, pivots, rhs = gen_large(rng, r, p, mode)
        N, r1 = len(rows), len(pivots)
        r2, nrest = r - r1, N - r1
        h = rng.randint(60, 500)
        d = SCR / f"s{seed}_{s}"
        shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
        fin = d / "in"
        write(fin, rows, pivots, rhs, r, p)
        cmds = [2, 2]
        (d / "ck0").mkdir()
        t0 = time.time()
        pr = start(fin, d / "out0", {"ABCD_LUCK": str(d / "ck0"), "ABCD_CHUNK": str(h)}, 4, cmds)
        out0, _ = pr.communicate(timeout=1800)
        T = time.time() - t0
        if pr.returncode != 0:
            print(f"system {s}: uninterrupted run status {pr.returncode}: {out0[-300:]}"); fails += 1; continue
        A = (d / "out0").read_bytes()
        nch = sum(1 for ln in out0.splitlines() if ln.startswith("LUCHUNK"))
        R, digs = parse(A, r)
        err = check_lifting(rows, R, digs, rhs, r, p)
        if err:
            print(f"system {s}: uninterrupted run: {err}"); fails += 1
        (d / "ck1").mkdir()
        nk, resumes, msg = 0, 0, "PASS"
        vary = rng.random() < 0.5                      # restarts with another ABCD_CHUNK (else as a job: the same)
        first = True
        while True:
            env = {"ABCD_LUCK": str(d / "ck1"), "ABCD_CHUNK": str(h if first or not vary else rng.randint(1, 900)),
                   "ABCD_BLOCK": str(rng.choice([2, 7, 32, 64, 128]))}
            first = False
            pr = start(fin, d / "out1", env, rng.randint(1, 4), cmds)
            if nk < maxk:
                try:
                    out1, _ = pr.communicate(timeout=rng.uniform(0.02, max(0.03, frac * T)))
                except subprocess.TimeoutExpired:
                    pr.send_signal(signal.SIGKILL); pr.communicate(); nk += 1
                    continue
            else:
                out1, _ = pr.communicate(timeout=1800)
            if "RESUME LU checkpoint" in out1:
                resumes += 1
            if pr.returncode != 0:
                msg = f"FAIL final run status {pr.returncode}: {out1[-300:]}"; fails += 1
            else:
                # the chunk size is fixed by the first start that commits a chunk: a first start killed before its
                # first commit leaves none, and the next start's ABCD_CHUNK decides (never the case in a job, where
                # ABCD_CHUNK is not set); then the reference is the uninterrupted run with the checkpoint's h
                import struct
                hck = struct.unpack("<14q", (d / "ck1" / "LU.commit").read_bytes())[8] if (d / "ck1" / "LU.commit").exists() else h
                ref = A
                if hck != h:
                    (d / "ckR").mkdir()
                    prr = start(fin, d / "outR", {"ABCD_LUCK": str(d / "ckR"), "ABCD_CHUNK": str(hck)}, 4, cmds)
                    prr.communicate(timeout=1800)
                    ref = (d / "outR").read_bytes()
                    msg = f"PASS (chunk size {hck} set by a later start; compared with the uninterrupted run at {hck})"
                    R1, dg1 = parse(ref, r)
                    e1 = check_lifting(rows, R1, dg1, rhs, r, p)
                    if e1:
                        msg = f"FAIL reference at h={hck}: {e1}"; fails += 1
                if (d / "out1").read_bytes() != ref:
                    msg = "FAIL output differs from the uninterrupted run"; fails += 1
            break
        kills += nk
        print(f"system {s}: p={p} r={r} r1={r1} r2={r2} nrest={nrest} h={h} ({nch} chunks run of {(nrest + h - 1) // h}) "
              f"{mode}, T={T:.1f} s, {nk} SIGKILLs ({'ABCD_CHUNK varied' if vary else 'same ABCD_CHUNK'}), final run resumed {'yes' if resumes else 'no'}: {msg}", flush=True)
        if msg.startswith("PASS") and not err:
            shutil.rmtree(d, ignore_errors=True)
    print(f"seed {seed}: {nsys} systems, {kills} SIGKILLs, FAILS {fails}")


if __name__ == "__main__":
    main()
