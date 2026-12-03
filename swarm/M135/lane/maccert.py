"""M135 copy of M122's maccert.py.  M135's changes (the lifting loop of --solver abcd only; the matrix, the rows, the
checkpoint key, the reconstruction and the exact check are M122's):
  - compiles swarm/M135/lane/dixon_abcd.c (blocked sweeps, see its header) to WORK/dixon_abcd_m135, and runs it with
    OMP_WAIT_POLICY=ACTIVE and GOMP_SPINCOUNT (ABCD_SPINCOUNT, default 10^7): the cluster wrapper exports PASSIVE;
    and, unless set, OMP_PROC_BIND=close and OMP_PLACES=cores (threads bound to cores: 1.25 s per step on CERT21D's
    LU, against 1.44-1.69 s unbound; swarm/M135/cluster/README.md, LIFTTIME);
  - the digit file holds one batch (the C program resets it): the digits are read from its start;
  - the next batch is started before the digits of the last one are processed (the C program does not wait for Python);
    with --threads 8 or more the C program gets one thread less, so that Python has a core;
  - the checkpoint keeps each batch of digits in its own file (abcd.ckpt.b<first step>_<steps>), written once, and a
    small main pickle (key, S, R, d, the list of batch files); M122's checkpoint (one pickle with "batches") is read
    and continued.  So an hourly checkpoint no longer rewrites tens of GB.

M122 copy of M120's maccert.py (swarm/M120/lane/maccert.py).  Changes, nothing else:
  - --solver abcd compiles swarm/M122/lane/dixon_abcd.c (M120's program plus the chunked probe and the LU file:
    after the LU the program writes WORK/abcd.out.lu, the packed LU, and a restart reads it instead of computing the
    LU again; same input fingerprint, same LU, same digits, so the same certificate);
  - the default system file is M120's lane/raw29.json; the LU file is deleted with the other work files at the end.

M120: an explicit cofactor certificate  DEN * T = sum_i NUM_i * m_i * F_{j_i}  over Z for a form T in a graded
piece of the weighted-homogeneous stage-15 (ii-a) ideal on a line, found by p-adic lifting and checked exactly.

Ideal: F_1..F_29 = the 29 polynomials of lane/raw29.json at a = 0, homogenised with k = kappa (weights: k, b, g: 1;
r_j, i_j, b_j, t_j1: j), restricted to the line (b, g) = s (B1, B0) (variables k, s and the 19 unknowns), each
multiplied by the least positive integer that clears its denominators.  With "univ" in place of B1:B0 the
universal ideal (variables k, b, g and the unknowns; T may then be phi(k, b, g) * r2 with integer coefficients).
Options: --zero v1,v2 sets variables to 0
(the ideal I + (v1, v2)); --extra "r2-3*k^2" adds generators (each must be weighted-homogeneous with a z-parity).

Steps (only step 4 is the proof; steps 1-3 may fail but cannot produce a wrong certificate):
  1. columns = the monomials of degree D with the z-parity of T; rows = m * F_j of degree D and that parity.
  2. mod p (FLINT, nmod_mat): pivot columns C from the leading monomials of a Groebner basis mod p (Singular) or, with
     --norank-gb, from a row reduction; R = the first rows of the matrix restricted to C that are independent mod p.
  3. the square system  y A[R, C] = e_T[C]  over Q (FLINT fmpz_mat.solve: Dixon lifting).
  4. EXACT CHECK in Python integers, on all columns:  sum_i NUM_i * row_i == DEN * e_T.
The certificate (DEN, and for each row its multiplier m_i, the index j_i and NUM_i) is written to OUT (text, hex);
`lane/certcheck.py OUT` re-checks it with the standard library only, rebuilding the F_j from raw29.json by its own
code.  If step 4 succeeds: T lies in the ideal over Q, hence on every zero of the 29 polynomials (over C) on the line
with all the non-zero variables of T non-zero ... in particular T = k^a s^c r2 gives r2 = 0 where kappa s != 0.

--solver abcd replaces steps 2-3 by lane/dixon_abcd.c: the rows whose leading monomials are multiples of the
generators' leading monomials form a triangular block (half of the pivots at degree 18), only its Schur complement
is dense; Dixon lifting in batches until the reconstructed solution passes step 4.  Memory: 8 bytes times
(rows - triangular) x (pivots - triangular); no FLINT needed (a C compiler with OpenMP).

Usage: swarm/sw run M120 swarm/M120/lane/maccert.py B1:B0 D "k^11*s^5*r2" OUT [--zero t2j1,t3j1] [--extra ..]
       [--prime P] [--threads N] [--lm FILE | --cols FILE] [--solver abcd [--work DIR] [--batch N]]
"""
import argparse
import hashlib
import os
import json
import re
import sys
import time
from fractions import Fraction
from math import lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
BITS = 5                       # bits per exponent in a packed monomial (every exponent is <= D < 32)


