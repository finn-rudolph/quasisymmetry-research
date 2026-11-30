"""Referee of M124: an independent test of the resumable (chunked) LU of swarm/M124/lane/dixon_abcd.c (ABCD_LUCK).

Not the lane's generator (tests/lu_test.py) and not its checks: here
  * the inputs are built with planned rank structure: dependent rows (integer combinations of other rows, including
    triangular pivot rows), rows that are zero mod p but not zero over Z, zero rows, entries that are multiples of p
    before a triangular pivot, independent rows placed first ("early": the LU is complete before the last chunk) or
    last ("late") or shuffled; edge cases r2 = 0, r2 = 1, r1 = 0, h = 1, h >= nrest;
  * the expected rows R are computed by a separate reference in Python/numpy of the greedy chunked choice the lane
    describes (Schur rows in increasing row index; per chunk: reduction by the echelon rows found so far, then
    elimination with column skipping, pivot = first row in the current (swapped) order with a non-zero entry), and
    the program's R must equal it EXACTLY;
  * the digits are checked in Python integers: y A[R, :] = e_t mod p^S on every column, and A[R, :] is regular mod p
    (python-flint);
  * stops (ABCD_STOP_AFTER) and resumes with other ABCD_BLOCK / threads / ABCD_CHUNK: byte-identical output;
  * the lifting resumed from the residual after a batch (`resume DFILE`, maccert.py's checkpoint path) with the
    complete LU checkpoint: the continuation digits equal the uninterrupted run's;
  * damaged checkpoints: status 4, or (damage beyond the committed length) identical output; and two damages of the
    commit record's own fields (chunks done, chunk size), which no hash covers: what happens (reported, not failed:
    the lane does not claim them; the solution must still be checked correct);
  * h >= nrest: byte-identical to M120's program (the lane's claim "one chunk = M120's elimination").
Usage: python lu_indep.py NCASES SEED [maxr]     (binaries swarm/M124/review/bin/new, .../ref)
"""
import os
import random
import struct
import subprocess
import sys
import shutil
from pathlib import Path

import flint
import numpy as np

HERE = Path(__file__).resolve().parent
NEW, REF = HERE / "bin" / "new", HERE / "bin" / "ref"
SCR = HERE.parent / "scratch" / "review_lu_indep"
PRIMES = [3, 5, 101, 65521, 1000003, 2147483647]


def inv(a, p):
    return pow(int(a) % p, p - 2, p)


