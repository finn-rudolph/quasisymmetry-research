"""Referee of M135: an independent check of M135's dixon_abcd.c lifting (blocked sweeps, parallel reduction, residual
update by columns) against python-flint, on random systems in the program's input format.

For each random system (a triangular block of pivot rows whose levels are wide enough for the parallel groups of
`preduce`, other rows random with coefficients up to 70 bits) and each variant (threads, ABCD_SWEEP_B, ABCD_PREDUCE,
OMP_WAIT_POLICY, ABCD_OLDSWEEP), the program runs STEPS lifting steps (in two batches, then once more from its own
saved residual), and every digit vector is compared with
    x_s = d_s * A[R, :]^{-1} mod p   (python-flint nmod_mat, inverse computed once),
    d_{s+1} = (d_s - x_s A[R, :]) / p   (Python integers, exact; the division is asserted exact),
starting from d_0 = e_t.  R is the program's own row order (read from its output); A[R, :] is checked to be regular
mod p by flint independently.  Prints one line per run and a summary; exit 0 iff every digit and residual agrees.

Usage: indep_lift.py C_SOURCE SCRATCH_DIR [--mutant]   (with --mutant: expects the program to FAIL at step 0)
"""
import array
import os
import random
import subprocess
import sys
from pathlib import Path

import flint

P = 2147483647
src, sc = Path(sys.argv[1]), Path(sys.argv[2])
mutant = "--mutant" in sys.argv
sc.mkdir(parents=True, exist_ok=True)
exe = sc / ("dixon_mut" if mutant else "dixon_m135")
subprocess.run(["cc", "-O3", "-march=native", "-fopenmp", str(src), "-o", str(exe)], check=True,
               stderr=subprocess.DEVNULL)


def make_system(seed, r, r1, nrest, rowlen, bits, nt):
    """Rows as lists of (col, val); pivot list [(col, row)] ascending; rhs [(col, val)]."""
    rnd = random.Random(seed)
    pc = sorted(rnd.sample(range(r), r1))
    rows = []
    piv = []
    for k, c in enumerate(pc):
        ent = {c: rnd.choice([-1, 1]) * rnd.randrange(1, 1 << 20)}
        while ent[c] % P == 0:
            ent[c] += 1
        # off-pivot entries right of the pivot column; a few of them on later pivot columns (dependencies)
        for _ in range(rnd.randrange(1, 5)):
            j = rnd.randrange(c + 1, r) if c + 1 < r else None
            if j is not None:
                ent[j] = rnd.choice([-1, 1]) * rnd.randrange(1, 1 << bits)
        # occasionally an entry divisible by p left of nothing (keep triangular mod p): none
        rows.append(sorted(ent.items()))
        piv.append((c, len(rows) - 1))
    pset = set(pc)
    npc = [c for c in range(r) if c not in pset]
    for idx in range(nrest):
        ent = {npc[idx % len(npc)]: rnd.choice([-1, 1]) * rnd.randrange(1, 1 << bits)}   # every dense column is hit
        for _ in range(rowlen):
            j = rnd.randrange(r)
            ent[j] = rnd.choice([-1, 1]) * rnd.randrange(1, 1 << bits)
        rows.append(sorted(ent.items()))
    # shuffle the row order (pivot rows anywhere), keeping the pivot list consistent
    perm = list(range(len(rows)))
    rnd.shuffle(perm)
    inv = {old: new for new, old in enumerate(perm)}
    rows = [rows[old] for old in perm]
    piv = [(c, inv[i]) for c, i in piv]
    rhs = sorted({rnd.randrange(r): rnd.choice([-3, -1, 1, 2, 5]) for _ in range(nt)}.items())
    return rows, piv, rhs


def write_input(path, r, rows, piv, rhs):
    a = array.array("q", [len(rows), r, len(piv), P, len(rhs)])
    for c, v in rhs:
        a.extend([c, v])
    for c, i in piv:
        a.extend([c, i])
    for ent in rows:
        a.append(len(ent))
        for c, v in ent:
            a.extend([c, v >> 32, v & 0xFFFFFFFF])
    with open(path, "wb") as fh:
        a.tofile(fh)