def weight(name):
    return 1 if name in ("k", "a", "b", "g", "s", "z") else int(name[1])


def is_odd(name):
    return name in ("a", "b", "g", "s", "z") or name[0] in "ibt"


def parse(poly, names):
    """{exponent tuple: Fraction} of a polynomial written with + - * ^ and rational coefficients."""
    idx = {n: i for i, n in enumerate(names)}
    out = {}
    for word in re.findall(r"[+-]?[^+-]+", poly.replace(" ", "")):
        c = Fraction(-1 if word[0] == "-" else 1)
        e = [0] * len(names)
        for tok in word.lstrip("+-").split("*"):
            if tok[0].isdigit():
                c *= Fraction(tok)
            else:
                n, _, pw = tok.partition("^")
                e[idx[n]] += int(pw or 1)
        e = tuple(e)
        out[e] = out.get(e, 0) + c
    return {m: c for m, c in out.items() if c}


RAW = HERE.parents[1] / "M120" / "lane" / "raw29.json"          # the exporter's output; --raw FILE replaces it (e.g. the stage-17 system)


def line_generators(which, zero=(), extra=(), newvars=()):
    """names, weights, parities, integer polynomials [{exponent tuple: int}] of the ideal on the line.
    newvars: extra variables for the extra generators; only "z" (weight 1, odd: the homogeneous Rabinowitsch
    variable of part (i), with the extra generator z*s-k^2) is known to weight() and is_odd()."""
    d = json.loads(Path(RAW).read_text())
    names0 = d["names"]
    # "aff:g=C" (or "aff:b=C"): the line g = C kappa (b = C kappa) of the projective parameter plane, i.e. the affine
    # line g = C in the (b, g)-plane at kappa = 1; it does not pass through b = g = 0.  The other parameter stays.
    aff = which.startswith("aff:")
    aff_var, aff_val = (which[4:].split("=")[0], Fraction(which[4:].split("=")[1])) if aff else (None, None)
    univ = which == "univ" or aff
    # a line: (b, g) = s (B1, B0), written "B1:B0"; for a system with a = -2 s0 (part (i)): (a, b, g) = s (A, B1, B0),
    # written "A:B1:B0".  "univ" keeps the parameters as variables (those of the file, if it has a).
    comps = [] if univ else [Fraction(x) for x in which.split(":")]
    assert univ or len(comps) == (3 if "a" in names0 else 2), "the line needs one coefficient per parameter"
    coef = dict(zip(("g", "b", "a"), reversed(comps)))
    pars = [n for n in ("a", "b", "g") if n in names0] if "a" in names0 else ["b", "g"]
    unk = [n for n in names0 if n not in ("a", "b", "g")]
    names = [n for n in unk if n != "r2" and n not in zero] + [n for n in ("r2",) if n not in zero] \
        + list(newvars) + ([v for v in pars if v != aff_var] + ["k"] if univ else ["s", "k"])
    w = [weight(n) for n in names]
    pos = {n: i for i, n in enumerate(names)}
    polys = []
    for grp in sorted(d["groups"], key=int):
        for text in d["groups"][grp]:
            f = parse(text, names0)
            top = max(sum(weight(n) * e for n, e in zip(names0, m)) for m in f)
            h = {}
            for m, c in f.items():
                e = [0] * len(names)
                dead = False
                deg = 0
                for n, x in zip(names0, m):
                    deg += weight(n) * x
                    if not x:
                        continue
                    if n == aff_var:
                        c = c * aff_val ** x
                        deg -= x                         # the variable becomes C kappa: its degree goes to kappa
                    elif n in ("a", "b", "g") and not univ:
                        c = c * coef[n] ** x
                        e[pos["s"]] += x
                    elif n in zero:
                        dead = True
                    else:
                        e[pos[n]] += x
                if dead or not c:
                    continue
                e[pos["k"]] = top - deg
                e = tuple(e)
                h[e] = h.get(e, 0) + c
            h = {m: c for m, c in h.items() if c}
            if h:
                polys.append(h)
    for text in extra:
        polys.append(parse(text, names))
    odd = [0 if aff else int(is_odd(n)) for n in names]      # g = C kappa breaks the z-parity: one piece per degree
    out = []
    for h in polys:
        den = lcm(*[c.denominator for c in h.values()])
        g = {m: int(c * den) for m, c in h.items()}
        assert len({sum(a * b for a, b in zip(w, m)) for m in g}) == 1, "a generator is not weighted-homogeneous"
        assert len({sum(a * b for a, b in zip(odd, m)) % 2 for m in g}) == 1, "a generator has no z-parity"
        out.append(g)
    return names, w, odd, out


