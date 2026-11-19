"""M51: msolve runs of CORE10 ((AX)(i) stage 10, 19 polys in s1v, s2v, nr2, nr3, ni2 over Z[h0, g0, s0]) mod p,
on the full parameter space, on planes or lines (parameters replaced by polynomials in new parameters t, u, ...).

Last updated 2026-11-19 07:55 by M51 (Claude Opus 5.5)

usage (repository root):
  swarm/sw run M51 swarm/M51/ms51.py --tag T --p 65521 [--at "h0=1,g0=t,s0=u"] [--chart core|B|AN|Bsub|s9]
        [--drop 12,18] [--keep 0,1,...] [--add "expr;expr"] [--order s1v,s2v,...] [--timeout 600] [--pairs 300]
        [--linalg 44] [--threads 4] [--write 1] [--save 0]
Charts (Q = the non-monomial factor of the s2v-coefficient of core[2]; core[2] = 32 h0 g0 s0 Q s2v + r0):
  core : the core, guard h0 g0 s0                       (the statement itself, no split)
  B    : core with core[2] -> r0, plus Q; guard h0 g0 s0 (part Q = 0)
  AN   : the core, guard h0 g0 s0 Q                     (part Q != 0)
  Bsub : Q = 0 solved for s1v = A/(4 h0) and substituted (fraction-free, h0-content stripped); guard h0 g0 s0
  s9   : stage-9 core (polys 0-4) only, guard h0 g0 s0 (positive control: non-empty)
--add: extra equations (sympy syntax in the original variables), appended before substitution.
The guard is the substituted h0 g0 s0 (times Q for AN); a constant guard must be non-zero mod p (asserted).
Input written by qslib.msolve.write_input (lint-checked) into swarm/M51/work/; run by qslib.msolve.run_msolve.
Prints one line 'RES {json}' and appends it to swarm/M51/runs/results.jsonl.
"""
import argparse, json, os, re, sys, time
sys.path.insert(0, 'swarm/M46')
import m46lib
from flint import fmpz_mpoly_ctx, nmod_mpoly_ctx
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('--tag', required=True)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--at', default='')
ap.add_argument('--chart', default='core')
ap.add_argument('--drop', default='')
ap.add_argument('--keep', default='')
ap.add_argument('--add', default='')
ap.add_argument('--order', default='')
ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--pairs', type=int, default=0)
ap.add_argument('--linalg', type=int, default=44)
ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--mode', default='g2')
ap.add_argument('--elim', type=int, default=0)
ap.add_argument('--write', type=int, default=0, help='1: write the input only')
ap.add_argument('--save', type=int, default=0, help='1: keep the input and the output basis')
ap.add_argument('--stage', default='stage10')
ap.add_argument('--singular', type=int, default=0, help='1: solve with Singular std instead of msolve; the input text '
                'is written here from the flint polynomials, NOT through qslib (independent solver leg, K40)')
ap.add_argument('--plant', type=int, default=0, help='N > 0: positive control: a random point (seed N) of all '
                'variables is planted (each generator g -> g - g(point)); the answer must be NON-UNIT')
ap.add_argument('--src', default='core10', help="core10 (CORE10 via m46lib) | m50 (M50's independent core, "
                "swarm/M50/runs/elim_sym.core.out, valid off h0 g0 s0 (8h0 - g0): guard gets the factor 8h0 - g0)")
A = ap.parse_args()
p = A.p
WORK = 'swarm/M51/work'
os.makedirs(WORK, exist_ok=True)
t0 = time.time()

