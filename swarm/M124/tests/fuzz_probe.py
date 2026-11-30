"""M124 copy of M122's referee test (swarm/M122/review/), run on M124's binary.  M122 referee: randomized differential test of the probe of dixon_abcd.c.

Synthetic probe inputs (the binary format of swarm/M120/lane/dixon_abcd.c, written here, not by luprobe.py) with
a triangular block, low rank, skipped columns, target columns (some of them triangular pivots), rows that are zero mod
p, entries that are multiples of p, negative and large (up to 2^70) entries.  For each case:
  - independent engine: python-flint nmod_mat.rref of the whole matrix A mod p (no triangular split): rank, the pivot
    columns (column rank profile), and rowspace(A) ∩ span(target columns) as an rref;
  - M120's probe (bin/ref: 64-bit blocked, ABCD_BLOCK=1 plain loop, ABCD_S32=1);
  - M122's chunked probe (bin/new with a checkpoint directory; random chunk size, block size, threads);
  - M122's chunked probe stopped (ABCD_STOP_AFTER) and resumed with OTHER ABCD_CHUNK / ABCD_BLOCK / threads, and with
    junk appended to E.bin: its output file must be byte-identical to the uninterrupted chunked run with the same h.
Each probe output is reduced to (rank, sorted pivot columns, rref of [triangular target rows; K rows]) and compared
with the engine.  Usage: python fuzz_probe.py NCASES SEED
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
BIN = HERE.parent / "scratch" / "bin"           # M124: ref = M120, new = M124
SCR = HERE.parent / "scratch" / "fuzz"
NEW = Path(os.environ.get("FUZZ_NEW", str(BIN / "new")))      # a mutant for the harness check
PRIMES = [3, 5, 7, 65521, 2147483647, 1000003]


BIG = len(sys.argv) > 3 and sys.argv[3] == "big"       # r2 > 2048: several column tiles in reduce_by_E


def gen_case(rng):
    p = rng.choice(PRIMES)
    r = rng.randint(2100, 4200) if BIG else rng.randint(4, 260)
    ntc = rng.randint(0, min(r, 60 if BIG else 40))
    # hidden basis: sparse integer vectors with random leading columns; some purely on the targets
    nb = rng.randint(r // 3, r * 2 // 3) if BIG else rng.randint(1, max(1, r * 2 // 3))
    basis = []
    for _ in range(nb):
        if ntc and rng.random() < 0.3:
            lead = rng.randint(r - ntc, r - 1)
        else:
            lead = rng.randint(0, r - 1)
        v = {}
        v[lead] = rng.choice([1, -1, rng.randint(-9, 9) or 1])
        for _ in range(rng.randint(0, 8)):
            c = rng.randint(lead, r - 1)
            v[c] = rng.randint(-20, 20)
        basis.append(v)
    rows = []
    # triangular pivot rows: distinct pivot columns, the first entry non-zero mod p at the pivot column
    r1 = rng.randint(0, min(r // 2, r - ntc))          # both programs require NT <= r2
    tcols = sorted(rng.sample(range(r), r1))
    tri = []
    for c in tcols:
        v = {c: rng.choice([1, -1, 2, p + 1])}
        for _ in range(rng.randint(0, 6)):
            cc = rng.randint(c + 1, r - 1) if c + 1 < r else c
            if cc != c:
                v[cc] = rng.randint(-30, 30)
        if rng.random() < 0.2 and c > 0:
            v[rng.randint(0, c - 1)] = p * rng.randint(1, 5)        # a multiple of p before the pivot
        tri.append(v)
    N = rng.randint(r // 2, r + r // 4) if BIG else rng.randint(1, 3 * r)
    allrows = []
    for i in range(N):
        v = {}
        k = rng.choice([0, 1, 1, 2, 3])
        for _ in range(k):
            b = rng.choice(basis)
            f = rng.randint(-5, 5)
            for c, x in b.items():
                v[c] = v.get(c, 0) + f * x
        if tri and rng.random() < 0.4:                             # mix in triangular rows
            b = rng.choice(tri)
            f = rng.randint(-5, 5)
            for c, x in b.items():
                v[c] = v.get(c, 0) + f * x
        if rng.random() < 0.05:
            v = {c: p * rng.randint(-3, 3) for c in v}            # zero mod p, non-zero over Z
        allrows.append(v)
    # insert the triangular rows at random positions
    pos = sorted(rng.sample(range(N + r1), r1))
    rows = []
    it = iter(allrows)
    tri_at = {}
    ti = 0
    for j in range(N + r1):
        if ti < r1 and pos[ti] == j:
            tri_at[ti] = len(rows)
            rows.append(tri[ti])
            ti += 1
        else:
            rows.append(next(it))
    # add large multiples of p to some entries (the hi/lo path) and drop exact zeros sometimes
    for v in rows:
        for c in list(v):
            if rng.random() < 0.05:
                v[c] += p * rng.randint(-(1 << 38), 1 << 38)
            if v[c] == 0 and rng.random() < 0.5:
                del v[c]
    pl = [(c, tri_at[k]) for k, c in enumerate(tcols)]
    return p, r, ntc, rows, pl


def write_input(path, p, r, rows, pl):
    out = [len(rows), r, len(pl), p, 1, 0, 1]
    for c, i in pl:
        out += [c, i]
    for v in rows:
        ent = sorted(v.items())
        rng_order = ent
        out.append(len(rng_order))
        for c, x in rng_order:
            assert abs(x) < (1 << 78)
            out += [c, x >> 32, x & 0xFFFFFFFF]
    with open(path, "wb") as fh:
        fh.write(struct.pack(f"<{len(out)}q", *out))


def engine(p, r, ntc, rows):
    """flint: rank, pivot columns, rref of rowspace ∩ span(targets) (on the target columns)."""
    N = len(rows)
    M = flint.nmod_mat(N, r, p)
    for i, v in enumerate(rows):
        for c, x in v.items():
            M[i, c] = x % p
    R, rank = M.rref()
    piv = []
    K = []
    for i in range(rank):
        c = next(j for j in range(r) if int(R[i, j]))
        piv.append(c)
        if c >= r - ntc:
            K.append([int(R[i, j]) for j in range(r - ntc, r)])
    return rank, piv, K


def rref_rows(vecs, n, p):
    if not vecs or n == 0:
        return []
    M = flint.nmod_mat(len(vecs), n, p)
    for i, v in enumerate(vecs):
        for j, x in enumerate(v):
            M[i, j] = x % p
    R, rk = M.rref()
    return [[int(R[i, j]) for j in range(n)] for i in range(rk)]


def read_out(path, ntc):
    b = Path(path).read_bytes()
    rank, r1, rank2, nk = struct.unpack_from("<4q", b, 0)
    pc = list(struct.unpack_from(f"<{rank}q", b, 32))
    off = 32 + 8 * rank
    kk = struct.unpack_from(f"<{nk * ntc}q", b, off)
    assert len(b) == off + 8 * nk * ntc, "trailing bytes in the output"
    return rank, r1, rank2, nk, pc, [list(kk[i * ntc:(i + 1) * ntc]) for i in range(nk)]


def canon(p, r, ntc, rows, pl, out):
    rank, r1, rank2, nk, pc, kk = out
    tri_k = []
    for c, i in pl:
        if c >= r - ntc:
            v = [0] * ntc
            for cc, x in rows[i].items():
                assert cc >= r - ntc or x % p == 0
                if cc >= r - ntc:
                    v[cc - (r - ntc)] = x % p
            tri_k.append(v)
    return rank, sorted(pc), rref_rows(tri_k + kk, ntc, p)


def run(exe, fin, fout, threads, extra, env):
    e = dict(os.environ)
    for k in ("ABCD_CHUNK", "ABCD_BLOCK", "ABCD_S32", "ABCD_STOP_AFTER"):
        e.pop(k, None)
    e.update({k: str(v) for k, v in env.items()})
    pr = subprocess.run([str(exe), str(fin), str(fout), str(threads)] + extra, env=e, capture_output=True, text=True,
                        timeout=600)
    return pr.returncode, pr.stdout + pr.stderr


def main():
    ncases, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    SCR.mkdir(exist_ok=True)
    fails = 0
    stats = {"cases": 0, "resumes": 0, "kd_pos": 0, "p_small": 0, "multi_chunk": 0}
    for case in range(ncases):
        d = SCR / f"s{seed}_c{case}"
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir()
        p, r, ntc, rows, pl = gen_case(rng)
        fin = d / "in"
        write_input(fin, p, r, rows, pl)
        ntarg = ["probe", str(ntc)]
        want = engine(p, r, ntc, rows)
        got = {}
        # M120's probe in three storage/elimination variants
        for name, env in (("ref64", {}), ("ref_plain", {"ABCD_BLOCK": 1}), ("ref32", {"ABCD_S32": 1})):
            rc, log = run(BIN / "ref", fin, d / name, rng.randint(1, 4), ntarg, env)
            assert rc == 0, (name, log)
            got[name] = canon(p, r, ntc, rows, pl, read_out(d / name, ntc))
        # M122's chunked probe, uninterrupted
        nrest = len(rows) - len(pl)
        h = rng.choice([200, 129, 512, max(1, nrest // 3)]) if BIG else rng.choice([1, 2, 3, 5, 7, 16, 64, max(1, nrest // 3), nrest + 5])
        B = rng.choice([2, 3, 4, 64, 128])
        ck = d / "ck_full"; ck.mkdir()
        rc, log = run(NEW, fin, d / "new_full", rng.randint(1, 4), ntarg + [str(ck)], {"ABCD_CHUNK": h, "ABCD_BLOCK": B})
        assert rc == 0, log
        assert "CHUNKED probe" in log
        got["new"] = canon(p, r, ntc, rows, pl, read_out(d / "new_full", ntc))
        nchunk = (nrest + h - 1) // h
        # M122's chunked probe, stopped and resumed (other env on resume), with junk appended
        ck2 = d / "ck_res"; ck2.mkdir()
        stops = sorted(rng.sample(range(1, nchunk), min(3, max(0, nchunk - 1)))) if nchunk > 1 else []
        for si, s in enumerate(stops):        # the first run fixes h; later runs pass another ABCD_CHUNK (ignored)
            rc, log = run(NEW, fin, d / "new_res", rng.randint(1, 4), ntarg + [str(ck2)],
                          {"ABCD_CHUNK": h if si == 0 else rng.choice([h, h + 1, 3, 1000]), "ABCD_BLOCK": rng.choice([2, 64]),
                           "ABCD_STOP_AFTER": s})
            assert rc == 9 and f"STOP after chunk {s}" in log, log
            if rng.random() < 0.5:
                with open(ck2 / "E.bin", "ab") as fh:
                    fh.write(os.urandom(rng.randint(1, 5000)))
            stats["resumes"] += 1
        rc, log = run(NEW, fin, d / "new_res", rng.randint(1, 4), ntarg + [str(ck2)],
                      {"ABCD_CHUNK": rng.choice([h, 2, 999]) if stops else h, "ABCD_BLOCK": rng.choice([2, 64, 128])})
        assert rc == 0, log
        if stops:
            assert f"RESUME checkpoint" in log and f"chunk {stops[-1]} done (chunk size {h})" in log, log
        same = (d / "new_res").read_bytes() == (d / "new_full").read_bytes()
        ok = all(g == want_c for g, want_c in [(v, (want[0], sorted(want[1]), want[2])) for v in got.values()]) and same
        stats["cases"] += 1
        stats["kd_pos"] += bool(want[2])
        stats["p_small"] += p < 100
        stats["multi_chunk"] += nchunk > 1
        if not ok:
            fails += 1
            print(f"FAIL case {case}: p={p} r={r} ntc={ntc} N={len(rows)} r1={len(pl)} h={h} B={B} stops={stops} "
                  f"same={same}")
            for k, v in got.items():
                print("  ", k, v[0], v[0] == want[0], v[1] == sorted(want[1]), v[2] == want[2])
            print("   engine", want[0], len(want[2]))
        else:
            shutil.rmtree(d)
    print(f"seed {seed}: {stats}; FAILS {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
