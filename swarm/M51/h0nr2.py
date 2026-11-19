"""M51: (AX)(i) at stage L on h0 = 0, (g0, s0) symbolic, mod p, by charts on nr2 (K43 type).

On h0 = 0 the unknowns nr3..nr6, ni4..ni6 enter many conditions linearly with coefficient (nr2 + c) * g0^a s0^b
(c = 1/24, 1/32, 1/28, 1/36, 3/104, ...). Chart A: lin_elim with nr2 treated like a parameter (pivots polynomial in
g0, s0, nr2; their irreducible factors are guards), guard = product of all guard factors. Charts N_c: nr2 = -c
substituted (one chart per non-monomial guard factor that is linear in nr2 with a constant coefficient), then lin_elim
with (g0, s0) symbolic, guard g0 s0. A guard factor of another shape is reported and not handled (the run then says
so). Together the charts cover h0 = 0, g0 s0 != 0.

Last updated 2026-11-19 08:45 by M51 (Claude Opus 5.5)

usage: swarm/sw run M51 swarm/M51/h0nr2.py --tag T [--p 65521] [--L 10] [--src m31|m50] [--timeout 600]
          [--only A|N] [--singular 1]
"""
import argparse, json, os, sys, time
sys.path.insert(0, 'swarm/M41')
import census
from qslib.engines.axis import lin_elim
from qslib import msolve
from flint import nmod_mpoly_ctx, Ordering

ap = argparse.ArgumentParser()
ap.add_argument('--tag', required=True)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--src', default='m31')
ap.add_argument('--timeout', type=float, default=600)
ap.add_argument('--pairs', type=int, default=0)
ap.add_argument('--only', default='')
ap.add_argument('--singular', type=int, default=0)
ap.add_argument('--write', type=int, default=0)
ap.add_argument('--fix', default='', help='extra fixed values, e.g. g0=5 (a line inside h0 = 0)')
A = ap.parse_args()
p = A.p
t0 = time.time()
if A.src == 'm50':
    d50 = json.load(open('swarm/M50/runs/line_sym.json.out'))
    names = list(d50['names'])
    ctx = nmod_mpoly_ctx.get(names, p, Ordering.degrevlex)
    conds = []
    for st, dd in zip(d50['stages'], d50['polys']):
        if st > A.L:
            continue
        terms = {}
        for k, v in dd.items():
            num, _, den = v.partition('/')
            c = int(num) % p
            if den:
                c = c * pow(int(den), -1, p) % p
            if c:
                terms[tuple(int(e) for e in k.split(','))] = c
        f = ctx.from_dict(terms)
        if not f.is_zero():
            conds.append((st, f))
    del d50
else:
    ctx, names, conds = census.load_export('swarm/M31/runs/i3_L10.json', p, A.L)
fixed = {'h0': 0}
for kv in [x for x in A.fix.split(',') if x]:
    k, v = kv.split('=')
    fixed[k] = int(v) % p
raw = [g for g in (f.subs(fixed) for st, f in conds) if not g.is_zero()]
gens = dict(zip(names, ctx.gens()))
free = tuple(n for n in ('g0', 's0') if n not in fixed)