X, PARS = m46lib.X, m46lib.PARS
names = X + PARS
core = m46lib.load_core('stage10')
CZ = fmpz_mpoly_ctx.get(names, 'degrevlex')
FZ = [CZ.from_dict({tuple(e) + tuple(a): c for e, v in f.items() for a, c in v.items()}) for f in core]
gz = CZ.gens()
# Q from core[2]: s2v-coefficient = 32 h0 g0 s0 Q
cf = FZ[2].derivative(1)
c0, fac = cf.factor()
Qz = [q for q, e in fac if len(q) > 1]
assert len(Qz) == 1, 'Q not unique'
Qz = Qz[0]
mono = cf // Qz
assert mono * Qz == cf and len(mono) == 1
QSTR = ('20*h0^3*s0 - 24*h0^2*g0*s0 + 5*h0*g0^2*s0 - 56*h0^2*s0^2 + 14*h0*g0*s0^2 + 8*h0*s0^3 + 8*nr2*h0^2 - '
        '6*nr2*h0*g0 - 48*nr2*h0*s0 + 8*nr2*g0*s0 + 16*nr2*s0^2 - 16*nr2^2 - 4*s1v*h0 - 4*ni2*h0 + 4*h0*s0')
s1v, s2v, nr2, nr3, ni2, h0, g0, s0 = gz
Qref = eval(QSTR.replace('^', '**'))
assert Qz == Qref or Qz == -Qref, 'Q differs from the recorded one'
Qz = Qref
r0z = FZ[2] - cf * s2v

C = nmod_mpoly_ctx.get(names, p, 'degrevlex')


def z2n(f):
    return C.from_dict({m: int(c) % p for m, c in zip(f.monoms(), f.coeffs()) if int(c) % p})


F = [z2n(f) for f in FZ]
Q, r0 = z2n(Qz), z2n(r0z)
gn = C.gens()
if A.src == 'm50':
    # M50's core: lines 'CORE <stage> <poly>' (Singular print format: integer coefficients, var^e, '*', '+', '-')
    F, st50 = [], []
    vix = {n: i for i, n in enumerate(names)}
    for line in open('swarm/M50/runs/elim_sym.core.out'):
        _, st, body = line.split(None, 2)
        body = body.strip()
        d = {}
        for tm in re.finditer(r'([+-]?)([^+-]+)', body):
            sign, mon = tm.group(1), tm.group(2)
            c, e = 1, [0] * 8
            for fac_ in mon.split('*'):
                if fac_.isdigit():
                    c *= int(fac_)
                else:
                    v, _, ex = fac_.partition('^')
                    e[vix[v]] += int(ex) if ex else 1
            c = (-c if sign == '-' else c) % p
            e = tuple(e)
            d[e] = (d.get(e, 0) + c) % p
        F.append(C.from_dict({k: v for k, v in d.items() if v}))
        st50.append(int(st))
    assert len(F) == 19
idx = list(range(len(F))) if A.stage == 'stage10' else list(range(5))
if A.keep:
    idx = [int(x) for x in A.keep.split(',')]
if A.drop:
    idx = [i for i in idx if i not in [int(x) for x in A.drop.split(',')]]
info = dict(tag=A.tag, p=p, at=A.at, chart=A.chart, polys=idx, add=A.add)
guard = gn[5] * gn[6] * gn[7]
if A.src == 'm50':
    guard = guard * (8 * gn[5] - gn[6])
    info['src'] = 'm50'
    if A.chart == 'B':
        A.chart = 'B50'
if A.chart == 'core':
    G = [F[i] for i in idx]
elif A.chart == 's9':
    G = [F[i] for i in range(len(F)) if (st50[i] == 9 if A.src == 'm50' else i < 5)]
elif A.chart == 'B':
    G = [(r0 if i == 2 else F[i]) for i in idx] + [Q]
elif A.chart == 'B50':
    G = [F[i] for i in idx] + [Q]
elif A.chart == 'AN':
    G = [F[i] for i in idx]
    guard = guard * Q
