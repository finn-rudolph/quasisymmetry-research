"""Degree of the stage-9 cover X9 = V(core[0..4]) (CORE10, chart h0 g0 s0 != 0) over coordinate 3-spaces.
For a base B (3 of the 8 variables s1v,s2v,nr2,nr3,ni2,h0,g0,s0) put random F_p values on B, solve the five
stage-9 polynomials in the other five (params left in the fibre are guarded non-zero), report vdim (msolve g1).
Usage: projdeg.py p seed timeout base1 [base2 ...]   (base = comma-separated names)."""
import sys, os, random, time
sys.path.insert(0, 'swarm/M46')
import m46lib as L
from qslib import msolve

NAMES = L.X + L.PARS
p, seed, tmo = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
core = L.load_core('stage10')[:5]
polys8 = []
for q in core:
    d = {}
    for e, cp in q.items():
        for a, c in cp.items():
            d[tuple(e) + tuple(a)] = c
    polys8.append(d)
OUT = 'rounds/R10/panel/work_opus/ms'
for bs in sys.argv[4:]:
    base = bs.split(',')
    rng = random.Random(seed * 1000 + sum(ord(c) for c in bs))
    vals = {b: rng.randrange(1, p) for b in base}
    bi = [NAMES.index(b) for b in base]
    fib = [v for v in NAMES if v not in base]
    fi = [NAMES.index(v) for v in fib]
    sub = []
    for d in polys8:
        o = {}
        for e, c in d.items():
            cc = c % p
            for i in bi:
                cc = cc * pow(vals[NAMES[i]], e[i], p) % p
            if cc:
                k = tuple(e[i] for i in fi)
                o[k] = (o.get(k, 0) + cc) % p
        sub.append({k: v for k, v in o.items() if v})
    guards = [{tuple(1 if j == fib.index(v) else 0 for j in range(5)): 1} for v in fib if v in L.PARS]
    path = os.path.join(OUT, 'pd_%s_p%d_s%d.ms' % (bs.replace(',', '_'), p, seed))
    info = msolve.write_input(path, sub, p, variables=fib, guards=guards)
    t0 = time.time()
    run = msolve.run_msolve(path, timeout=tmo, mode='g1', threads=2)
    a = run.answer
    if not a.ok:
        res = 'NO ANSWER (%s)' % a.reason
    elif a.is_unit:
        res = '[1] (empty)'
    else:
        res = 'vdim %s' % a.vdim()
    print('base %-16s fibre %-28s %s  %.1fs rss %s KB' % (bs, ','.join(fib), res, time.time() - t0, run.max_rss_kb), flush=True)