def gen(rng, r, p, mode):
    """rows (list of {col: int}), pivots [(col, row)] ascending, rhs {col: int}; A has rank r mod p"""
    r1 = rng.choice([0, r, r - 1] + [rng.randint(0, r)] * 5) if r > 1 else rng.randint(0, 1)
    pcols = sorted(rng.sample(range(r), r1))
    big = lambda: rng.choice([rng.randint(-2**70, 2**70), rng.randint(-9, 9), rng.randint(1, p - 1)])
    piv_rows = []
    for c in pcols:
        row = {c: rng.choice([rng.randint(1, p - 1), p * rng.randint(1, 5) + rng.randint(1, p - 1)])}
        for _ in range(rng.randint(0, 6)):
            j = rng.randint(c, r - 1)
            if j != c:
                row[j] = big()
        for _ in range(rng.randint(0, 2)):          # multiples of p before the pivot (allowed: zero mod p)
            if c:
                row[rng.randint(0, c - 1)] = p * rng.randint(-5, 5) or p
        piv_rows.append(row)
    dense = []
    ndense = r - r1 + rng.randint(0, max(1, (r - r1) // 2) + 3)
    pool = list(piv_rows)
    for _ in range(ndense):
        kind = rng.random()
        if kind < 0.55 or not pool:                 # a fresh sparse row
            row = {}
            for _ in range(rng.randint(1, 8)):
                row[rng.randint(0, r - 1)] = big()
            row = {k: v for k, v in row.items() if v}
            if not row:
                row = {rng.randint(0, r - 1): 1}
            dense.append(("fresh", row))
        elif kind < 0.85:                           # an integer combination of 1-3 earlier rows (dependent mod p)
            row = {}
            for src in rng.sample(pool, min(len(pool), rng.randint(1, 3))):
                cf = rng.choice([-3, -2, -1, 1, 2, 3])
                for k, v in src.items():
                    row[k] = row.get(k, 0) + cf * v
            row = {k: v for k, v in row.items() if v}
            if not row:
                row = {0: p}
            dense.append(("dep", row))
        elif kind < 0.93:                           # zero mod p, not zero over Z
            row = {rng.randint(0, r - 1): p * rng.randint(1, 1000) for _ in range(rng.randint(1, 4))}
            dense.append(("pmul", row))
        else:                                       # a row with one entry
            dense.append(("one", {rng.randint(0, r - 1): rng.randint(1, p - 1)}))
        if dense[-1][0] in ("fresh", "one"):        # combinations only of base rows: |entries| < 2^74
            pool.append(dense[-1][1])
    # complete the rank mod p
    def rank(rows):
        M = flint.nmod_mat(len(rows), r, p)
        for i, row in enumerate(rows):
            for k, v in row.items():
                M[i, k] = v % p
        return M.rank()
    while rank(piv_rows + [d[1] for d in dense]) < r:
        dense.append(("fresh", {rng.randint(0, r - 1): rng.randint(1, p - 1) for _ in range(rng.randint(1, 4))}))
    if mode == "early":
        dense.sort(key=lambda d: 0 if d[0] == "fresh" else 1)
    elif mode == "late":
        dense.sort(key=lambda d: 1 if d[0] == "fresh" else 0)
    else:
        rng.shuffle(dense)
    # row positions: pivot rows at random places among the dense rows (the order of the dense rows is kept)
    N = r1 + len(dense)
    ppos = sorted(rng.sample(range(N), r1))
    rows, k_d = [None] * N, 0
    pset = set(ppos)
    for i in range(N):
        if i not in pset:
            rows[i] = dense[k_d][1]; k_d += 1
    order_p = list(range(r1))
    rng.shuffle(order_p)                            # which pivot row sits where
    pivots = []
    for slot, k in zip(ppos, order_p):
        rows[slot] = piv_rows[k]
        pivots.append((pcols[k], slot))
    pivots.sort()
    rhs = {}
    for _ in range(rng.randint(1, min(r, 4))):
        rhs[rng.randint(0, r - 1)] = rng.choice([1, rng.randint(-2**40, 2**40) or 1])
    return rows, pivots, rhs


def write(path, rows, pivots, rhs, r, p):
    out = [len(rows), r, len(pivots), p, len(rhs)]
    for c, v in rhs.items():
        out += [c, v]
    for c, i in pivots:
        out += [c, i]
    for row in rows:
        out.append(len(row))
        for c, v in sorted(row.items()):
            assert abs(v) < 2**78, "an entry of 78 bits or more (outside dixon_abcd.c's contract)"
            out += [c, v >> 32, v & 0xFFFFFFFF]
    Path(path).write_bytes(struct.pack(f"<{len(out)}q", *out))


def reference_R(rows, pivots, r, p, h):
    """the rows R of the greedy chunked LU, recomputed independently (numpy, exact mod p)"""
    r1 = len(pivots)
    pcol = [c for c, _ in pivots]
    prow = {}
    for c, i in pivots:
        v = np.zeros(r, dtype=np.int64)
        for k, x in rows[i].items():
            v[k] = x % p
        prow[c] = v
    isp = set(pcol)
    dcols = [c for c in range(r) if c not in isp]
    r2 = len(dcols)
    prows = {i for _, i in pivots}
    rest = [i for i in range(len(rows)) if i not in prows]
    S = np.zeros((len(rest), r2), dtype=np.int64)
    for q, i in enumerate(rest):
        v = np.zeros(r, dtype=np.int64)
        for k, x in rows[i].items():
            v[k] = x % p
        for c in pcol:                             # ascending: the pivot rows are triangular
            if v[c]:
                cf = (int(v[c]) * inv(prow[c][c], p)) % p
                v = (v + (p - cf) * prow[c]) % p
        S[q] = v[dcols] if r2 else S[q]
    E = []                                         # (pc, row, q)
    nrest = len(rest)
    for q0 in range(0, nrest, h):
        if len(E) == r2:
            break
        C = S[q0:q0 + h].copy()
        hc = C.shape[0]
        for pc, er, _ in sorted(E, key=lambda t: t[0]):
            cf = (C[:, pc] * inv(er[pc], p)) % p
            C = (C + np.outer((p - cf) % p, er)) % p
        order = list(range(hc))
        first = 0
        for k in range(r2):
            if first >= hc:
                break
            pos = next((j for j in range(first, hc) if C[order[j], k]), None)
            if pos is None:
                continue
            order[first], order[pos] = order[pos], order[first]
            pr = C[order[first]].copy()
            iv = inv(pr[k], p)
            idx = order[first + 1:]
            if idx:
                cf = (C[idx, k] * iv) % p
                C[idx] = (C[idx] + np.outer((p - cf) % p, pr)) % p
            E.append((k, pr, q0 + order[first]))
            first += 1
    assert len(E) == r2, "reference: rank"
    return [i for _, i in pivots] + [rest[q] for _, _, q in E]


def runp(exe, fin, fout, cmds, env, threads, extra=()):
    e = {k: v for k, v in os.environ.items() if not k.startswith("ABCD_")}
    e.update(env)
    pr = subprocess.run([str(exe), str(fin), str(fout), str(threads)] + list(extra),
                        input="".join(f"{n}\n" for n in cmds) + "0\n", env=e, capture_output=True, text=True, timeout=900)
    return pr.returncode, pr.stdout + pr.stderr


def parse(b, r):
    R = list(struct.unpack_from(f"<{r}q", b, 16))
    S = (len(b) - 16 - 8 * r) // (4 * r)
    digs = [struct.unpack_from(f"<{r}I", b, 16 + 8 * r + 4 * r * s) for s in range(S)]
    return R, digs


def check_lifting(rows, R, digs, rhs, r, p):
    S = len(digs)
    if len(set(R)) != r:
        return "R not distinct"
    M = flint.nmod_mat(r, r, p)
    for a, i in enumerate(R):
        for c, x in rows[i].items():
            M[a, c] = x % p
    if M.rank() != r:
        return "A[R,:] singular mod p"
    y = [0] * r
    for s in reversed(range(S)):
        y = [yk * p + int(dk) for yk, dk in zip(y, digs[s])]
    acc = [0] * r
    for k, i in enumerate(R):
        if y[k]:
            for c, x in rows[i].items():
                acc[c] += y[k] * x
    mod = p ** S
    for c in range(r):
        if (acc[c] - rhs.get(c, 0)) % mod:
            return f"y A[R,:] != e_t mod p^{S} at column {c}"
    return None


def main():
    ncases, seed = int(sys.argv[1]), int(sys.argv[2])
    maxr = int(sys.argv[3]) if len(sys.argv) > 3 else 140
    rng = random.Random(seed)
    SCR.mkdir(parents=True, exist_ok=True)
    fails, notes = 0, []
    stats = {"early_stop": 0, "chunks": 0, "r2_0": 0, "one_chunk_eq_m120": 0, "done_damage_differs": 0,
             "h_damage_differs": 0}
    for case in range(ncases):
        p = rng.choice(PRIMES)
        r = rng.choice([1, 2, 3, rng.randint(4, 30)] + [rng.randint(30, maxr)] * 4)
        mode = rng.choice(["early", "late", "mixed"])
        rows, pivots, rhs = gen(rng, r, p, mode)
        N, r1 = len(rows), len(pivots)
        r2, nrest = r - r1, N - r1
        h = max(1, rng.choice([1, 2, 3, rng.randint(1, max(1, nrest)), rng.randint(1, max(1, nrest // 3) + 1), nrest, nrest + 5]))
        d = SCR / f"c{seed}_{case}"
        shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
        fin = d / "in"
        write(fin, rows, pivots, rhs, r, p)
        cmds = [2, 1, 3]
        msg = []

        def fail(s):
            nonlocal fails
            fails += 1
            msg.append("FAIL " + s)

        # a. uninterrupted
        env = {"ABCD_LUCK": str(d / "ckA"), "ABCD_CHUNK": str(h), "ABCD_BLOCK": str(rng.choice([2, 3, 7, 64, 128]))}
        (d / "ckA").mkdir()
        rc, out = runp(NEW, fin, d / "outA", cmds, env, rng.randint(1, 4))
        if rc != 0:
            fail(f"a: status {rc}: {out[-300:]}")
            print(f"case {case}: p={p} r={r} r1={r1} N={N} h={h} {mode}: " + "; ".join(msg), flush=True)
            continue
        A = (d / "outA").read_bytes()
        R, digs = parse(A, r)
        nch = sum(1 for ln in out.splitlines() if ln.startswith("LUCHUNK"))
        stats["chunks"] += nch
        if r2 and nch < (nrest + h - 1) // h:
            stats["early_stop"] += 1
        if r2 == 0:
            stats["r2_0"] += 1
        Rref = reference_R(rows, pivots, r, p, h)
        if R != Rref:
            fail("a: R differs from the reference greedy chunked choice")
        e = check_lifting(rows, R, digs, rhs, r, p)
        if e:
            fail("a: " + e)
        # b. stopped after a random chunk, resumed with other settings, maybe twice
        nchunk = (nrest + h - 1) // h
        if r2 and nch >= 2:
            ck = d / "ckB"; ck.mkdir()
            stop = rng.randint(1, nch - 1)
            rc1, _ = runp(NEW, fin, d / "outB", cmds, {"ABCD_LUCK": str(ck), "ABCD_CHUNK": str(h), "ABCD_STOP_AFTER": str(stop),
                                                       "ABCD_BLOCK": str(rng.choice([2, 5, 64]))}, rng.randint(1, 4))
            if rc1 != 9:
                fail(f"b: stop status {rc1}")
            shutil.copytree(ck, d / "ckPartial")
            with open(ck / "LU.bin", "ab") as fh:            # junk after the committed length
                fh.write(os.urandom(rng.randint(1, 5000)))
            rc2, out2 = runp(NEW, fin, d / "outB", cmds, {"ABCD_LUCK": str(ck), "ABCD_CHUNK": str(rng.randint(1, 50)),
                                                          "ABCD_BLOCK": str(rng.choice([2, 9, 128]))}, rng.randint(1, 4))
            if rc2 != 0 or "RESUME LU checkpoint" not in out2 or (d / "outB").read_bytes() != A:
                fail(f"b: resume status {rc2}, identical {(d / 'outB').exists() and (d / 'outB').read_bytes() == A}")
            # c. damaged partial checkpoints
            for kind in ("flip", "trunc", "foreign", "done+1", "h"):
                ckd = d / f"ck_{kind}"
                shutil.copytree(d / "ckPartial", ckd)
                bin_, com = ckd / "LU.bin", ckd / "LU.commit"
                rec = list(struct.unpack("<14q", com.read_bytes()))
                committed = rec[11]
                expect4 = True
                if kind == "flip":
                    if committed == 0:
                        continue
                    pos = rng.randrange(committed)
                    b = bytearray(bin_.read_bytes()); b[pos] ^= 1 << rng.randrange(8); bin_.write_bytes(bytes(b))
                elif kind == "trunc":
                    if committed == 0:
                        continue
                    os.truncate(bin_, rng.randrange(committed))
                elif kind == "foreign":
                    rhs2 = dict(rhs); k0 = next(iter(rhs2)); rhs2[k0] += 1
                    write(d / "in2", rows, pivots, rhs2, r, p)
                elif kind == "done+1":
                    if rec[9] + 1 > nchunk:
                        continue
                    rec[9] += 1; com.write_bytes(struct.pack("<14q", *rec)); expect4 = False
                elif kind == "h":
                    rec[8] = max(1, rec[8] + rng.choice([-1, 1, 7])); com.write_bytes(struct.pack("<14q", *rec)); expect4 = False
                fi = d / "in2" if kind == "foreign" else fin
                rc3, out3 = runp(NEW, fi, d / f"out_{kind}", cmds, {"ABCD_LUCK": str(ckd)}, rng.randint(1, 4))
                if expect4:
                    if rc3 != 4:
                        fail(f"c/{kind}: status {rc3}, expected 4")
                else:
                    if rc3 == 0:
                        b3 = (d / f"out_{kind}").read_bytes()
                        if b3 != A:
                            stats["done_damage_differs" if kind == "done+1" else "h_damage_differs"] += 1
                            R3, dg3 = parse(b3, r)
                            e3 = check_lifting(rows, R3, dg3, rhs, r, p)
                            if e3:
                                fail(f"c/{kind}: another output AND a wrong solution: {e3}")
                    elif rc3 not in (3, 4):
                        fail(f"c/{kind}: status {rc3}")
        # d. lifting resumed from a residual, with the complete LU checkpoint of (a)
        rc4, out4 = runp(NEW, fin, d / "outD1", [2], {"ABCD_LUCK": str(d / "ckA")}, rng.randint(1, 4))
        b4 = (d / "outD1").read_bytes() if (d / "outD1").exists() else b""
        if rc4 != 0 or len(b4) < 16 + 8 * r + 4 * r * min(1, len(digs)) or b4 != A[:len(b4)]:
            fail(f"d: first batch with the complete checkpoint: status {rc4}")
        elif len(digs) > 2 and "ZERO residual" not in out:
            rc5, out5 = runp(NEW, fin, d / "outD2", [1, 3], {"ABCD_LUCK": str(d / "ckA")}, rng.randint(1, 4),
                             extra=["resume", str(d / "outD1.d")])
            b5 = (d / "outD2").read_bytes()
            if rc5 != 0 or (nch and "RESUME LU checkpoint" not in out5) or b5[:16 + 8 * r] != A[:16 + 8 * r] \
                    or b5[16 + 8 * r:] != A[16 + 8 * r + 4 * r * 2:]:
                fail(f"d: resumed lifting: status {rc5}, continuation identical "
                     f"{b5[16 + 8 * r:] == A[16 + 8 * r + 4 * r * 2:]}")
        # e. one chunk = M120's program
        if h >= nrest:
            rc6, _ = runp(REF, fin, d / "outRef", cmds, {}, rng.randint(1, 4))
            if rc6 == 0 and (d / "outRef").read_bytes() == A:
                stats["one_chunk_eq_m120"] += 1
            else:
                fail(f"e: h >= nrest but not M120's output (status {rc6})")
        print(f"case {case}: p={p} r={r} r1={r1} N={N} nrest={nrest} h={h} chunks run {nch} of {nchunk} {mode}: "
              + ("; ".join(msg) if msg else "PASS"), flush=True)
        if not msg:
            shutil.rmtree(d, ignore_errors=True)
    print(f"seed {seed}: {ncases} cases, FAILS {fails}; {stats}")


if __name__ == "__main__":
    main()