def solve(tag, polys, guard, extra):
    used = sorted({names[i] for f in polys + [guard] for i, e in enumerate(f.degrees()) if e}, key=names.index)
    pars = [n for n in ('nr2',) + free if n in used]
    vorder = [n for n in used if n not in pars] + pars
    pos = [names.index(n) for n in vorder]
    todict = lambda f: {tuple(m[j] for j in pos): int(c) for m, c in zip(f.monoms(), f.coeffs())}
    info = dict(tag=tag, src=A.src, p=p, L=A.L, fixed=fixed, n=len(polys), variables=vorder,
                degrees=sorted(int(f.total_degree()) for f in polys), terms=sum(len(f) for f in polys),
                guard=str(guard)[:300], **extra)
    os.makedirs('swarm/M51/work', exist_ok=True)
    if A.singular:
        import subprocess
        sing = 'swarm/M51/work/%s.sing' % tag
        with open(sing, 'w') as fh:
            fh.write('ring R = %d, (zg,%s), dp;\noption(redSB);\nideal I =\n' % (p, ','.join(vorder)))
            fh.write(',\n'.join(str(f).replace('**', '^') for f in polys + []) + ',\nzg*(%s)-1' % str(guard).replace('**', '^'))
            fh.write(';\nideal J = std(I);\nprint("SIZE " + string(size(J)));\nprint("LEAD0 " + string(lead(J[1])));\nquit;\n')
        t1 = time.time()
        r = subprocess.run(['timeout', str(int(A.timeout)), 'Singular', '-q', sing], capture_output=True, text=True)
        unit = 'SIZE 1' in r.stdout and 'LEAD0 1' in r.stdout
        info.update(solver='Singular std', seconds=round(time.time() - t1, 1), rc=r.returncode,
                    answer='UNIT' if unit else ('NO ANSWER (rc %d)' % r.returncode if r.returncode else 'NON-UNIT'),
                    out=r.stdout.strip()[-120:])
        os.remove(sing)
    else:
        src = 'swarm/M51/work/%s.ms' % tag
        wi = msolve.write_input(src, [todict(f) for f in polys], p, variables=vorder,
                                guards=[] if guard.is_constant() else [todict(guard)])
        info.update(written=dict(vars=list(wi.variables), n=wi.n_polys, bytes=wi.nbytes, sha256=wi.sha256[:16]),
                    lint=msolve.lint_file(src).summary())
        if A.write:
            print('RES', json.dumps(info), flush=True)
            return info
        run = msolve.run_msolve(src, timeout=A.timeout, mode='g2', threads=4, linalg=44, verbose=2,
                                log_path='swarm/M51/work/%s.log' % tag, max_pairs=A.pairs)
        a = run.answer
        info.update(solver='msolve -l 44', seconds=round(run.seconds, 1), rss_mb=(run.max_rss_kb or 0) // 1024,
                    rc=run.returncode,
                    answer='UNIT' if a.ok and a.is_unit else ('NON-UNIT' if a.ok else 'NO ANSWER: %s' % a.reason))
        if a.ok and not a.is_unit:
            info['nbasis'] = len(a.basis)
            try:
                info['vdim'] = a.vdim()
            except Exception as e:  # noqa
                info['vdim'] = 'err %s' % e
        os.remove(src)
        if os.path.exists(src + '.out'):
            os.remove(src + '.out')
    print('RES', json.dumps(info), flush=True)
    with open('swarm/M51/runs/results.jsonl', 'a') as fh:
        fh.write(json.dumps(info) + '\n')
    return info


# chart A: nr2 treated like a parameter
coreA, subsA, guardsA = lin_elim(raw, names, p, protect=tuple(fixed), params=free + ('nr2',), parameter_pivots=True)
print('CHART_A', json.dumps(dict(n=len(coreA), eliminated=[s[0] for s in subsA], guards=[str(g) for g in guardsA],
                                 elim_s=round(time.time() - t0, 1))), flush=True)
gA = ctx.constant(1)
for n in free:
    gA = gA * gens[n]
other = []
for q in guardsA:
    if len(q) > 1 or str(q) not in free:
        if str(q) in free:
            continue
        gA = gA * q
        other.append(q)
if A.only in ('', 'A'):
    solve(A.tag + '_A', coreA, gA, dict(chart='A: nr2 * guards != 0', guards=[str(q) for q in other]))
# charts N_c: nr2 = root of each linear guard factor
if A.only in ('', 'N'):
    j = names.index('nr2')
    for q in other:
        dg = q.degrees()
        if dg[j] == 1 and q.derivative(j).is_constant() and all(e == 0 for i, e in enumerate(dg) if i != j):
            a = int(q.derivative(j).leading_coefficient())
            c0 = int((q - a * gens['nr2']).leading_coefficient()) if not (q - a * gens['nr2']).is_zero() else 0
            val = (-c0 * pow(a, -1, p)) % p
            polys = [g for g in (f.subs({'nr2': val}) for f in raw) if not g.is_zero()]
            coreN, subsN, guardsN = lin_elim(polys, names, p, protect=tuple(fixed) + ('nr2',), params=free,
                                             parameter_pivots=True)
            gN = ctx.constant(1)
            for n in free:
                gN = gN * gens[n]
            extraN = [str(g) for g in guardsN if str(g) not in free]
            for g in guardsN:
                if str(g) not in free:
                    gN = gN * g
            solve('%s_N%d' % (A.tag, val), coreN, gN, dict(chart='N: nr2 = %d' % val, guards_N=extraN))
        else:
            print('UNHANDLED guard factor (separate statement needed):', str(q)[:200], flush=True)
print('done %.1f s' % (time.time() - t0))
