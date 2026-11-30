"""M123: exact Nullstellensatz certificates  DEN = sum_i NUM_i * m_i * F_{j_i}  over Z for an affine polynomial system
(M119's residual numerators on a family of the weighted parameter space, lane/param_system.py), by a Macaulay matrix
in ALL variables (jets and family parameters), M120's lane/dixon_abcd.c (mod-p probe; p-adic lifting) and an exact
check. Steps 1-3 may fail but cannot produce a wrong certificate; step 4 is the proof.

  1. rows m * F_j with wdeg(m) + wdeg(F_j) <= D (F_j = the generator times the least positive integer clearing its
     denominators); columns = all monomials of weighted degree <= D, in descending weighted degrevlex order, the
     constant monomial last. The rows whose leading monomials are distinct form a triangular block.
  2. probe (mod p, dixon_abcd.c probe mode, column skipping): the rank, the pivot columns, and whether the constant
     monomial lies in the row span mod p.
  3. (--solve) the square system  y A[R, C] = e_1[C]  on the pivot columns C, by Dixon lifting (dixon_abcd.c), the
     rational solution by reconstruction.
  4. EXACT CHECK in integers (python-flint fmpz_mpoly), on all monomials: sum_i NUM_i * m_i * F_{j_i} == DEN * T,
     T = 1, or with --tvar t --tmax K the lowest t^k (k <= K) that the probe finds in the row span, or with
     --target-poly a given polynomial in t (cleared to integers), e.g. a product of guard factors. The probe also
     prints the lowest-degree d(t) in the row span (targets t^0..t^K) and its factors mod p.
     The certificate file (text): header, the generators F_j (their sha256), then one line per used row:
     'j  exponents of m  NUM' ; DEN on its own line. lane/certcheck.py re-checks it independently.

usage: swarm/sw run M123 swarm/M123/lane/affcert.py RESIDUALS PARAMS H G S EPS D OUT [--weights w1,..]
          [--guards G1,..] [--prime P] [--threads N] [--solve] [--batch N] [--s32]
  PARAMS, H, G, S, EPS as in lane/param_system.py; --guards adds the rows u_k * G_k - 1 (variables u_k, weight 1).
  Default weights: 1 for every variable. Exit status 3 when there is no answer (probe failed, no certificate).
"""
import argparse
import array
import hashlib
import subprocess
import sys
import time
from fractions import Fraction
from math import lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from param_system import build, parse_poly  # noqa: E402

M120 = HERE.parent.parent / 'M120' / 'lane'
T0 = time.time()
sys.set_int_max_str_digits(0)


def say(msg):
    print(f'[{time.time() - T0:7.0f} s] {msg}', flush=True)


