"""X41 prior-art test (I3): the linear part J of the raw stage-L conditions of (AX) along the symmetric family
L = {s0 = s_j = nr_j = ni_j = 0} (a_n free), with h0, g0, a_n symbolic, over Q (M31's qexp, s0 an unknown).
Extends swarm/M42/linL.py (M42's prior-art check, round 8): same J, plus its storage and a structure table.

usage: jL.py L [h0 g0]    writes prior/runs/J_L<L>[_h0_g0].json.gz  {"names": [...], "cols": [...], "avars": [...],
                          "rows": [[stage, label, {col: {"e1,e2,...": "num/den"}}], ...]} (exponents in "names") and prints the structure per stage.
"""
import sys, os, time, json, gzip
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
import qexp

L = int(sys.argv[1]) if len(sys.argv) > 1 else 9
H0, G0 = (sys.argv[2], sys.argv[3]) if len(sys.argv) > 3 else ('sym', 'sym')    # numeric (h0, g0): cheaper (L = 11)
SUF = '' if H0 == 'sym' else '_%s_%s' % (H0.replace('/', 'o').replace('-', 'm'), G0.replace('/', 'o').replace('-', 'm'))
t0 = time.time()
E = qexp.QEng(L, H0, G0, 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
names = E.names; ctx = E.ctx
occ = set(n for st, lab, f in E.conditions for i, n in enumerate(names) if f.degrees()[i])
def is_nonsym(n):
    return n == 's0' or (n[0] == 's' and n.endswith('v')) or n.startswith('nr') or n.startswith('ni')
nonsym = [n for n in names if is_nonsym(n) and n in occ]
avars = [n for n in names if n.startswith('a') and n.endswith('v') and n in occ]
other = sorted(n for n in occ if n not in nonsym and n not in avars)
print('L=%d built %.1fs; %d conditions; nonsym (%d) %s; a %s; other %s' % (
    L, time.time() - t0, len(E.conditions), len(nonsym), nonsym, avars, other), flush=True)
zero = ctx.from_dict({})
imgs = [zero if n in nonsym else g for n, g in zip(names, ctx.gens())]
rows = []
bad = 0
for st, lab, f in E.conditions:
    if f.compose(*imgs) != zero:
        bad += 1
        print('WARNING: condition', lab, 'does not vanish on L')
    row = {}
    for v in nonsym:
        c = f.derivative(names.index(v)).compose(*imgs)
        if not c.is_zero():
            row[v] = c
    rows.append((st, lab, row))
print('conditions not vanishing on L: %d' % bad)
# structure: per stage, the rows and the columns that occur; for each column whether its coefficients involve a_n
for w in range(5, L + 1):
    R = [(lab, row) for st, lab, row in rows if st == w]
    cols = sorted(set(v for lab, row in R for v in row), key=nonsym.index)
    desc = []
    for v in cols:
        used = set()
        for lab, row in R:
            if v in row:
                used |= set(names[i] for i, d in enumerate(row[v].degrees()) if d)
        tag = 'a' if any(u in avars for u in used) else 'hg'
        desc.append('%s:%s' % (v, tag))
    print('stage %d: %d rows; cols %s' % (w, len(R), ' '.join(desc)))
out = {'L': L, 'names': names, 'cols': nonsym, 'avars': avars,
       'rows': [[st, lab, {v: {','.join(map(str, m)): str(co) for m, co in c.to_dict().items()} for v, c in row.items()}]
                for st, lab, row in rows]}
os.makedirs(os.path.join(HERE, 'runs'), exist_ok=True)
path = os.path.join(HERE, 'runs', 'J_L%d%s.json.gz' % (L, SUF))
with gzip.open(path, 'wt') as fh:
    json.dump(out, fh)
print('wrote %s (%d bytes) in %.1fs' % (path, os.path.getsize(path), time.time() - t0))
