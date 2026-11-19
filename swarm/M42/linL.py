"""M42 (B): linear part J of the stage-L conditions of (AX) along L = {s0 = s_j = nr_j = ni_j = 0} (a_n free), with
h0, g0, a_n symbolic, over Q (M31 qexp raw conditions, s0 an unknown).  Prints the structure: for each condition, its
stage, and the non-symmetric coordinates with non-zero coefficient; the coefficient polynomials (factored) when small.
usage: linL.py L"""
import sys, os, time, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M31'))
import qexp
L = int(sys.argv[1]) if len(sys.argv) > 1 else 9
t0 = time.time()
E = qexp.QEng(L, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
names = E.names; ctx = E.ctx
occ = set(n for st, lab, f in E.conditions for i, n in enumerate(names) if f.degrees()[i])
nonsym = [n for n in names if (n == 's0' or (n[0] == 's' and n.endswith('v')) or n.startswith('nr') or n.startswith('ni')) and n in occ]
avars = [n for n in names if n.startswith('a') and n.endswith('v') and n in occ]
print('built %.1fs; %d conditions; nonsym %s; a %s; other %s' % (time.time() - t0, len(E.conditions), nonsym, avars,
      sorted(n for n in occ if n not in nonsym and n not in avars)), flush=True)
zero = ctx.from_dict({})
imgs = [zero if n in nonsym else g for n, g in zip(names, ctx.gens())]
J = []
for st, lab, f in E.conditions:
    if f.compose(*imgs) != zero:
        print('WARNING: condition', lab, 'does not vanish on L')
    row = {}
    for v in nonsym:
        c = f.derivative(names.index(v)).compose(*imgs)
        if not c.is_zero():
            row[v] = c
    J.append((st, lab, row))
for st, lab, row in J:
    desc = []
    for v, c in row.items():
        used = [names[i] for i, d in enumerate(c.degrees()) if d]
        desc.append('%s[%s;%d]' % (v, ','.join(u for u in used), len(c)))
    print('stage %d %s: %s' % (st, lab, ' '.join(desc)))