def monomials_upto(weights, D):
    out = []
    n = len(weights)

    def rec(i, budget, cur):
        if i == n:
            out.append(tuple(cur)); return
        for k in range(budget // weights[i] + 1):
            cur.append(k); rec(i + 1, budget - k * weights[i], cur); cur.pop()
    rec(0, D, [])
    return out


def system(args):
    """integer generators as lists of (exponent tuple, int), the variable names, and the generators' text."""
    params = args.params.split(',')
    ctx, ps = build(args.residuals, params, args.h, args.g, args.s, args.eps)
    names = list(ctx.names())
    divided = []
    if args.divide_guards:                                         # F_j / (guard)^k: the same zeros off the guards
        gl = [parse_poly(ctx, x) for x in args.divide_guards.split(',') if x]
        new = []
        for f in ps:
            k = []
            for g in gl:
                e = 0
                while True:
                    q, r = divmod(f, g)
                    if r != 0:
                        break
                    f, e = q, e + 1
                k.append(e)
            new.append(f)
            divided.append(k)
        ps = new
    polys = [{tuple(m): Fraction(int(c.p), int(c.q)) for m, c in zip(f.monoms(), f.coeffs())} for f in ps]
    guards = [x for x in (args.guards or '').split(',') if x]
    if guards:
        k0 = len(names)
        names = names + [f'u{k}' for k in range(len(guards))]
        polys = [{m + (0,) * len(guards): c for m, c in f.items()} for f in polys]
        for k, gtxt in enumerate(guards):
            gp = parse_poly(ctx, gtxt)
            f = {}
            for m, c in zip(gp.monoms(), gp.coeffs()):
                e = list(m) + [0] * len(guards); e[k0 + k] = 1
                f[tuple(e)] = Fraction(int(c.p), int(c.q))
            z = (0,) * len(names)
            f[z] = f.get(z, 0) - 1
            polys.append(f)
    gens = []
    for f in polys:
        L = lcm(*(c.denominator for c in f.values()))
        gens.append(sorted(((m, int(c * L)) for m, c in f.items() if c), reverse=True))
    if divided:
        say(f'divided by the guards {args.divide_guards}: powers {divided}')
    return names, gens, divided

def column_ints(fout, r, S, idx, P):
    """y_k = sum_s digit[s][k] P^s for the columns k in idx, from the digit file of dixon (S blocks of r uint32)."""
    import numpy as np
    from flint import fmpz
    mm = np.memmap(fout, dtype=np.uint32, mode='r', offset=16 + 8 * r, shape=(S, r))
    blk = np.array(mm[:, list(idx)], dtype=np.uint64)                  # (S, n)
    del mm
    if S % 2:
        blk = np.vstack([blk, np.zeros((1, blk.shape[1]), dtype=np.uint64)])
    v = blk[0::2] + blk[1::2] * np.uint64(P)                            # base P^2, < 2^62
    cur = [[fmpz(int(x)) for x in row_] for row_ in v]                  # levels as lists of rows
    step = fmpz(P) ** 2
    while len(cur) > 1:
        nxt = []
        for a in range(0, len(cur), 2):
            if a + 1 < len(cur):
                nxt.append([lo + hi * step for lo, hi in zip(cur[a], cur[a + 1])])
            else:
                nxt.append(cur[a])
        cur = nxt
        step = step * step
    return [int(x) for x in cur[0]]


def column_ints_multi(parts, r, idx, P):
    """y_k over several digit files (segments of one lifting, in order): y = y_0 + P^S_0 (y_1 + P^S_1 (..))."""
    from flint import fmpz
    total = None
    shift = fmpz(1)
    for path, S in parts:
        ys = column_ints(path, r, S, idx, P)
        if total is None:
            total = [fmpz(y) for y in ys]
        else:
            total = [t + shift * y for t, y in zip(total, ys)]
        shift *= fmpz(P) ** S
    return [int(t) for t in total]


def save_state(work, parts, R, Tpoly, tdesc):
    import json
    st = {'parts': [[str(p_), int(S)] for p_, S in parts], 'R_sha': hashlib.sha256(repr(R).encode()).hexdigest(),
          'target': [[[int(x) for x in m], int(c)] for m, c in Tpoly.items()], 'tdesc': str(tdesc)}
    tmp = Path(work) / 'state.json.tmp'
    tmp.write_text(json.dumps(st)); tmp.replace(Path(work) / 'state.json')


def lean_finish(args, proc, wait_for, fin, fout, r, P, rows, row, gens, names, W, D, Tpoly, tdesc, divided, cols, cpos,
                prev=(), R0=None):
    """the lifting with the digits left on disk; chunked reconstruction; a column-by-column exact check.
    prev: the digit files of earlier segments (resumed runs); with --budget the run stops cleanly when the time is
    up, leaving state.json, the digits and the residual for `--resume`."""
    import math
    sys.path.insert(0, str(M120))
    import maccert
    S, R = 0, None
    S_prev = sum(S_ for _, S_ in prev)
    unfinished = False
    stop_sample = False
    try:
        while True:
            proc.stdin.write(f'{args.batch}\n'); proc.stdin.flush()
            ln = wait_for('BATCH')
            total = int(ln.split('total=')[1].split()[0])
            if R is None:
                with open(fout, 'rb') as fh:
                    hd = array.array('q'); hd.fromfile(fh, 2)
                    R = array.array('q'); R.fromfile(fh, r); R = list(R)
                if R0 is not None and R != R0:
                    raise RuntimeError('the resumed run chose other rows than the first one')
            early = total < S + args.batch
            S = total
            parts = list(prev) + [(fout, S)]
            save_state(Path(fout).parent, parts, R, Tpoly, tdesc)
            pw = P ** (S_prev + S)
            sample = list(range(0, r, max(1, r // 40)))
            ok = maccert.reconstruct(column_ints_multi(parts, r, sample, P), pw)
            say(f'lifting: {S_prev + S} steps ({(S_prev + S) * 31} bits), sample reconstruction '
                f'{"found" if ok else "not yet"}')
            if ok:
                if args.stop_at_sample:
                    stop_sample = True
                break
            if early:
                raise RuntimeError('zero residual but no reconstruction')
            if args.budget and time.time() - T0 > args.budget:
                unfinished = True
                break
    finally:
        try:
            proc.stdin.write('0\n'); proc.stdin.flush()
        except Exception:
            pass
        proc.wait()                                                     # the solver's memory is free from here on
    if unfinished:
        say(f'UNFINISHED: time budget reached after {S_prev + S} steps; continue with --resume (state.json)')
        return 4
    if stop_sample:
        say(f'SAMPLE RECONSTRUCTED after {S_prev + S} steps; finish with --finish (state.json)')
        return 5
    return lean_reconstruct(args, fin, parts, r, S_prev + S, R, P, rows, row, gens, names, W, D, Tpoly, tdesc,
                            divided, cpos)


def lean_reconstruct(args, fin, parts, r, S, R, P, rows, row, gens, names, W, D, Tpoly, tdesc, divided, cpos):
    """rational reconstruction from the digit files (parts, S steps in all), the column check, the certificate."""
    if not isinstance(parts, list):
        parts = [(parts, S)]
    import math
    sys.path.insert(0, str(M120))
    import maccert
    pw = P ** S
    # chunked reconstruction: pass 1 the common denominator, pass 2 the numerators (products mod N in GMP: fmpz)
    from flint import fmpz
    N = pw
    Nf = fmpz(N)
    bound = math.isqrt(N // 2)
    half = N // 2
    den = 1
    CH = 2000
    for c0 in range(0, r, CH):
        for y in column_ints_multi(parts, r, range(c0, min(r, c0 + CH)), P):
            z = int(fmpz(y) * den % Nf) if den != 1 else y % N
            if z > half:
                z -= N
            if abs(z) <= bound:
                continue
            q = maccert.ratrec(z, N, bound)
            if q is None:
                say('RESULT: no certificate (the full reconstruction failed; more lifting steps needed)'); return 3
            den *= q[1]
            if den > bound:
                say('RESULT: no certificate (denominator above the bound; more lifting steps needed)'); return 3
    nums = []
    denf = fmpz(den)
    for c0 in range(0, r, CH):
        for y in column_ints_multi(parts, r, range(c0, min(r, c0 + CH)), P):
            z = int(fmpz(y) * denf % Nf)
            if z > half:
                z -= N
            if abs(z) > bound:
                say('RESULT: no certificate (a numerator above the bound)'); return 3
            nums.append(z)
    for f in [fin] + [Path(p_) for p_, _ in parts] + [Path(str(p_) + '.d') for p_, _ in parts]:
        if Path(f).exists():
            Path(f).unlink()
    say(f'reconstruction after {S} steps: DEN {den.bit_length()} bits')
    # exact check on every column: sum_i NUM_i * row_{R_i} == DEN * Tpoly
    acc = {}
    used = 0
    for ri, num in zip(R, nums):
        if num:
            used += 1
            for cj, c in row(ri):
                v = acc.get(cj, 0) + num * c
                if v:
                    acc[cj] = v
                else:
                    acc.pop(cj, None)
    want = {cpos[m]: den * c for m, c in Tpoly.items()}
    ok = acc == want
    bits = max(abs(x).bit_length() for x in nums)
    say(f'EXACT CHECK (columns, Python integers): sum NUM_i m_i F_j_i == DEN * ({tdesc}): {ok}; {used} rows used; '
        f'DEN {den.bit_length()} bits, numerators up to {bits} bits')
    del acc
    if not ok:
        say('RESULT: no certificate (the exact check failed)'); return 3
    write_certificate(args, names, W, D, gens, divided, Tpoly, den, R, nums, rows)
    return 0


def write_certificate(args, names, W, D, gens, divided, Tpoly, den, R, nums, rows):
    with open(args.out, 'w') as fh:
        def put(s):
            fh.write(s + '\n')
        put(f'# M123 affcert: DEN = sum NUM * m * F_j over Z; variables {",".join(names)}; weights {W}; D {D}')
        put(f'# family: params {args.params}; h = {args.h}; g = {args.g}; s = {args.s}; eps = {args.eps}; '
            f'guards {args.guards or "none"}; divided {args.divide_guards or "none"}')
        put(f'# residuals sha256 {hashlib.sha256(open(args.residuals, "rb").read()).hexdigest()}')
        put(f'generators {len(gens)}')
        for f in gens:
            put(' '.join(f'{c}:' + ','.join(map(str, m)) for m, c in f))
        if divided:
            put('DIVIDED ' + ';'.join(','.join(map(str, k)) for k in divided))
        put('TARGET ' + ' '.join(f'{c}:' + ','.join(map(str, m)) for m, c in sorted(Tpoly.items())))
        put(f'DEN {hex(den)}')
        put(f'rows {sum(1 for x in nums if x)}')
        for ri, num in zip(R, nums):
            if num:
                j, mu = rows[ri]
                put(f'{j} {",".join(map(str, mu))} {hex(num)}')
    say(f'RESULT: CERTIFICATE VERIFIED; written to {args.out} ({Path(args.out).stat().st_size / 1e6:.1f} MB)')


def main():
    ap = argparse.ArgumentParser()
    for a in ('residuals', 'params', 'h', 'g', 's', 'eps'):
        ap.add_argument(a)
    ap.add_argument('D', type=int); ap.add_argument('out')
    ap.add_argument('--weights', default=None); ap.add_argument('--guards', default=None)
    ap.add_argument('--prime', type=int, default=2147483647); ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--solve', action='store_true'); ap.add_argument('--batch', type=int, default=200)
    ap.add_argument('--s32', action='store_true', help='32-bit dense block in the probe (ABCD_S32=1)')
    ap.add_argument('--force-wide', action='store_true', help='use lane/dixon_wide.c for the solve (tests)')
    ap.add_argument('--budget', type=float, default=0, help='--lean: stop the lifting cleanly after this many seconds '
                    '(state.json, digits and residual stay in OUT.work; continue with --resume)')
    ap.add_argument('--stop-at-sample', action='store_true', help='--lean: exit (status 5) once the sample '
                    'reconstructs, leaving the digits; the reconstruction then runs with --finish in a fresh run')
    ap.add_argument('--resume', action='store_true', help='--lean: continue an unfinished lifting (OUT.work/state.json): '
                    'the solver recomputes the LU and lifts on from the saved residual, into a new digit file')
    ap.add_argument('--finish', action='store_true', help='no probe, no lifting: reconstruct from the digit file '
                    'OUT.work/abcd.out left by an interrupted --lean run (same arguments), check, write')
    ap.add_argument('--lean', action='store_true', help='memory-lean lifting bookkeeping: digits stay on disk, the '
                    'solver stops before the full reconstruction, the exact check accumulates column by column')
    ap.add_argument('--tvar', default=None, help='targets t^0..t^K in this variable (a family parameter) instead of 1')
    ap.add_argument('--tmax', type=int, default=0, help='K for --tvar')
    ap.add_argument('--target-poly', default=None, help='with --tvar and --solve: solve for this polynomial in tvar '
                    '(e.g. a guard product) instead of the lowest monomial t^k in the row span')
    ap.add_argument('--divide-guards', default=None, help='comma-separated guard polynomials (in the parameters): divide '
                    'every generator by the largest power of each that divides it (legitimate off the guards)')
    ap.add_argument('--guard-target', default=None, help='with --tvar: comma-separated guard polynomials of degree 1 in '
                    'tvar; if the lowest-degree d(t) in the row span is, mod p, a product of their powers, the target is '
                    'that product over Q')
    args = ap.parse_args()
    names, gens, divided = system(args)
    n = len(names)
    W = tuple(int(x) for x in args.weights.split(',')) if args.weights else (1,) * n
    assert len(W) == n, (names, W)
    D, P = args.D, args.prime

    def wdeg(m):
        return sum(a * b for a, b in zip(m, W))
    gdeg = [max(wdeg(m) for m, _ in f) for f in gens]
    cols = monomials_upto(W, D)
    cols.sort(key=lambda m: (-wdeg(m), tuple(reversed(m))))       # descending weighted degrevlex; constant last
    assert cols[-1] == (0,) * n
    if args.tvar:                                                  # target columns t^K, .., t^1, 1 moved to the end
        ti = names.index(args.tvar)
        targets = [tuple(k if a == ti else 0 for a in range(n)) for k in range(args.tmax, -1, -1)]
        targets = [m for m in targets if wdeg(m) <= D]
        tset = set(targets)
        cols = [m for m in cols if m not in tset] + targets
    else:
        targets = [(0,) * n]
    NT = len(targets)
    cpos = {m: i for i, m in enumerate(cols)}
    rows = []                                                      # (generator j, multiplier m)
    for j, f in enumerate(gens):
        if gdeg[j] <= D:
            rows.extend((j, m) for m in monomials_upto(W, D - gdeg[j]))
    say(f'variables {names}, weights {W}, D = {D}: {len(rows)} rows, {len(cols)} columns; generator degrees {gdeg}')

    def row(i):
        j, mu = rows[i]
        return [(cpos[tuple(a + b for a, b in zip(m, mu))], c) for m, c in gens[j]]
    work = Path(args.out + '.work'); work.mkdir(parents=True, exist_ok=True)
    if args.finish:                                                # resume after an interrupted lean run
        import json
        stf = work / 'state.json'
        if stf.exists():                                           # the segments of a budgeted / resumed lifting
            st = json.loads(stf.read_text())
            parts = [(Path(p_), S_) for p_, S_ in st['parts']]
            Tpoly = {tuple(m): c for m, c in st['target']}
            tdesc = st['tdesc']
        else:
            parts = [(work / 'abcd.out', None)]
            Tpoly = {(0,) * n: 1}
            tdesc = '1'
        with open(parts[0][0], 'rb') as fh:
            hd = array.array('q'); hd.fromfile(fh, 2)
            r_ = hd[0]
            R = array.array('q'); R.fromfile(fh, r_); R = list(R)
        parts = [(p_, S_ if S_ is not None else (Path(p_).stat().st_size - 16 - 8 * r_) // (4 * r_)) for p_, S_ in parts]
        S = sum(S_ for _, S_ in parts)
        say(f'finish: {r_} unknowns, {S} lifting steps on disk in {len(parts)} segment(s); target {tdesc}')
        return lean_reconstruct(args, work / 'abcd.in', parts, r_, S, R, P, rows, row, gens, names, W, D, Tpoly,
                                tdesc, divided, cpos)
    if args.resume:                                                # continue an unfinished lean lifting
        import json
        st = json.loads((work / 'state.json').read_text())
        prev = [(Path(p_), S_) for p_, S_ in st['parts']]
        Tpoly = {tuple(m): c for m, c in st['target']}
        with open(prev[0][0], 'rb') as fh:
            hd = array.array('q'); hd.fromfile(fh, 2)
            r_ = hd[0]
            R0 = array.array('q'); R0.fromfile(fh, r_); R0 = list(R0)
        k = len(prev)
        fin, fout = work / 'abcd.in', work / f'abcd_{k}.out'
        exe = work / 'dixon_wide'
        subprocess.run(['cc', '-O3', '-march=native', '-fopenmp', str(HERE / 'dixon_wide.c'), '-o', str(exe)], check=True)
        senv = dict(__import__('os').environ)
        if args.s32:
            senv['ABCD_S32'] = '1'
        say(f'resume: {r_} unknowns, {sum(S_ for _, S_ in prev)} steps done in {k} segment(s); segment {k} -> {fout}')
        proc = subprocess.Popen([str(exe), str(fin), str(fout), str(args.threads), 'resume', str(prev[-1][0]) + '.d'],
                                stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, env=senv)

        def wait_for(word):
            while True:
                ln = proc.stdout.readline()
                if not ln:
                    raise RuntimeError('dixon ended early')
                if ln.startswith('FAIL'):
                    raise RuntimeError(ln.strip())
                if ln.startswith(word):
                    say('  ' + ln.strip()); return ln
        wait_for('READY')
        return lean_finish(args, proc, wait_for, fin, fout, r_, P, rows, row, gens, names, W, D, Tpoly, st['tdesc'],
                           divided, cols, cpos, prev=prev, R0=R0)
    exe = work / 'dixon_abcd'
    subprocess.run(['cc', '-O3', '-march=native', '-fopenmp', str(M120 / 'dixon_abcd.c'), '-o', str(exe)], check=True)
    # 2. probe
    piv, data = {}, array.array('q')
    for i in range(len(rows)):
        ent = row(i)
        lead = min((cj for cj, c in ent if c % P), default=None)
        if lead is not None and lead not in piv:
            piv[lead] = i
        data.append(len(ent))
        for cj, c in ent:                                          # the probe needs the residues only
            data.append(cj); data.append(0); data.append(c % P)
    pl = sorted(piv.items())
    fin, fout = work / 'probe.in', work / 'probe.out'
    with open(fin, 'wb') as fh:
        array.array('q', [len(rows), len(cols), len(pl), P, 1, 0, 1]).tofile(fh)
        array.array('q', [x for pr in pl for x in pr]).tofile(fh)
        data.tofile(fh)
    del data
    nr, nc = len(rows) - len(pl), len(cols) - len(pl)
    say(f'probe: {len(pl)} triangular pivot rows; dense block {nr} x {nc} = '
        f'{(4 if args.s32 else 8) * nr * nc / 2**30:.2f} GB')
    env = dict(__import__('os').environ)
    if args.s32:
        env['ABCD_S32'] = '1'
    proc = subprocess.run([str(exe), str(fin), str(fout), str(args.threads), 'probe', str(NT)], capture_output=True,
                          text=True, env=env)
    last = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else ''
    if proc.returncode != 0 or not last.startswith('PROBE rank'):
        say(f'RESULT: the probe failed ({last}; {proc.stderr[-300:]})'); return 3
    with open(fout, 'rb') as fh:
        head = array.array('q'); head.fromfile(fh, 4)
        rank, r1, rank2, nk = head
        pc = array.array('q'); pc.fromfile(fh, rank)
        kk = array.array('q'); kk.fromfile(fh, nk * NT)
    fin.unlink(); fout.unlink()
    # the row space meets span(targets) in: the triangular rows led in the target block + the dense echelon rows there
    c0 = len(cols) - NT
    M = []
    for lead, i in pl:
        if lead >= c0:
            v = [0] * NT
            for cj, c in row(i):
                v[cj - c0] = c % P
            M.append(v)
    M += [list(kk[i * NT:(i + 1) * NT]) for i in range(nk)]
    red, pcs = [], []
    for v in M:
        for rv, c in zip(red, pcs):
            if v[c]:
                f = v[c]; v = [(x - f * y) % P for x, y in zip(v, rv)]
        c = next((j for j, x in enumerate(v) if x), None)
        if c is None:
            continue
        inv = pow(v[c], -1, P); v = [x * inv % P for x in v]
        red = [[(x - rv[c] * y) % P for x, y in zip(rv, v)] if rv[c] else rv for rv in red]
        red.append(v); pcs.append(c)
    inside_t = [targets[c] for v, c in zip(red, pcs) if sum(1 for x in v if x) == 1]
    tname = (lambda m: f'{args.tvar}^{m[names.index(args.tvar)]}') if args.tvar else (lambda m: '1')
    say(f'RESULT probe D = {D}: rank {rank} (triangular {r1}) of {len(rows)} rows; the row space meets the span of '
        f'the {NT} targets in dimension {len(red)}; target monomials in the row span mod p: '
        f'{", ".join(tname(m) for m in inside_t) or "none"}')
    if args.tvar and red:
        import flint
        v, c = max(zip(red, pcs), key=lambda vc: vc[1])            # the lowest-degree polynomial d(t) in the span
        coeffs = [0] * (NT)
        for j, x in enumerate(v):
            coeffs[NT - 1 - j] = x                                 # targets are t^K .. t^0
        dpoly = flint.nmod_poly(coeffs, P)
        fac = dpoly.factor()[1]
        desc = []
        for f, m in sorted(fac, key=lambda fm: (fm[0].degree(), fm[1])):
            if f.degree() == 1:
                cs = f.coeffs(); desc.append(f'(t - {(-int(cs[0]) * pow(int(cs[1]), -1, P)) % P})^{m}')
            else:
                desc.append(f'[deg {f.degree()}]^{m}')
        say(f'RESULT probe D = {D}: lowest-degree d(t) in the row span: degree {dpoly.degree()}, mod p factors '
            f'{" ".join(desc) or "1"}')
    if args.tvar and red and args.guard_target and not args.target_poly:
        gl = [x for x in args.guard_target.split(',') if x]
        gctx = flint.fmpq_mpoly_ctx.get(('A', 'B', 'C', 'Y', 'Z') + tuple(args.params.split(',')), 'degrevlex')
        ti5 = 5 + args.params.split(',').index(args.tvar)
        roots = {}
        for gtxt in gl:
            gp = parse_poly(gctx, gtxt)
            c1 = c0 = 0
            for m, c in zip(gp.monoms(), gp.coeffs()):
                if sum(m) == 0:
                    c0 = c
                elif m[ti5] == 1 and sum(m) == 1:
                    c1 = c
                else:
                    raise SystemExit(f'guard {gtxt} is not linear in {args.tvar}')
            c0 = flint.fmpq(c0)
            r0 = (-int(c0.p) * pow(int(c0.q), -1, P) * pow(int(c1.p) * pow(int(c1.q), -1, P) % P, -1, P)) % P
            roots[r0] = gtxt
        mult = {}
        ok_guard = True
        for f, m in fac:
            cs = f.coeffs()
            if f.degree() != 1:
                ok_guard = False; break
            r0 = (-int(cs[0]) * pow(int(cs[1]), -1, P)) % P
            if r0 not in roots:
                ok_guard = False; break
            mult[roots[r0]] = m
        if ok_guard:
            args.target_poly = '*'.join(f'({g})^{m}' for g, m in mult.items()) or '1'
            say(f'RESULT probe D = {D}: d(t) is a guard product mod p: target {args.target_poly}')
        else:
            say(f'RESULT probe D = {D}: d(t) has a non-guard factor mod p: no guard target')
    Tpoly = None
    if args.target_poly:
        import flint
        tctx = flint.fmpq_mpoly_ctx.get(('A', 'B', 'C', 'Y', 'Z') + tuple(args.params.split(',')), 'degrevlex')
        tp = parse_poly(tctx, args.target_poly)
        L = lcm(*(int(c.q) for c in tp.coeffs()))
        Tpoly = {}
        for m, c in zip(tp.monoms(), tp.coeffs()):
            e = tuple(m) + (0,) * (n - len(m))
            Tpoly[e] = int(c * L)
        vec = [0] * NT
        for m, c in Tpoly.items():
            if m not in cpos or cpos[m] < len(cols) - NT:
                say('RESULT: the target polynomial is not supported on the target columns'); return 3
            vec[cpos[m] - (len(cols) - NT)] = c % P
        for rv, c in zip(red, pcs):
            if vec[c]:
                f = vec[c]; vec = [(x - f * y) % P for x, y in zip(vec, rv)]
        if any(vec):
            say('RESULT: the target polynomial is NOT in the row span mod p'); return 1
        say(f'the target polynomial {args.target_poly} lies in the row span mod p')
    if not ((inside_t or Tpoly) and args.solve):
        return 0 if (inside_t or Tpoly) else 1
    if Tpoly is None:
        T = min(inside_t, key=wdeg)                                # the lowest target monomial in the row span
        Tpoly = {T: 1}
    tdesc = args.target_poly or tname(next(iter(Tpoly)))
    say(f'solving for the target {tdesc}')
    # 3. Dixon lifting on the pivot columns C
    sys.path.insert(0, str(M120))
    import maccert                                                 # reconstruct()
    C = sorted(pc)
    cnew = {c: k for k, c in enumerate(C)}
    tpairs = [(cnew[cpos[m]], c) for m, c in Tpoly.items() if cpos[m] in cnew]   # e restricted to the pivot columns
    wide = (args.force_wide or args.s32 or max(abs(c).bit_length() for f in gens for m, c in f) >= 78
            or max(abs(c).bit_length() for c in Tpoly.values()) >= 62)   # --s32: dixon_wide's 32-bit LU
    if wide:                                                       # lane/dixon_wide.c: entries hi * 2^64 + lo
        exe = work / 'dixon_wide'
        subprocess.run(['cc', '-O3', '-march=native', '-fopenmp', str(HERE / 'dixon_wide.c'), '-o', str(exe)], check=True)
        say('the solver lane/dixon_wide.c (wide entries' + ('; 32-bit LU' if args.s32 else '') + ')')
    M64 = (1 << 64) - 1
    piv2, data = {}, array.array('q')
    for i in range(len(rows)):
        ent = [(cnew[cj], c) for cj, c in row(i) if cj in cnew]
        lead = min((cj for cj, c in ent if c % P), default=None)
        if lead is not None and lead not in piv2:
            piv2[lead] = i
        data.append(len(ent))
        for cj, c in ent:
            if wide:
                lo = c & M64
                data.append(cj); data.append(c >> 64); data.append(lo - (1 << 64) if lo >> 63 else lo)
            else:
                data.append(cj); data.append(c >> 32); data.append(c & 0xFFFFFFFF)
    pl2 = sorted(piv2.items())
    r = len(C)
    fin, fout = work / 'abcd.in', work / 'abcd.out'
    with open(fin, 'wb') as fh:
        if wide:                                                   # dixon_wide.c: right-hand side triples (col, hi, lo)
            hdr = [len(rows), r, len(pl2), P, len(tpairs)]
            for cj, c in tpairs:
                lo = c & M64
                hdr += [cj, c >> 64, lo - (1 << 64) if lo >> 63 else lo]
            array.array('q', hdr).tofile(fh)
        else:
            array.array('q', [len(rows), r, len(pl2), P, len(tpairs)] + [x for pr in tpairs for x in pr]).tofile(fh)
        array.array('q', [x for pr in pl2 for x in pr]).tofile(fh)
        data.tofile(fh)
    del data
    say(f'solve: {r} pivot columns, {len(pl2)} triangular pivot rows, dense part {r - len(pl2)}')
    senv = dict(__import__('os').environ)
    if args.s32:
        senv['ABCD_S32'] = '1'
    proc = subprocess.Popen([str(exe), str(fin), str(fout), str(args.threads)], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, text=True, env=senv)

    def wait_for(word):
        while True:
            ln = proc.stdout.readline()
            if not ln:
                raise RuntimeError('dixon_abcd ended early')
            if ln.startswith('FAIL'):
                raise RuntimeError(ln.strip())
            if ln.startswith(word):
                say('  ' + ln.strip()); return ln
    wait_for('READY')
    if args.lean:
        return lean_finish(args, proc, wait_for, fin, fout, r, P, rows, row, gens, names, W, D, Tpoly, tdesc, divided,
                           cols, cpos)
    # digits are kept per batch (one integer per entry and batch, M120's maccert scheme); the big integers are put
    # together by a balanced tree only for a sample at each attempt, and in full once the sample reconstructs
    S, R, pw = 0, None, 1
    batches = []
    result = None

    def assemble(idx):
        from flint import fmpz
        cur = [[fmpz(b[1][k]) for k in idx] for b in batches]
        lens = [b[0] for b in batches]
        while len(cur) > 1:
            nxt, nl = [], []
            for a in range(0, len(cur), 2):
                if a + 1 < len(cur):
                    sh = fmpz(P) ** lens[a]
                    nxt.append([lo + hi * sh for lo, hi in zip(cur[a], cur[a + 1])]); nl.append(lens[a] + lens[a + 1])
                else:
                    nxt.append(cur[a]); nl.append(lens[a])
            cur, lens = nxt, nl
        return [int(x) for x in cur[0]]
    try:
        while True:
            proc.stdin.write(f'{args.batch}\n'); proc.stdin.flush()
            ln = wait_for('BATCH')
            total = int(ln.split('total=')[1].split()[0])
            with open(fout, 'rb') as fh:
                hd = array.array('q'); hd.fromfile(fh, 2)
                if R is None:
                    R = array.array('q'); R.fromfile(fh, r); R = list(R)
                fh.seek(16 + 8 * r + 4 * r * S)
                dig = array.array('I'); dig.fromfile(fh, r * (total - S))
            nst = total - S
            vb = [0] * r
            for k in range(r):
                v = 0
                for st in range(nst - 1, -1, -1):
                    v = v * P + dig[st * r + k]
                vb[k] = v
            if nst:
                batches.append((nst, vb))
            early = total < S + args.batch
            S = total
            pw = P ** S
            step = max(1, r // 40)
            rec = None
            if maccert.reconstruct(assemble(range(0, r, step)), pw):
                rec = maccert.reconstruct(assemble(range(r)), pw)
            say(f'lifting: {S} steps ({S * 31} bits), reconstruction {"found" if rec else "not yet"}')
            if rec:
                result = rec; break
            if early:
                raise RuntimeError('zero residual but no reconstruction')
    finally:
        try:
            proc.stdin.write('0\n'); proc.stdin.flush()
        except Exception:
            pass
        proc.wait()
        for f in (fin, fout, Path(str(fout) + '.d')):
            if f.exists():
                f.unlink()
    den, nums = result
    # 4. exact check: sum NUM_i m_i F_{j_i} == DEN, by python-flint integer polynomials
    import flint
    ctx = flint.fmpz_mpoly_ctx.get(tuple(names), 'degrevlex')
    G = [ctx.from_dict({m: c for m, c in f}) for f in gens]
    cof = {}                                                       # generator j -> {multiplier: numerator}
    used = 0
    for ri, num in zip(R, nums):
        if num:
            j, mu = rows[ri]
            d = cof.setdefault(j, {})
            d[mu] = d.get(mu, 0) + num
            used += 1
    acc = ctx.from_dict({})
    for j, d in cof.items():                                       # sum_j (cofactor_j) * F_j: ten products
        acc += ctx.from_dict(d) * G[j]
    ok = acc == ctx.from_dict({m: den * c for m, c in Tpoly.items()})
    bits = max(abs(x).bit_length() for x in nums)
    say(f'EXACT CHECK (python-flint fmpz_mpoly): sum NUM_i m_i F_j_i == DEN * ({tdesc}): {ok}; {used} rows used; '
        f'DEN {den.bit_length()} bits, numerators up to {bits} bits')
    if not ok:
        say('RESULT: no certificate (the exact check failed)'); return 3
    h = hashlib.sha256()
    with open(args.out, 'w') as fh:
        def put(s):
            fh.write(s + '\n'); h.update((s + '\n').encode())
        put(f'# M123 affcert: DEN = sum NUM * m * F_j over Z; variables {",".join(names)}; weights {W}; D {D}')
        put(f'# family: params {args.params}; h = {args.h}; g = {args.g}; s = {args.s}; eps = {args.eps}; '
            f'guards {args.guards or "none"}; divided {args.divide_guards or "none"}')
        put(f'# residuals sha256 {hashlib.sha256(open(args.residuals, "rb").read()).hexdigest()}')
        put(f'generators {len(gens)}')
        for f in gens:
            put(' '.join(f'{c}:' + ','.join(map(str, m)) for m, c in f))
        if divided:
            put('DIVIDED ' + ';'.join(','.join(map(str, k)) for k in divided))
        put('TARGET ' + ' '.join(f'{c}:' + ','.join(map(str, m)) for m, c in sorted(Tpoly.items())))
        put(f'DEN {hex(den)}')
        put(f'rows {used}')
        for ri, num in zip(R, nums):
            if num:
                j, mu = rows[ri]
                put(f'{j} {",".join(map(str, mu))} {hex(num)}')
    say(f'RESULT: CERTIFICATE VERIFIED; written to {args.out} ({Path(args.out).stat().st_size / 1e6:.1f} MB)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