def pack(m):
    v = 0
    for e in m:
        v = (v << BITS) | e
    return v


def unpack(v, n):
    out = []
    for _ in range(n):
        out.append(v & ((1 << BITS) - 1))
        v >>= BITS
    return tuple(reversed(out))


def monomials(w, odd, D, parity):
    """Packed monomials of weighted degree D and the given parity, in a fixed order."""
    out = []
    n = len(w)

    def rec(i, left, par, val):
        if i == n - 1:
            if left % w[i] == 0:
                e = left // w[i]
                if (par + e * odd[i]) % 2 == parity:
                    out.append((val << BITS) | e)
            return
        e = 0
        while e * w[i] <= left:
            rec(i + 1, left - e * w[i], par + e * odd[i], (val << BITS) | e)
            e += 1
    rec(0, D, 0, 0)
    return out


def rows_of(names, w, odd, gens, D, parity):
    """[(packed multiplier, generator index)] and a function giving a row as {packed monomial: int}."""
    packed = []
    for g in gens:
        m0 = next(iter(g))
        packed.append((sum(a * b for a, b in zip(w, m0)), sum(a * b for a, b in zip(odd, m0)) % 2,
                       [(pack(m), c) for m, c in g.items()]))
    rows = []
    for j, (dg, pg, _) in enumerate(packed):
        if dg <= D:
            for m in monomials(w, odd, D - dg, (parity - pg) % 2):
                rows.append((m, j))

    def row(i):
        m, j = rows[i]
        return [(m + t, c) for t, c in packed[j][2]]       # packed exponents add (no carry: all exponents < 32)
    return rows, row


def leading_monomials(which, names, w, gens, D, prime, timeout, mem):
    """Leading monomials (packed) of a truncated Groebner basis mod p of the ideal (Singular)."""
    sys.path.insert(0, str(HERE.parents[2]))
    from qslib import singular
    txt = []
    for g in gens:
        txt.append("+".join(str(c % prime) + "".join(f"*{n}^{e}" for n, e in zip(names, m) if e) for m, c in g.items()))
    script = [f"ring r = {prime}, ({','.join(names)}), wp({','.join(map(str, w))}); short = 0;",
              "ideal I = " + ",\n".join(txt) + ";", "int i;",
              f"degBound = {D}; ideal G = std(I); degBound = 0;",
              f'for (i = 1; i <= ncols(G); i++) {{ if (deg(G[i]) <= {D}) {{ print("LM " + string(leadmonom(G[i]))); }} }}']
    run = singular.run("\n".join(script), timeout=timeout, max_rss_gb=mem)
    if not run.ok:
        raise RuntimeError("Singular: " + run.reason)
    idx = {n: i for i, n in enumerate(names)}
    lms = []
    for ln in run.output.splitlines():
        if ln.startswith("LM "):
            e = [0] * len(names)
            for t in ln[3:].split("*"):
                n, _, pw = t.partition("^")
                e[idx[n]] = int(pw or 1)
            lms.append(tuple(e))
    return lms


