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
     T = 1, or with --tvar t --tmax K the lowest t^k (k <= K) that the probe finds in the row span.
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
    return names, gens


def main():
    ap = argparse.ArgumentParser()
    for a in ('residuals', 'params', 'h', 'g', 's', 'eps'):
        ap.add_argument(a)
    ap.add_argument('D', type=int); ap.add_argument('out')
    ap.add_argument('--weights', default=None); ap.add_argument('--guards', default=None)
    ap.add_argument('--prime', type=int, default=2147483647); ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--solve', action='store_true'); ap.add_argument('--batch', type=int, default=200)
    ap.add_argument('--s32', action='store_true', help='32-bit dense block in the probe (ABCD_S32=1)')
    ap.add_argument('--tvar', default=None, help='targets t^0..t^K in this variable (a family parameter) instead of 1')
    ap.add_argument('--tmax', type=int, default=0, help='K for --tvar')
    args = ap.parse_args()
    names, gens = system(args)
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
        for cj, c in ent:
            if abs(c) >> 78:
                raise RuntimeError('a coefficient of 78 bits or more')
            data.append(cj); data.append(c >> 32); data.append(c & 0xFFFFFFFF)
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
    if not (inside_t and args.solve):
        return 0 if inside_t else 1
    T = min(inside_t, key=wdeg)                                    # the lowest target monomial in the row span
    tcol = cpos[T]
    say(f'solving for the target {tname(T)}')
    # 3. Dixon lifting on the pivot columns C
    sys.path.insert(0, str(M120))
    import maccert                                                 # reconstruct()
    C = sorted(pc)
    assert tcol in C
    cnew = {c: k for k, c in enumerate(C)}
    piv2, data = {}, array.array('q')
    for i in range(len(rows)):
        ent = [(cnew[cj], c) for cj, c in row(i) if cj in cnew]
        lead = min((cj for cj, c in ent if c % P), default=None)
        if lead is not None and lead not in piv2:
            piv2[lead] = i
        data.append(len(ent))
        for cj, c in ent:
            data.append(cj); data.append(c >> 32); data.append(c & 0xFFFFFFFF)
    pl2 = sorted(piv2.items())
    r = len(C)
    fin, fout = work / 'abcd.in', work / 'abcd.out'
    with open(fin, 'wb') as fh:
        array.array('q', [len(rows), r, len(pl2), P, 1, cnew[tcol], 1]).tofile(fh)  # target: the monomial T
        array.array('q', [x for pr in pl2 for x in pr]).tofile(fh)
        data.tofile(fh)
    del data
    say(f'solve: {r} pivot columns, {len(pl2)} triangular pivot rows, dense part {r - len(pl2)}')
    proc = subprocess.Popen([str(exe), str(fin), str(fout), str(args.threads)], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, text=True)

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
    acc = ctx.from_dict({})
    used = 0
    for k, (ri, num) in enumerate(zip(R, nums)):
        if num:
            j, mu = rows[ri]
            acc += num * ctx.from_dict({mu: 1}) * G[j]
            used += 1
    ok = acc == ctx.from_dict({T: den})
    bits = max(abs(x).bit_length() for x in nums)
    say(f'EXACT CHECK (python-flint fmpz_mpoly): sum NUM_i m_i F_j_i == DEN * {tname(T)}: {ok}; {used} rows used; '
        f'DEN {den.bit_length()} bits, numerators up to {bits} bits')
    if not ok:
        say('RESULT: no certificate (the exact check failed)'); return 3
    h = hashlib.sha256()
    with open(args.out, 'w') as fh:
        def put(s):
            fh.write(s + '\n'); h.update((s + '\n').encode())
        put(f'# M123 affcert: DEN = sum NUM * m * F_j over Z; variables {",".join(names)}; weights {W}; D {D}')
        put(f'# family: params {args.params}; h = {args.h}; g = {args.g}; s = {args.s}; eps = {args.eps}; '
            f'guards {args.guards or "none"}')
        put(f'# residuals sha256 {hashlib.sha256(open(args.residuals, "rb").read()).hexdigest()}')
        put(f'generators {len(gens)}')
        for f in gens:
            put(' '.join(f'{c}:' + ','.join(map(str, m)) for m, c in f))
        put(f'TARGET {",".join(map(str, T))}')
        put(f'DEN {den}')
        put(f'rows {used}')
        for ri, num in zip(R, nums):
            if num:
                j, mu = rows[ri]
                put(f'{j} {",".join(map(str, mu))} {num}')
    say(f'RESULT: CERTIFICATE VERIFIED; written to {args.out} ({Path(args.out).stat().st_size / 1e6:.1f} MB)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
