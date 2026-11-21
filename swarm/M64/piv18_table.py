"""M64: the 18 CORE10 pivots as  (block monomial) x (earlier pivots ^ degrees) / (stripped guard content).

Reads runs/piv18_L10.json (written by piv18.py) and M31's raw export; for every pivot it recomputes the exponent
vector (h0, g0, s0) from
   - the block entry: the coefficient of the unknown in its RAW pivot row if no earlier elimination of the same stage
     changed that column, else the 2 x 2 minor of the raw block with the row that eliminated a_n (case ni_n),
   - the history of the pivot row: each earlier substitution of degree d multiplies the row by pivot^d; then guard
     factors were stripped (logged),
and compares with the pivot actually used.  Exponents only (the integer constants are not tracked).
usage (repository root): swarm/sw run M64 swarm/M64/piv18_table.py
"""
import sys, os, json, re, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M31'))
import qexp

log = json.load(open(os.path.join(HERE, 'runs', 'piv18_L10.json')))
E = qexp.QEng(10, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, 11):
    E.solve_stage(w)
RAW = {lab: f for st, lab, f in E.conditions}
ix, gen = E.ix, E.gen
P = ('h0', 'g0', 's0')


def mono_exp(c):
    """exponents (h0, g0, s0) of a polynomial that is constant * monomial in the parameters, else None"""
    if c.is_zero() or len(c) != 1:
        return None
    m = c.monoms()[0]
    if any(e and E.names[i] not in P for i, e in enumerate(m)):
        return None
    return tuple(int(m[ix[p]]) for p in P)


def parse_fac(s):
    e = {'h0': 0, 'g0': 0, 's0': 0}
    for name, _, pw in re.findall(r'\((h0|g0|s0)\)(\^(\d+))?', s):
        e[name] += int(pw) if pw else 1
    return tuple(e[p] for p in P)


piv = {}
rowof = {}
ok_all = True
print('%-4s %-9s %-22s %-34s %-14s %-12s %s' % ('var', 'row', 'block entry (h,g,s)', 'multiplier: sum d*exp(pivot)', 'stripped', 'predicted', 'pivot used'))
for ent in log:
    v, lab = ent['var'], ent['row']
    iv = ix[v]
    used = parse_fac(ent['pivot'])
    hist = ent['history']
    f = RAW[lab]
    note = ''
    same_stage_a = None
    # did an earlier elimination of an unknown of the same level change this column? (ni_n after a_n)
    m = re.match(r'ni(\d+)', v)
    if m and ('a%sv' % m.group(1)) in [h[0] for h in hist]:
        same_stage_a = 'a%sv' % m.group(1)
    if same_stage_a is None:
        blk = mono_exp(f.derivative(iv))
        hist_use = hist
    else:
        ia = ix[same_stage_a]
        fa = RAW[rowof[same_stage_a]]
        minor = f.derivative(iv) * fa.derivative(ia) - f.derivative(ia) * fa.derivative(iv)
        blk = mono_exp(minor)
        note = ' (2x2 minor with %s)' % rowof[same_stage_a]
        # the substitution of a_n (degree 1) is accounted for by the minor: drop its pivot factor, keep its stripping
        hist_use = [h if h[0] != same_stage_a else (h[0], 0, h[2]) for h in hist]
        # the pivot row of a_n carried its own accumulated multiplier M1 = pivot(a_n) / (raw coefficient of a_n)
        m1 = mono_exp(fa.derivative(ia))
        blk = tuple(blk[t] + piv[same_stage_a][t] - m1[t] for t in range(3))
        note += ' + M1'
    mult = [0, 0, 0]
    strip = [0, 0, 0]
    for hv, hd, hr in hist_use:
        for t in range(3):
            mult[t] += hd * piv[hv][t]
        for q, nq in hr:
            strip[P.index(q)] += nq
    pred = None if blk is None else tuple(blk[t] + mult[t] - strip[t] for t in range(3))
    ok = (pred == used)
    ok_all = ok_all and ok
    print('%-4s %-9s %-22s %-34s %-14s %-12s %s %s' % (v, lab, str(blk) + note, tuple(mult), tuple(strip), pred, used, 'OK' if ok else 'MISMATCH'))
    piv[v] = used
    rowof[v] = lab
print('all 18 pivot exponent vectors reproduced:', ok_all)