def nonstandard(w, odd, D, parity, lms):
    """Packed monomials of degree D and the given parity divisible by one of the leading monomials."""
    out = []
    n = len(w)

    def rec(i, left, par, val, alive, hit):
        if i == n:
            if left == 0 and par % 2 == parity and (hit or alive):
                out.append(val)
            return
        e = 0
        while e * w[i] <= left:
            if hit:
                rec(i + 1, left - e * w[i], par + e * odd[i], (val << BITS) | e, alive, True)
            else:
                nxt = [l for l in alive if l[i] <= e]
                h = any(not any(l[i + 1:]) for l in nxt)
                rec(i + 1, left - e * w[i], par + e * odd[i], (val << BITS) | e, nxt, h)
            e += 1
    rec(0, D, 0, 0, lms, False)
    return out


def lead_key(m, n):
    """Sort key: ascending key = descending monomial order (wp: equal weighted degree, then reverse lexicographic)."""
    return tuple(reversed(unpack(m, n)))


def ratrec(a, N, bound):
    a %= N
    if a == 0:
        return 0, 1
    r0, r1, s0, s1 = N, a, 0, 1
    while r1 > bound:
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    if s1 == 0 or abs(s1) > bound:
        return None
    return (r1, s1) if s1 > 0 else (-r1, -s1)