elif A.chart == 'Bsub':
    # Q = -4 h0 s1v + Aq, Aq free of s1v:  s1v = Aq / (4 h0)
    Aq = Q + 4 * gn[5] * gn[0]
    assert Aq.degrees()[0] == 0
    G = []
    for i in idx:
        f = F[i]
        d = f.degrees()[0]
        parts = {}
        for m, c in zip(f.monoms(), f.coeffs()):
            parts.setdefault(m[0], {})[(0,) + tuple(m[1:])] = int(c)
        acc = C.from_dict({})
        for k, dct in parts.items():
            acc += C.from_dict(dct) * Aq ** k * (4 * gn[5]) ** (d - k)
        while acc:
            q_, r_ = divmod(acc, gn[5])
            if r_:
                break
            acc = q_
        if acc:
            G.append(acc)
else:
    raise SystemExit('unknown chart')
if A.add:
    import sympy
    for e in A.add.split(';'):
        ex = sympy.Poly(sympy.sympify(e), *[sympy.Symbol(n) for n in names])
        d = {}
        for m, c in ex.terms():
            c = sympy.Rational(c)
            d[tuple(m)] = int(c.p) * pow(int(c.q), -1, p) % p
        G.append(C.from_dict(d))
# substitution of the parameters
if A.at:
    import sympy
    spec = dict(kv.split('=') for kv in A.at.replace(' ', '').split(','))
    newpars = []
    for k, v in spec.items():
        for s in sorted(str(x) for x in sympy.sympify(v).free_symbols):
            if s not in newpars:
                newpars.append(s)
    rest = [n for n in PARS if n not in spec]
    outnames = X + rest + newpars
    CO = nmod_mpoly_ctx.get(outnames, p, 'degrevlex')
    go = dict(zip(outnames, CO.gens()))

    def topoly(v):
        ex = sympy.Poly(sympy.sympify(v), *[sympy.Symbol(n) for n in newpars]) if newpars else None
        if ex is None or not newpars:
            c = sympy.Rational(sympy.sympify(v))
            return CO.constant(int(c.p) * pow(int(c.q), -1, p) % p)
        acc = CO.from_dict({})
        for m, c in ex.terms():
            c = sympy.Rational(c)
            term = CO.constant(int(c.p) * pow(int(c.q), -1, p) % p)
            for n, e in zip(newpars, m):
                term = term * go[n] ** e
            acc += term
        return acc
    imgs = [go[n] for n in X] + [topoly(spec[n]) if n in spec else go[n] for n in PARS]
    G = [g.compose(*imgs, ctx=CO) for g in G]
    guard = guard.compose(*imgs, ctx=CO)
    order_names = outnames
else:
    CO = C
    order_names = names
G = [g for g in G if g]
if A.plant:
    import random as _r
    _r.seed(A.plant)
    pt = [_r.randrange(1, p) for _ in range(CO.nvars())]
    G = [g - g(*pt) for g in G]
    G = [g for g in G if g]
    gv = int(guard(*pt)) if not guard.is_constant() else int(guard.leading_coefficient())
    assert gv % p, 'guard vanishes at the planted point'
    info['planted'] = dict(seed=A.plant, point=pt)
# drop duplicates (up to a constant)
uniq = []
for g in G:
    gm = g * pow(int(g.leading_coefficient()), -1, p)
    if all(gm != u for u in uniq):
        uniq.append(gm)
G = uniq
guards = []
if guard.is_constant():
    assert int(guard.leading_coefficient()) % p != 0, 'guard vanishes on this slice'
else:
    guards = [guard]
used = set()
for g in G + guards:
    for m in g.monoms():
        used |= {i for i, e in enumerate(m) if e}
vorder = [n for i, n in enumerate(order_names) if i in used]
if A.order:
    want = A.order.split(',')
    vorder = [n for n in want if n in vorder] + [n for n in vorder if n not in want]
info.update(n=len(G), degrees=sorted(int(g.total_degree()) for g in G), terms=sum(len(g) for g in G), variables=vorder,
            guard_terms=[len(g) for g in guards])


def todict(g):
    pos = [order_names.index(n) for n in vorder]
    return {tuple(m[j] for j in pos): int(c) for m, c in zip(g.monoms(), g.coeffs())}


