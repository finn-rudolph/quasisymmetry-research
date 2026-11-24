# Last updated 2026-11-24 07:50 by M83 (Claude Fable 5.2)
"""M83 (extension): the RAW stage-10 core of M52 (27 rows, unknowns a2v..a6v, s1v, nr2, nr3; no ratio coordinates,
nothing eliminated, nr2 not inverted) on the line g0 = 6, modulo p.
 mode t3   : is the ideal of the rows (t an unknown, guard inverted) equal to (s1v, nr2, nr3)? msolve -g 2.
 mode top  : at t = t0: the top forms for the weights W (8 integers); their zero set on {nr2 = 0}: is it L =
             {s1v = nr3 = 0}? (Singular: radical membership of s1v, nr3 in (top forms, nr2)); dimension data.
 mode van  : exact (Fractions): do all 27 rows vanish on L = {s1v = nr2 = nr3 = 0} over Q (every term contains s1v,
             nr2 or nr3)?
usage: raw8.py P t3 SCRATCH | raw8.py P top t0 W | raw8.py 0 van"""
import sys, json, os
sys.path.insert(0, 'swarm/M83/work')
P = int(sys.argv[1]); mode = sys.argv[2]
d = json.load(open('swarm/M52/work/core_iia_L10_nr2_top_allow.json')); names = d['names']; ix = {n: i for i, n in enumerate(names)}
U = ['a2v', 'a3v', 'a4v', 'a5v', 'a6v', 's1v', 'nr2', 'nr3']
polys = d['stage10']['polys']
used = set()
for poly in polys:
    for mm, c in poly:
        for i, e in enumerate(mm):
            if e: used.add(names[i])
assert used <= set(U) | {'h0', 'g0'}, used
if mode == 'van':
    bad = 0
    for k, poly in enumerate(polys):
        n0 = sum(1 for mm, c in poly if mm[ix['s1v']] == 0 and mm[ix['nr2']] == 0 and mm[ix['nr3']] == 0)
        bad += n0 > 0
    print('rows of the core over Q[h0, g0]: %d; rows with a term free of s1v, nr2, nr3: %d (0 means: every row lies in the ideal (s1v, nr2, nr3), exactly)' % (len(polys), bad))
    sys.exit(0)
def rows(t0=None):
    out = []
    for poly in polys:
        r = {}
        for mm, c in poly:
            num, _, den = c.partition('/'); v = int(num) * pow(int(den) if den else 1, -1, P) % P
            v = v * pow(6, mm[ix['g0']], P) % P
            e = tuple(mm[ix[u]] for u in U)
            if t0 is None: key = e + (mm[ix['h0']],)
            else: key = e + (0,); v = v * pow(t0, mm[ix['h0']], P) % P
            r[key] = (r.get(key, 0) + v) % P
        out.append({a: v for a, v in r.items() if v})
    return out
if mode == 't3':
    from qslib import msolve
    scr = sys.argv[3]; R = rows()
    order = ['zg'] + U + ['t']
    P_ = [{(0,) + a: v for a, v in r.items()} for r in R]
    # guard on the line g0 = 6: h0 * g0 * (8 h0 + g0) -> t * (8 t + 6) up to units
    P_.append({(1,) + (0,) * 8 + (2,): 8, (1,) + (0,) * 8 + (1,): 6, (0,) * 10: P - 1})
    path = os.path.join(scr, 'raw8_t3_%d.ms' % P)
    msolve.write_input(path, P_, P, order)
    run = msolve.run_msolve(path, timeout=1500, mode='g2', threads=3)
    a = run.answer
    if not a.ok: print('t3 on the line mod %d: msolve NO ANSWER (%s): unfinished' % (P, a.reason)); sys.exit(0)
    b = sorted(g.replace(' ', '') for g in a.basis)
    print('t3 on the line g0 = 6 mod %d (27 rows, t an unknown, guard t(8t+6) inverted): reduced basis has %d elements (%.1f s): %s' % (P, len(b), run.seconds, [g[:60] for g in b[:8]]))
    sys.exit(0)
if mode == 'top':
    from chartlib import singular
    t0 = int(sys.argv[3]) % P; W = [int(x) for x in sys.argv[4].split(',')]; R = rows(t0)
    tops = []
    for r in R:
        D = max(sum(a * b for a, b in zip(W, k[:8])) for k in r)
        tops.append({k: v for k, v in r.items() if sum(a * b for a, b in zip(W, k[:8])) == D})
    ps = lambda r: '+'.join('%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(U, k[:8]) if a)) for k, v in r.items())
    code = ('LIB "primdec.lib";\nring r = %d, (%s), dp;\noption(redSB);\nideal Tp = %s;\nideal I0 = std(Tp + ideal(nr2));\nprint("top forms + nr2: dim " + string(dim(I0)) + " mult " + string(mult(I0)));\n' % (P, ','.join(U), ',\n'.join(ps(r) for r in tops)) +
            'ideal Rd = std(radical(I0));\nprint("radical: " + string(Rd));\nideal Ifull = std(Tp);\nprint("top forms alone: dim " + string(dim(Ifull)) + " mult " + string(mult(Ifull)));\n'
            'ideal Sat = std(sat(Ifull, ideal(s1v, nr2, nr3))[1]);\nprint("part off L (saturation): dim " + string(dim(Sat)) + " mult " + string(mult(Sat)));\nideal S0 = std(Sat + ideal(nr2));\nprint("part off L on nr2 = 0: dim " + string(dim(S0)));\nquit;\n')
    print('p = %d, t0 = %d, weights %s on %s: top forms of the 27 raw rows' % (P, t0, W, ','.join(U)))
    print(singular('LIB "elim.lib";\n' + code, timeout=900).strip()[-900:])