def reconstruct(Y, N):
    """Common denominator and numerators of the rational vector congruent to Y modulo N, or None.
    A fraction a/d with |a|, d <= sqrt(N/2) is determined by its residue mod N; so once d = den clears y, the
    centred residue of y * den is the numerator.  ratrec is called only where the running den does not clear y.
    The products y * den mod N use python-flint (GMP) when it is there: 20 times faster than Python's integers."""
    from math import isqrt
    try:
        from flint import fmpz
        Nf = fmpz(N)

        def mulmod(y, d):
            return int(fmpz(y) * fmpz(d) % Nf)
    except Exception:
        def mulmod(y, d):
            return y * d % N
    bound = isqrt(N // 2)
    half = N // 2
    den = 1
    for y in Y:
        z = mulmod(y, den) if den != 1 else y % N
        if z > half:
            z -= N
        if abs(z) <= bound:
            continue
        q = ratrec(z, N, bound)
        if q is None:
            return None
        den *= q[1]
        if den > bound:
            return None
    nums = []
    for y in Y:
        z = mulmod(y, den)
        if z > half:
            z -= N
        if abs(z) > bound:
            return None
        nums.append(z)
    return den, nums


def solve_abcd(names, rows, row, C, cidx, Tp, P, threads, workdir, say, batch, check, ckpt_every=3600.0):
    """Rows R and integers (den, nums) with sum nums_i row_{R_i} = den e_T on the columns C (mod p^S, reconstructed);
    lane/dixon_abcd.c does the linear algebra; `check(R, den, nums)` is the exact test that ends the lifting."""
    import array
    import os
    import pickle
    import subprocess
    n = len(names)
    order = sorted(C, key=lambda m: lead_key(m, n))            # column 0 = the largest monomial
    pos = {m: i for i, m in enumerate(order)}
    r = len(order)
    piv = {}                                                   # pivot column -> row
    data = array.array("q")
    counts = []
    for i in range(len(rows)):
        ent = [(pos[m], c) for m, c in row(i) if m in pos]
        lead = min((j for j, c in ent if c % P), default=None)
        if lead is not None and lead not in piv:
            piv[lead] = i
        counts.append(len(ent))
        data.append(len(ent))
        for j, c in ent:
            if abs(c) >> 78:
                raise RuntimeError("a coefficient of 78 bits or more: dixon_abcd.c's 128-bit residual could overflow")
            data.append(j); data.append(c >> 32); data.append(c & 0xFFFFFFFF)
    pl = sorted(piv.items())
    work = Path(workdir)
    work.mkdir(parents=True, exist_ok=True)
    fin, fout = work / "abcd.in", work / "abcd.out"
    with open(fin, "wb") as fh:
        array.array("q", [len(rows), r, len(pl), P, len(Tp)]).tofile(fh)
        array.array("q", [x for m, c in Tp.items() for x in (pos[m], c)]).tofile(fh)
        array.array("q", [x for pr in pl for x in pr]).tofile(fh)
        data.tofile(fh)
    del data
    say(f"abcd: {len(rows)} rows, {r} columns, {len(pl)} triangular pivot rows, dense part {r - len(pl)}")
    exe = work / "dixon_abcd_m135"
    src = HERE / "dixon_abcd.c"
    cmd = ["cc", "-O3", "-march=native", "-fopenmp", str(src), "-o", str(exe)]
    subprocess.run(cmd, check=True)
    # checkpoint: M122's format (one pickle with all batches) is read; M135's is a main pickle with the list of batch
    # files, each batch written once.  Same key as M122 (same matrix, right-hand side and prime).
    ckpt = work / "abcd.ckpt"
    key = hashlib.sha256(repr((len(rows), r, len(pl), P, sorted(Tp.items()), counts[:1000], sum(counts))).encode()).hexdigest()
    state = None
    bfiles = []                                                # [(steps, file name)] of the batches already on disk
    if ckpt.exists():
        with open(ckpt, "rb") as fh:
            st = pickle.load(fh)
        if st.get("key") == key and "batches" in st:           # M122's format
            state = (st["S"], st["R"], st["batches"])
            say(f"abcd: checkpoint (M122 format) found: {st['S']} lifting steps done; the lifting continues from there")
        elif st.get("key") == key and "bfiles" in st:          # M135's format
            bl = []
            for steps, name in st["bfiles"]:
                with open(work / name, "rb") as fb:
                    stp, vb = pickle.load(fb)
                if stp != steps or len(vb) != r:
                    raise RuntimeError(f"checkpoint batch file {name} does not fit its main pickle")
                bl.append((steps, vb))
            if sum(x[0] for x in bl) != st["S"]:
                raise RuntimeError("checkpoint: the batch files do not add up to the steps done")
            bfiles = list(st["bfiles"])
            state = (st["S"], st["R"], bl)
            say(f"abcd: checkpoint (M135 format, {len(bfiles)} batch files) found: {st['S']} lifting steps done; "
                f"the lifting continues from there")
        else:
            say("abcd: a checkpoint of another system is in the work directory: ignored")
        if state is not None:
            dres = Path(str(ckpt) + ".dres")
            dres.write_bytes(st["d"])
        del st
    extra_args = ["resume", str(Path(str(ckpt) + ".dres"))] if state is not None else []
    env = dict(os.environ)
    env["OMP_WAIT_POLICY"] = "ACTIVE"                          # M135: the barriers of the sweeps spin (PASSIVE: futex)
    env["GOMP_SPINCOUNT"] = os.environ.get("ABCD_SPINCOUNT", "10000000")
    env.setdefault("OMP_PROC_BIND", "close")                   # LIFTTIME: 1.25 s per step bound, 1.44-1.69 unbound
    env.setdefault("OMP_PLACES", "cores")
    # M135: one core is left to Python, which works on the digits of a batch while the C program runs the next one
    # (its 32 threads meet at a barrier every block: one thread slowed by Python would slow them all)
    cthreads = threads - 1 if threads >= 8 else threads
    proc = subprocess.Popen([str(exe), str(fin), str(fout), str(cthreads)] + extra_args, stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, text=True, env=env)

    def wait_for(word):
        while True:
            ln = proc.stdout.readline()
            if not ln:
                raise RuntimeError("dixon_abcd ended early")
            say("  " + ln.strip())
            if ln.startswith("FAIL"):
                raise RuntimeError(ln.strip())
            if ln.startswith(word):
                return ln
    wait_for("READY")
    # The partial solution is kept as one list of r integers per batch of lifting steps (each < P^steps); the big
    # integers y_k = sum_b batch_b[k] * P^(steps before b) are put together only when they are needed (a sample of
    # 40 entries at every attempt, all of them once the sample reconstructs), pairwise and with python-flint.
    S, R = 0, None
    batches = []                                               # [(steps, [r integers])]
    base = 0                                                   # lifting steps done before this run of the C program
    if state is not None:
        base, R0, batches = state
        S = base
    try:
        from flint import fmpz as _big
    except Exception:
        _big = int

    def assemble(idx):
        cur = [[_big(b[1][k]) for k in idx] for b in batches]
        lens = [b[0] for b in batches]
        while len(cur) > 1:
            nxt, nl = [], []
            for i in range(0, len(cur), 2):
                if i + 1 < len(cur):
                    sh = _big(P) ** lens[i]
                    nxt.append([lo + hi * sh for lo, hi in zip(cur[i], cur[i + 1])])
                    nl.append(lens[i] + lens[i + 1])
                else:
                    nxt.append(cur[i]); nl.append(lens[i])
            cur, lens = nxt, nl
        return [int(x) for x in cur[0]]

    def write_ckpt(dbytes):
        for k in range(len(bfiles), len(batches)):             # the batches not yet on disk, each written once
            first = sum(x[0] for x in batches[:k])
            name = f"abcd.ckpt.b{first}_{batches[k][0]}"
            tmpb = work / (name + ".tmp")
            with open(tmpb, "wb") as fh:
                pickle.dump((batches[k][0], batches[k][1]), fh, protocol=pickle.HIGHEST_PROTOCOL)
                fh.flush(); os.fsync(fh.fileno())
            os.replace(tmpb, work / name)
            bfiles.append((batches[k][0], name))
        tmp = ckpt.with_suffix(".tmp")
        with open(tmp, "wb") as fh:
            pickle.dump({"key": key, "S": S, "R": R, "bfiles": bfiles, "d": dbytes}, fh, protocol=pickle.HIGHEST_PROTOCOL)
            fh.flush(); os.fsync(fh.fileno())
        os.replace(tmp, ckpt)

    last_ckpt = time.time()
    done = False
    running = False
    try:
        proc.stdin.write(f"{batch}\n"); proc.stdin.flush(); running = True
        while True:
            ln = wait_for("BATCH")
            running = False
            total = base + int(ln.split("total=")[1].split()[0])
            with open(fout, "rb") as fh:                       # the digit file holds this batch only (M135)
                head = array.array("q"); head.fromfile(fh, 2)
                Rf = array.array("q"); Rf.fromfile(fh, r)
                if R is None:
                    R = list(Rf)
                    if state is not None and R != R0:
                        raise RuntimeError("the checkpoint belongs to another row selection; remove it and start again")
                dig = array.array("I"); dig.fromfile(fh, r * (total - S))
            dbytes = Path(str(fout) + ".d").read_bytes()       # the residual after `total` steps
            early = total < S + batch                         # the program stopped by itself (zero residual)
            if not early:                                     # M135: the next batch runs while Python works
                proc.stdin.write(f"{batch}\n"); proc.stdin.flush(); running = True
            G = 16
            vb, shift = [0] * r, 1
            for s0 in range(0, total - S, G):
                blocks = [dig[(s0 + j) * r:(s0 + j + 1) * r] for j in range(min(G, total - S - s0))]
                for k in range(r):
                    v = 0
                    for blk in reversed(blocks):
                        v = v * P + blk[k]
                    if v:
                        vb[k] += v * shift
                shift *= P ** len(blocks)
            if total > S:
                batches.append((total - S, vb))
            del dig, vb
            S = total
            pw = P ** S
            step = max(1, r // 40)                            # a cheap test on a sample before the full pass
            rec = None
            if reconstruct(assemble(range(0, r, step)), pw):
                rec = reconstruct(assemble(range(r)), pw)
            say(f"abcd: {S} lifting steps, reconstruction {'found' if rec else 'not yet'}")
            if rec and check(R, rec[0], rec[1]):
                done = True
                return R, rec[0], rec[1]
            if early:
                raise RuntimeError("zero residual but no certificate")
            if time.time() - last_ckpt >= ckpt_every:        # checkpoint: the partial solution and the residual
                write_ckpt(dbytes)
                last_ckpt = time.time()
                say(f"abcd: checkpoint after {S} steps written to {ckpt} ({len(bfiles)} batch files)")
                die = os.environ.get("ABCD_TEST_DIE_AFTER_CKPT")   # tests: a hard kill right after a checkpoint
                if die and S >= int(die):
                    proc.kill()
                    os._exit(9)
    finally:
        if done and running:
            proc.kill()                                        # a batch started after the last one is not needed
        else:
            try:
                proc.stdin.write("0\n"); proc.stdin.flush()
            except Exception:
                pass
        proc.wait()
        if done:
            keep_in = os.environ.get("ABCD_KEEP_INPUT")       # tests: keep the input file
            for f in [fout, Path(str(fout) + ".d"), Path(str(ckpt) + ".dres"), ckpt] + [work / nm for _, nm in bfiles] \
                    + ([] if keep_in else [fin]):
                if f.exists():
                    f.unlink()
            # M135: the LU file is NOT deleted here (it is the only copy of days of work); the caller removes it
        else:
            for f in (fin, fout, Path(str(fout) + ".d"), Path(str(ckpt) + ".dres")):
                if f.exists():
                    f.unlink()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("which"); ap.add_argument("D", type=int); ap.add_argument("target"); ap.add_argument("out")
    ap.add_argument("--zero", default=""); ap.add_argument("--extra", default="")
    ap.add_argument("--newvars", default="", help="extra variables used by --extra (z: weight 1, odd)")
    ap.add_argument("--raw", default=None, help="another system in the format of raw29.json (default lane/raw29.json)")
    ap.add_argument("--prime", type=int, default=2147483629)
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--solver", default="flint", choices=("flint", "abcd"),
                    help="flint: rref + fmpz_mat.solve; abcd: lane/dixon_abcd.c (triangular block out, lean memory)")
    ap.add_argument("--work", default=None, help="directory for the files of --solver abcd (default: beside OUT)")
    ap.add_argument("--batch", type=int, default=300, help="lifting steps between reconstruction attempts (abcd)")
    ap.add_argument("--ckpt-every", type=float, default=3600.0, help="seconds between checkpoints of the lifting (abcd): "
                    "the file abcd.ckpt in the work directory; the same command run again continues from it")
    ap.add_argument("--lm", default=None, help="file of leading monomials (exponent tuples in this script's variable order); "
                    "read if it exists, else written (it belongs to the ideal, the degree and the prime)")
    ap.add_argument("--lm-only", action="store_true", help="stop after the leading monomials")
    ap.add_argument("--cols", default=None, help="file of pivot columns written by lane/luprobe.py --cols (same ideal, "
                    "degree, parity and prime): used in place of the leading monomials, no Groebner basis is computed")
    ap.add_argument("--timeout", type=float, default=3300); ap.add_argument("--mem", type=float, default=2.5)
    args = ap.parse_args()
    import flint
    try:
        flint.ctx.threads = args.threads
    except Exception as err:          # older python-flint: one thread
        print('threads not set:', err, flush=True)
    t0 = time.time()

    def say(msg):
        print(f"[{time.time() - t0:7.0f} s] {msg}", flush=True)

    global RAW
    if args.raw:
        RAW = Path(args.raw)
    zero = tuple(v for v in args.zero.split(",") if v)
    extra = tuple(v for v in args.extra.split(",") if v)
    names, w, odd, gens = line_generators(args.which, zero, extra, tuple(v for v in args.newvars.split(",") if v))
    D, P = args.D, args.prime
    T = parse(args.target, names)
    assert T and all(c.denominator == 1 for c in T.values()), "the target must be a polynomial with integer coefficients"
    assert {sum(a * b for a, b in zip(w, m)) for m in T} == {D}, "the target is not homogeneous of degree D"
    pars = {sum(a * b for a, b in zip(odd, m)) % 2 for m in T}
    assert len(pars) == 1, "the target has no z-parity"
    parity = pars.pop()
    Tp = {pack(m): int(c) for m, c in T.items()}          # the target as a vector: packed monomial -> integer
    cols = monomials(w, odd, D, parity)
    rows, row = rows_of(names, w, odd, gens, D, parity)
    say(f"line {args.which}, zero {zero}, extra {extra}: {len(names)} variables, {len(gens)} generators, degree {D}, "
        f"parity {parity}: {len(cols)} columns, {len(rows)} rows; max |coefficient| "
        f"{max(abs(c) for g in gens for c in g.values()).bit_length()} bits")
    # pivot columns
    if args.cols:
        lms = []
        C = [pack(tuple(map(int, ln.split(",")))) for ln in Path(args.cols).read_text().split()]
        allc = set(cols)
        if not C or len(C[0:1]) and any(len(ln.split(",")) != len(names) for ln in Path(args.cols).read_text().split()[:5]) \
                or any(m not in allc for m in C):
            say("RESULT: the file of pivot columns does not belong to this ring, degree or parity; no certificate")
            sys.exit(3)
    elif args.lm and Path(args.lm).exists():
        lms = [tuple(map(int, ln.split(","))) for ln in Path(args.lm).read_text().split()]
    else:
        lms = leading_monomials(args.which, names, w, gens, D, P, args.timeout, args.mem)
        if args.lm:
            Path(args.lm).write_text("\n".join(",".join(map(str, e)) for e in lms) + "\n")
            say(f"leading monomials written to {args.lm}")
    if any(len(e) != len(names) for e in lms):
        say("RESULT: the leading-monomial file does not belong to this ring (wrong number of variables); no certificate")
        sys.exit(3)
    if args.lm_only:
        return
    if not args.cols:
        C = nonstandard(w, odd, D, parity, lms)
    cidx = {m: i for i, m in enumerate(C)}
    say(f"{len(lms)} leading monomials mod {P}; dim of the graded piece mod p = {len(C)} (pivot columns"
        f"{' from ' + args.cols if args.cols else ''})")
    if any(m not in cidx for m in Tp):
        say("RESULT: the target has a standard monomial mod p: it is not in the ideal mod p; no certificate")
        sys.exit(3)
    r = len(C)

    def exact_check(R, den, nums):
        """sum_i nums_i row_{R_i} == den e_T on ALL columns, in Python integers."""
        acc = {}
        for a, i in enumerate(R):
            x = nums[a]
            if x:
                for m, c in row(i):
                    acc[m] = acc.get(m, 0) + x * c
        return den != 0 and {m: v for m, v in acc.items() if v} == {m: den * c for m, c in Tp.items()}

    if args.solver == "abcd":
        R, den, nums = solve_abcd(names, rows, row, C, cidx, Tp, P, args.threads, args.work or (args.out + ".work"), say,
                                  args.batch, exact_check, args.ckpt_every)
        ok = True                                  # solve_abcd returns only after exact_check has passed
    else:
        # independent rows: row reduction of the transpose of A[:, C] mod p
        M = flint.nmod_mat(r, len(rows), P)
        for i in range(len(rows)):
            for m, c in row(i):
                j = cidx.get(m)
                if j is not None:
                    M[j, i] = c % P
        say("matrix mod p filled")
        E, rank = M.rref()
        del M
        say(f"rank mod p of the rows on the pivot columns: {rank}")
        if rank != r:
            say("RESULT: the rows do not have the rank of the graded piece mod p (wrong leading monomials?); no certificate")
            sys.exit(3)
        R, j = [], 0
        for i in range(r):
            while int(E[i, j]) == 0:
                j += 1
            R.append(j)
            j += 1
        del E
        # the square system over Q
        A = flint.fmpz_mat(r, r)
        for a, i in enumerate(R):
            for m, c in row(i):
                j = cidx.get(m)
                if j is not None:
                    A[j, a] = c                      # transposed: columns of A are the chosen rows
        b = flint.fmpz_mat(r, 1)
        for m, c in Tp.items():
            b[cidx[m], 0] = c
        say(f"square system {r} x {r} built; solving over Q (Dixon)")
        y = A.solve(b)
        del A
        say("solved")
        nums, den = [], 1
        ys = [y[a, 0] for a in range(r)]
        for q in ys:
            den = lcm(den, int(q.q))
        for q in ys:
            nums.append(int(q.p) * (den // int(q.q)))
        del y, ys
        ok = exact_check(R, den, nums)
    say(f"denominator {den.bit_length()} bits, largest numerator {max(abs(x) for x in nums).bit_length()} bits, "
        f"{sum(1 for x in nums if x)} non-zero cofactor coefficients")
    say(f"exact check on all {len(cols)} columns: {'PASSED' if ok else 'FAILED'}")
    if not ok:
        say("RESULT: no certificate (the exact check failed)")
        sys.exit(3)
    h = hashlib.sha256()
    with open(args.out, "w") as fh:
        def put(s):
            fh.write(s)
            h.update(s.encode())
        put(json.dumps({"line": args.which, "zero": zero, "extra": extra, "degree": D, "target": args.target,
                        "names": names, "raw": Path(RAW).name, "raw29_sha256": hashlib.sha256(Path(RAW).read_bytes()).hexdigest(),
                        "format": "DEN hex; then per line: generator index, multiplier exponents, NUM hex"}) + "\n")
        put(f"{den:x}\n")
        for a, i in enumerate(R):
            if nums[a]:
                m, j = rows[i]
                put(f"{j} {','.join(map(str, unpack(m, len(names))))} {nums[a]:x}\n")
    say(f"RESULT: CERTIFICATE VERIFIED: {args.target} lies in the ideal over Q (degree {D}); written to {args.out}, "
        f"sha256 {h.hexdigest()}")


if __name__ == "__main__":
    main()