if A.singular:
    import subprocess
    sing = os.path.join(WORK, A.tag + '.sing')
    names_s = ['zg'] + vorder if guards else vorder
    with open(sing, 'w') as fh:
        fh.write('ring R = %d, (%s), dp;\noption(redSB);\nideal I =\n' % (p, ','.join(names_s)))
        body = [str(g) for g in G] + ['zg*(%s)-1' % str(x) for x in guards]
        fh.write(',\n'.join(b.replace('**', '^') for b in body))
        fh.write(';\nideal J = std(I);\nprint("SIZE " + string(size(J)));\nprint("VDIM " + string(vdim(J)));\n'
                 'print("LEAD0 " + string(lead(J[1])));\nquit;\n')
    t1 = time.time()
    r = subprocess.run(['timeout', str(int(A.timeout)), 'Singular', '-q', sing], capture_output=True, text=True)
    out = r.stdout
    unit = ('SIZE 1' in out and 'LEAD0 1' in out)
    info.update(singular=True, seconds=round(time.time() - t1, 1), rc=r.returncode,
                answer=('UNIT' if unit else ('NO ANSWER (rc %d)' % r.returncode if r.returncode else 'NON-UNIT')),
                sing_out=out.strip()[-200:], sing_err=r.stderr.strip()[-200:])
    print('RES', json.dumps(info), flush=True)
    with open('swarm/M51/runs/results.jsonl', 'a') as fh:
        fh.write(json.dumps(info) + '\n')
    if not A.save:
        os.remove(sing)
    sys.exit(0)
src = os.path.join(WORK, A.tag + '.ms')
wi = msolve.write_input(src, [todict(g) for g in G], p, variables=vorder, guards=[todict(g) for g in guards])
info.update(written=dict(vars=list(wi.variables), n=wi.n_polys, bytes=wi.nbytes, sha256=wi.sha256[:16]),
            lint=msolve.lint_file(src).summary(), prep_s=round(time.time() - t0, 1))
if A.write:
    print('RES', json.dumps(info), flush=True)
    sys.exit(0)
log = os.path.join(WORK, A.tag + '.log')
run = msolve.run_msolve(src, timeout=A.timeout, mode=A.mode, threads=A.threads, max_pairs=A.pairs,
                        linalg=A.linalg or None, verbose=2, log_path=log, elim=A.elim)
ans = run.answer
info.update(seconds=round(run.seconds, 1), rss_mb=(run.max_rss_kb or 0) // 1024, rc=run.returncode,
            timed_out=run.timed_out, pairs=A.pairs, linalg=A.linalg)
if not ans.ok:
    info['answer'] = 'NO ANSWER: ' + str(ans.reason)
elif ans.is_unit:
    info['answer'] = 'UNIT'
else:
    info['answer'] = 'NON-UNIT'
    try:
        info['nbasis'] = len(ans.basis)
        info['vdim'] = ans.vdim()
    except Exception as e:  # noqa
        info['vdim'] = 'err %s' % e
# last F4 degree / matrix in the log
try:
    last, mx, big = None, 0, (0, 0)
    for line in open(log, errors='replace'):
        m = re.match(r'\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+) x (\d+)', line)
        if m:
            last = m.groups()
            mx = max(mx, int(last[0]))
            if int(last[3]) * int(last[4]) > big[0] * big[1]:
                big = (int(last[3]), int(last[4]))
    if last:
        info['f4'] = dict(maxdeg=mx, lastdeg=int(last[0]), bigmat='%dx%d' % big)
except OSError:
    pass
print('RES', json.dumps(info), flush=True)
with open('swarm/M51/runs/results.jsonl', 'a') as fh:
    fh.write(json.dumps(info) + '\n')
if not A.save:
    for f in (src, src + '.out'):
        if os.path.exists(f):
            os.remove(f)