def read_out(path, r, steps):
    with open(path, "rb") as fh:
        head = array.array("q"); head.fromfile(fh, 2)
        R = array.array("q"); R.fromfile(fh, r)
        dig = array.array("I"); dig.fromfile(fh, r * steps)
        rest = fh.read()
    assert head[0] == r and head[1] == P and not rest, "unexpected digit file size"
    return list(R), [dig[s * r:(s + 1) * r] for s in range(steps)]


def read_res(path, r):
    b = Path(path).read_bytes()
    assert len(b) == 16 * r
    return [int.from_bytes(b[16 * k:16 * k + 16], "little", signed=True) for k in range(r)]


def reference(r, rows, rhs, R, steps):
    """Digits and residuals by flint (the inverse of A[R, :] mod p) and Python integers."""
    A = flint.nmod_mat(r, r, P)
    for a, i in enumerate(R):
        for c, v in rows[i]:
            A[a, c] = v % P
    assert A.rank() == r, "A[R, :] is singular mod p"
    Ainv = A.inv()
    d = [0] * r
    for c, v in rhs:
        d[c] += v
    digs, ress = [], []
    for s in range(steps):
        dv = flint.nmod_mat(1, r, [x % P for x in d], P)
        x = dv * Ainv
        xs = [int(x[0, k]) for k in range(r)]
        xa = [0] * r
        for a, i in enumerate(R):
            if xs[a]:
                for c, v in rows[i]:
                    xa[c] += xs[a] * v
        nd = []
        for c in range(r):
            q, m = divmod(d[c] - xa[c], P)
            assert m == 0, "reference: inexact division"
            nd.append(q)
        d = nd
        digs.append(xs)
        ress.append(list(d))
    return digs, ress


systems = [  # seed, r, r1, nrest, row length, coefficient bits, rhs entries
    (1, 3000, 1300, 2300, 12, 70, 3),
    (2, 2600, 600, 2600, 9, 40, 1),
    (3, 900, 860, 200, 8, 60, 2),        # r2 = 40: fewer dense columns than some thread counts x blocks
]
variants = [  # name, env
    ("t1_b512", {"OMP_NUM_THREADS": "1"}),
    ("t2_b3", {"OMP_NUM_THREADS": "2", "ABCD_SWEEP_B": "3"}),
    ("t3_b512", {"OMP_NUM_THREADS": "3"}),
    ("t4_b1", {"OMP_NUM_THREADS": "4", "ABCD_SWEEP_B": "1"}),
    ("t4_b100", {"OMP_NUM_THREADS": "4", "ABCD_SWEEP_B": "100"}),
    ("t4_b5000", {"OMP_NUM_THREADS": "4", "ABCD_SWEEP_B": "5000"}),
    ("t4_seqred", {"OMP_NUM_THREADS": "4", "ABCD_PREDUCE": "0"}),
    ("t4_old", {"OMP_NUM_THREADS": "4", "ABCD_OLDSWEEP": "1"}),
    ("t7_b64_passive", {"OMP_NUM_THREADS": "7", "ABCD_SWEEP_B": "64", "OMP_WAIT_POLICY": "PASSIVE"}),
    ("t31_b512_passive", {"OMP_NUM_THREADS": "31", "OMP_WAIT_POLICY": "PASSIVE"}),
    ("t4_bound", {"OMP_NUM_THREADS": "4", "OMP_PROC_BIND": "close", "OMP_PLACES": "cores", "GOMP_SPINCOUNT": "100000"}),
]
if mutant:
    variants = [("t4_b100", {"OMP_NUM_THREADS": "4", "ABCD_SWEEP_B": "100"}),
                ("t3_b512", {"OMP_NUM_THREADS": "3"})]
