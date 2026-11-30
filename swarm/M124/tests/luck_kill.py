"""M124: SIGKILL test of the resumable LU (ABCD_LUCK) on larger synthetic inputs (r2 > 2048: several column tiles in
reduce_by_E and eliminate32), in the manner of M122's referee kill test (swarm/M122/review/kill_test.py).

For each round: a random full-rank sparse matrix (r = 2400-3600 columns, a triangular block, N up to 1.5 r rows), a
chunk size h giving 8-40 chunks; the uninterrupted run (3 batches of lifting steps) is the reference; then the same
input in a fresh checkpoint directory, killed (SIGKILL) after random delays, also during the appends and commits,
and started again with other ABCD_BLOCK and thread counts until it ends: its output must be byte-identical to the
reference, and the reference's solution is checked in Python (A[R, :] regular mod p by flint; y A[R, :] = e_t mod
p^S on every column).
Usage: python luck_kill.py ROUNDS SEED BINDIR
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
from luck_test import check_solution  # noqa: E402
from lu_test import write  # noqa: E402

SCR = Path(__file__).resolve().parent.parent / "scratch" / "luck_kill"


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
            for _ in range(rng.randint(2, 10)):
                v[rng.randint(0, r - 1)] = rng.randint(-60, 60)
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


def main():
    rounds, seed, bindir = int(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
    rng = random.Random(seed)
    SCR.mkdir(parents=True, exist_ok=True)
    fails, kills = 0, 0
    for rd in range(rounds):
        d = SCR / f"s{seed}_r{rd}"
        shutil.rmtree(d, ignore_errors=True); d.mkdir()
        p = rng.choice([65521, 2147483647, 1000003])
        r = rng.randint(2400, 3600)
        r1 = rng.randint(0, r // 4)
        N, rows, pl, rhs = gen(rng, p, r, r1)
        nrest = N - len(pl)
        h = max(1, nrest // rng.randint(8, 40))
        write(d / "in", p, r, rows, pl, rhs)
        steps = [rng.randint(1, 4) for _ in range(3)]
        inp = "".join(f"{n}\n" for n in steps) + "0\n"
        base = {k: v for k, v in os.environ.items() if not k.startswith("ABCD_")}
        (d / "ck_ref").mkdir()
        t0 = time.time()
        pr = subprocess.run([str(bindir / "new"), str(d / "in"), str(d / "ref.out"), "4"], input=inp, text=True,
                            capture_output=True, env=dict(base, ABCD_LUCK=str(d / "ck_ref"), ABCD_CHUNK=str(h)), timeout=1200)
        tref = time.time() - t0
        assert pr.returncode == 0, pr.stdout[-2000:] + pr.stderr
        A = (d / "ref.out").read_bytes()
        why = check_solution(A, rows, rhs, p, r)
        (d / "ck").mkdir()
        nk, end = 0, False
        while not end:
            env = dict(base, ABCD_LUCK=str(d / "ck"), ABCD_CHUNK=str(h if nk == 0 else rng.randint(1, 99)),
                       ABCD_BLOCK=str(rng.choice([2, 8, 64, 128])))
            proc = subprocess.Popen([str(bindir / "new"), str(d / "in"), str(d / "k.out"), str(rng.randint(1, 4))],
                                    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
            delay = rng.uniform(0.05, max(0.1, tref * 0.6))
            try:
                out, _ = proc.communicate(inp, timeout=delay)
                assert proc.returncode == 0, out[-2000:]
                end = True
            except subprocess.TimeoutExpired:
                proc.send_signal(signal.SIGKILL)
                proc.communicate()
                nk += 1
            if nk > 60:
                break
        kills += nk
        same = end and (d / "k.out").read_bytes() == A
        status = "PASS" if same and not why else f"FAIL (identical {same}, check {why})"
        print(f"round {rd}: p={p} r={r} r2={r - len(pl)} nrest={nrest} h={h} ({(nrest + h - 1) // h} chunks), "
              f"reference {tref:.1f} s, {nk} kills: {status}", flush=True)
        if status != "PASS":
            fails += 1
        else:
            shutil.rmtree(d)
    print(f"seed {seed}: {rounds} rounds, {kills} kills; FAILS {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
