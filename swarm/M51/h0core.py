"""M51: (AX)(i) on the guard locus h0 = 0 with (g0, s0) symbolic, mod p, from M31's raw export (i3_L10.json, sha256
d098f96d...), as in M41's census sub-core (--sub h0=0): substitute h0 = 0, fraction-free linear elimination with
pivots that are numbers or polynomials in (g0, s0) (qslib.engines.axis.lin_elim; their irreducible factors are guards),
then msolve on the reduced system with the guard g0 s0 (times the non-monomial guards, if any: reported).

Last updated 2026-11-19 08:05 by M51 (Claude Opus 5.5)

usage: swarm/sw run M51 swarm/M51/h0core.py --p 65521 --L 10 --tag h0_L10 [--timeout 900] [--write 1]
       [--at "g0=t"] (a line inside h0 = 0: further substitution after the elimination)
Prints 'RES {json}'; appends to swarm/M51/runs/results.jsonl.
"""
import argparse, json, os, sys, time, re
sys.path.insert(0, 'swarm/M41')
import census
from qslib.engines.axis import lin_elim
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--tag', required=True)
ap.add_argument('--timeout', type=float, default=900)
ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--linalg', type=int, default=44)
ap.add_argument('--pairs', type=int, default=0)
ap.add_argument('--write', type=int, default=0)
ap.add_argument('--save', type=int, default=0)
ap.add_argument('--h0', default='0', help='value of h0 (default 0)')
ap.add_argument('--fix', default='', help='extra fixed parameter values, e.g. g0=5')
ap.add_argument('--noguard', default='', help='comma list of guard factors (as printed) NOT to include')
ap.add_argument('--src', default='m31', help="m31 (M31/qexp export i3_L10.json, as M41's census) | m50 (M50's "
                "independent exporter e50, symbolic export swarm/M50/runs/line_sym.json.out; c-jet pivots c*g0^k)")
ap.add_argument('--singular', type=int, default=0, help='1: also solve with Singular std (text written here from flint)')
A = ap.parse_args()
p = A.p
t0 = time.time()
if A.src == 'm50':
    from flint import nmod_mpoly_ctx, Ordering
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
fixed = {'h0': int(A.h0) % p}
for kv in [x for x in A.fix.split(',') if x]:
    k, v = kv.split('=')
    fixed[k] = int(v) % p
polys = [g for g in (f.subs(fixed) for st, f in conds) if not g.is_zero()]
free = tuple(n for n in ('h0', 'g0', 's0') if n not in fixed)
core, subs, guards = lin_elim(polys, names, p, protect=tuple(fixed), params=free, parameter_pivots=True)
used = sorted({names[i] for f in core for i, e in enumerate(f.degrees()) if e}, key=names.index)
unk = [n for n in used if n not in free]
info = dict(tag=A.tag, src=A.src, p=p, L=A.L, fixed=fixed, n_raw=len(polys), n_core=len(core), eliminated=len(subs),
            unknowns=unk, params=[n for n in free if n in used], guards=[str(g) for g in guards],
            degrees=sorted(int(f.total_degree()) for f in core), terms=sum(len(f) for f in core),
            prep_s=round(time.time() - t0, 1))
print('CORE', json.dumps(info), flush=True)
gens = dict(zip(names, ctx.gens()))
guard = ctx.constant(1)
for n in free:
    guard = guard * gens[n]
skip = [x for x in A.noguard.split(',') if x]
for g in guards:
    if len(g) > 1 and str(g) not in skip:          # non-monomial guard factors (monomial ones are in g0 s0 already)
        guard = guard * g
vorder = unk + [n for n in free]
pos = [names.index(n) for n in vorder]


def todict(f):
    return {tuple(m[j] for j in pos): int(c) for m, c in zip(f.monoms(), f.coeffs())}


os.makedirs('swarm/M51/work', exist_ok=True)
src = 'swarm/M51/work/%s.ms' % A.tag
wi = msolve.write_input(src, [todict(f) for f in core], p, variables=vorder, guards=[todict(guard)])
info.update(written=dict(vars=list(wi.variables), n=wi.n_polys, bytes=wi.nbytes, sha256=wi.sha256[:16]),
            guard_used=str(guard)[:200], lint=msolve.lint_file(src).summary())
if A.write:
    print('RES', json.dumps(info), flush=True)
    sys.exit(0)
if A.singular:
    import subprocess
    sing = 'swarm/M51/work/%s.sing' % A.tag
    with open(sing, 'w') as fh:
        fh.write('ring R = %d, (zg,%s), dp;\noption(redSB);\nideal I =\n' % (p, ','.join(vorder)))
        body = [str(f) for f in core] + ['zg*(%s)-1' % str(guard)]
        fh.write(',\n'.join(b.replace('**', '^') for b in body))
        fh.write(';\nideal J = std(I);\nprint("SIZE " + string(size(J)));\nprint("LEAD0 " + string(lead(J[1])));\nquit;\n')
    t1 = time.time()
    r = subprocess.run(['timeout', str(int(A.timeout)), 'Singular', '-q', sing], capture_output=True, text=True)
    unit = 'SIZE 1' in r.stdout and 'LEAD0 1' in r.stdout
    info.update(singular=True, seconds=round(time.time() - t1, 1), rc=r.returncode,
                answer='UNIT' if unit else ('NO ANSWER (rc %d)' % r.returncode if r.returncode else 'NON-UNIT'),
                sing_out=r.stdout.strip()[-200:])
    print('RES', json.dumps(info), flush=True)
    with open('swarm/M51/runs/results.jsonl', 'a') as fh:
        fh.write(json.dumps(info) + '\n')
    os.remove(sing)
    sys.exit(0)
log = 'swarm/M51/work/%s.log' % A.tag
run = msolve.run_msolve(src, timeout=A.timeout, mode='g2', threads=A.threads, max_pairs=A.pairs,
                        linalg=A.linalg or None, verbose=2, log_path=log)
ans = run.answer
info.update(seconds=round(run.seconds, 1), rss_mb=(run.max_rss_kb or 0) // 1024, rc=run.returncode, linalg=A.linalg)
if not ans.ok:
    info['answer'] = 'NO ANSWER: ' + str(ans.reason)
elif ans.is_unit:
    info['answer'] = 'UNIT'
else:
    info['answer'] = 'NON-UNIT'
    info['nbasis'] = len(ans.basis)
    info['lead'] = [str(m) for m in ans.leading_monomials()[:12]]
    try:
        info['vdim'] = ans.vdim()
    except Exception as e:  # noqa
        info['vdim'] = 'err %s' % e
print('RES', json.dumps(info), flush=True)
with open('swarm/M51/runs/results.jsonl', 'a') as fh:
    fh.write(json.dumps(info) + '\n')
if not A.save:
    for f in (src, src + '.out'):
        if os.path.exists(f):
            os.remove(f)