STEPS1, STEPS2, STEPS3 = 12, 9, 7
bad = 0
for (seed, r, r1, nrest, rowlen, bits, nt) in systems:
    rows, piv, rhs = make_system(seed, r, r1, nrest, rowlen, bits, nt)
    fin = sc / f"sys{seed}.in"
    write_input(fin, r, rows, piv, rhs)
    ref = None
    for name, extra in variants:
        th = extra.get("OMP_NUM_THREADS", "4")
        env = dict(os.environ, ABCD_NO_LUFILE="1", OMP_WAIT_POLICY="ACTIVE", GOMP_SPINCOUNT="100000")
        env.update(extra)
        out = sc / f"sys{seed}_{name}.out"
        p1 = subprocess.run([str(exe), str(fin), str(out), th], input=f"{STEPS1}\n{STEPS2}\n0\n", text=True,
                            capture_output=True, env=env)
        log = p1.stdout
        if mutant:
            failed = "FAIL the solve mod p is wrong at step 0" in log and p1.returncode == 3
            verdict = "caught at step 0 (FAIL the solve mod p is wrong)"
            if not failed:                  # not caught: are its digits wrong (a miss) or right (the mutant is inert here)?
                R, dig2 = read_out(out, r, STEPS2)
                rd, _ = reference(r, rows, rhs, R, STEPS1 + STEPS2)
                right = all(list(dig2[s]) == rd[STEPS1 + s] for s in range(STEPS2))
                verdict = ("not caught, but its digits are the correct ones: the mutated code is inert on this system"
                           if right else "WRONG DIGITS NOT CAUGHT")
                failed = right
            print(f"MUTANT system {seed} {name}: status {p1.returncode}, {verdict}", flush=True)
            bad += not failed
            continue
        if p1.returncode != 0:
            print(f"system {seed} {name}: status {p1.returncode}\n{log[-500:]}{p1.stderr[-500:]}")
            bad += 1
            continue
        # the digit file holds the last batch only (M135); the residual after STEPS1 + STEPS2 steps is in OUT.d
        R, dig2 = read_out(out, r, STEPS2)
        res2 = read_res(str(out) + ".d", r)
        # resume from the saved residual: STEPS3 more steps
        out3 = sc / f"sys{seed}_{name}_res.out"
        dsave = sc / f"sys{seed}_{name}.dsave"
        dsave.write_bytes(Path(str(out) + ".d").read_bytes())
        p3 = subprocess.run([str(exe), str(fin), str(out3), th, "resume", str(dsave)], input=f"{STEPS3}\n0\n",
                            text=True, capture_output=True, env=env)
        if p3.returncode != 0:
            print(f"system {seed} {name}: resume status {p3.returncode}")
            bad += 1
            continue
        R3, dig3 = read_out(out3, r, STEPS3)
        res3 = read_res(str(out3) + ".d", r)
        if ref is None:
            ref = reference(r, rows, rhs, R, STEPS1 + STEPS2 + STEPS3)
            pre = [ln for ln in log.splitlines() if ln.startswith(("READ", "PREDUCE"))]
            print(f"system {seed}: {' | '.join(pre)}", flush=True)
        rd, rr = ref
        ok_R = R == R3
        ok2 = all(list(dig2[s]) == rd[STEPS1 + s] for s in range(STEPS2))
        ok_res2 = res2 == rr[STEPS1 + STEPS2 - 1]
        ok3 = all(list(dig3[s]) == rd[STEPS1 + STEPS2 + s] for s in range(STEPS3))
        ok_res3 = res3 == rr[-1]
        tline = [ln for ln in log.splitlines() if ln.startswith("TIMES")][-1:]
        allok = ok_R and ok2 and ok_res2 and ok3 and ok_res3
        bad += not allok
        print(f"system {seed} {name}: digits of steps {STEPS1 + 1}-{STEPS1 + STEPS2} {'=' if ok2 else '!='} flint, "
              f"residual {'=' if ok_res2 else '!='}, resumed steps {STEPS1 + STEPS2 + 1}-{STEPS1 + STEPS2 + STEPS3} "
              f"{'=' if ok3 else '!='} flint, residual {'=' if ok_res3 else '!='}, same R {ok_R}  "
              f"[{tline[0].split(';')[1].strip() if tline else ''}]", flush=True)
print(f"SUMMARY: {'ALL AGREE' if not bad and not mutant else ('MUTANT CAUGHT EVERYWHERE' if mutant and not bad else f'{bad} BAD')}")
sys.exit(1 if bad else 0)
