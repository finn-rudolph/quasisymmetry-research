"""M32 gx10: transversal rigidity (TR_9) of the invariant stage-9 jets on a whole slice (T, u12, u21), exact mod p.

Input: runs/<tag>.json from gx7_export_sym.py ((P, u11) symbolic, second jet of stellarator-symmetric type).
1. Invariant system: even equations at o = 0, P = u11 = 0; constant-pivot reduction -> equations inv(e) in the
   essential even unknowns (5 at stage 9), substitution map for the eliminated even coordinates.
2. Linearised odd system at the invariant locus: for each odd equation its part of degree 1 in the odd directions
   (odd kernel coordinates, dP, du11), coefficients polynomial in the essential even unknowns.  Linear elimination of
   odd coordinates with CONSTANT pivots (dP, du11 are kept).  Left: a matrix M(e) (rows: equations; columns: essential
   odd unknowns, dP, du11).
3. If M is square: Delta = det M.  Singular: is the ideal (inv, Delta) the unit ideal?  If yes: at EVERY invariant
   stage-9 jet over (T, u12, u21) (all points over the algebraic closure of F_p) the linearised odd system has only the
   trivial solution in the essential directions; in particular dP = du11 = 0 on the Zariski tangent space of the general
   stage-9 variety, and by the re-centring argument (theorem.md, Proposition 6) no invariant stage-10 jet exists over
   this second jet: (AX)(i) on the slice, by a route independent of M25/M27's stage-10 computation.
"""
import sys, os, json, time, itertools, subprocess
from flint import nmod_mpoly_ctx, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'runs')
tag = sys.argv[1]
tmo = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 900
D = json.load(open(os.path.join(OUT, tag + '.json')))
names, p, params = D['names'], D['p'], D['params']
assert params == ['Pp', 'q11']
ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
G = list(ctx.gens()); gi = {n: i for i, n in enumerate(names)}
ZERO = ctx.from_dict({})
t0 = time.time()


def parse(s):
    d = {}
    for term in s.replace('-', '+-').split('+'):
        if not term:
            continue
        e = [0] * len(names); c = 1
        for fac in term.split('*'):
            if fac.lstrip('-')[0].isdigit():
                c = c * int(fac) % p
            elif '^' in fac:
                v, k = fac.split('^'); e[gi[v]] += int(k)
            else:
                e[gi[fac]] += 1
        key = tuple(e); d[key] = (d.get(key, 0) + c) % p
    return ctx.from_dict(d)


eqs = [(st, par, parse(s)) for st, par, s in D['eqs']]
oddn = [n for n in names if n[0] == 'o'] + params
zero_odd = list(G)
for n in oddn:
    zero_odd[gi[n]] = ZERO
# ---- 1. invariant system
inv = [f.compose(*zero_odd) for st, par, f in eqs if par == 'even']
inv = [f for f in inv if not f.is_zero()]
esub = list(G)                         # images of the variables after the even eliminations
while True:
    best = None
    for idx, f in enumerate(inv):
        for i, d in enumerate(f.degrees()):
            if d != 1:
                continue
            cf = f.derivative(i)
            if cf.is_constant() and not cf.is_zero():
                if best is None or len(f) < best[0]:
                    best = (len(f), idx, i, int(cf.coefficient(0)))
    if best is None:
        break
    _, idx, i, cv = best
    f = inv[idx]
    expr = (f - G[i] * cv) * (p - pow(cv, -1, p))
    imgs = list(G); imgs[i] = expr
    inv = [g2.compose(*imgs) if g2.degrees()[i] > 0 else g2 for j, g2 in enumerate(inv) if j != idx]
    inv = [g2 for g2 in inv if not g2.is_zero()]
    esub = [h.compose(*imgs) if (not h.is_zero() and h.degrees()[i] > 0) else h for h in esub]
    esub[i] = expr
used = set()
for f in inv:
    for i, d in enumerate(f.degrees()):
        if d:
            used.add(i)
ev = [names[i] for i in sorted(used)]
print('%s: invariant system: %d equations in %s, terms %s (%.1fs)' % (tag, len(inv), ev, [len(f) for f in inv], time.time() - t0), flush=True)
# ---- 2. linearised odd system, coefficients on the reduced even coordinates
rows = []
for st, par, f in eqs:
    if par != 'odd':
        continue
    row = {}
    for n in oddn:
        c = f.derivative(gi[n]).compose(*zero_odd)
        if not c.is_zero():
            c = c.compose(*esub)
        if not c.is_zero():
            row[n] = c
    if row:
        rows.append(row)
print('linearised odd system: %d equations, %d odd directions (%.1fs)' % (len(rows), len(oddn), time.time() - t0), flush=True)
elim = []
while True:
    best = None
    for r_, row in enumerate(rows):
        for n, c in row.items():
            if n in params or not c.is_constant():
                continue
            size = sum(len(v) for v in row.values())
            if best is None or size < best[0]:
                best = (size, r_, n, int(c.coefficient(0)))
    if best is None:
        break
    _, r_, n, cv = best
    prow = rows[r_]
    ci = pow(cv, -1, p)
    new = []
    for j, row in enumerate(rows):
        if j == r_:
            continue
        if n in row:
            fac = row[n] * ci
            row = dict(row)
            del row[n]
            for m, c in prow.items():
                if m == n:
                    continue
                v = row.get(m, ZERO) - fac * c
                if v.is_zero():
                    row.pop(m, None)
                else:
                    row[m] = v
        if row:
            new.append(row)
    rows = new
    elim.append(n)
cols = sorted({n for row in rows for n in row}, key=lambda n: (n in params, n))
print('after constant-pivot elimination of %d odd coordinates: %d equations in the odd directions %s' % (len(elim), len(rows), cols), flush=True)
for row in rows:
    print('    row: ' + ', '.join('%s: %d terms deg %d' % (n, len(row[n]), row[n].total_degree()) for n in cols if n in row))
free_odd = [n for n in oddn if n not in elim and n not in cols]
print('odd coordinates that do not occur (free at this stage):', free_odd)
if '--ker' in sys.argv:
    # exact form of (TR_9): no solution of the linearised odd system with dP + du11 = 1 at any invariant stage-9 jet.
    # The odd generators themselves serve as the unknowns of the linear system.
    lin = []
    for row in rows:
        f = ZERO
        for nme, c in row.items():
            f = f + c * G[gi[nme]]
        lin.append(f)
    one = ctx.from_dict({(0,) * len(names): 1})
    polys = inv + lin + [G[gi['Pp']] + G[gi['q11']] - one]
    vs2 = ev + cols
    path = os.path.join(OUT, tag + '_ker.ms')
    with open(path, 'w') as fh:
        fh.write(','.join(vs2) + '\n%d\n' % p + ',\n'.join(str(f).replace(' ', '') for f in polys) + '\n')
    print('KER system written: %s (%d equations, %d variables): unit ideal <=> (TR_9) on the slice' % (os.path.relpath(path, os.path.join(HERE, '..', '..')), len(polys), len(vs2)))
    sys.exit()
n = len(cols)
if len(rows) < n:
    print('fewer equations than directions: no determinant test'); sys.exit()


def det(M):
    if len(M) == 1:
        return M[0][0]
    # expand along the row with the fewest non-zero entries
    r0 = min(range(len(M)), key=lambda r: sum(0 if x.is_zero() else 1 for x in M[r]))
    tot = ZERO
    for j in range(len(M)):
        if M[r0][j].is_zero():
            continue
        sub = [r[:j] + r[j + 1:] for k, r in enumerate(M) if k != r0]
        d = det(sub)
        tot = tot + (M[r0][j] * d if (r0 + j) % 2 == 0 else -(M[r0][j] * d))
    return tot


mat = [[row.get(c, ZERO) for c in cols] for row in rows]
minors = []
t1 = time.time()
for comb_ in itertools.combinations(range(len(rows)), n):
    d = det([mat[i] for i in comb_])
    if not d.is_zero():
        minors.append(d)
    if len(minors) >= 3 or time.time() - t1 > 600:
        break
print('maximal minors (%d x %d): %d computed, terms %s, degrees %s (%.1fs)'
      % (n, n, len(minors), [len(m) for m in minors], [m.total_degree() for m in minors], time.time() - t1), flush=True)
path = os.path.join(OUT, tag + '_lin.sing')
with open(path, 'w') as fh:
    fh.write('ring R = %d,(%s),dp;\nideal I =\n%s;\n' % (p, ','.join(ev), ',\n'.join(str(f).replace(' ', '') for f in inv + minors)))
    fh.write('ideal J = std(I); print("DIM"); dim(J); print("SIZE"); size(J); print("FIRST"); J[1];\n')
    fh.write('ideal I0 = %s;\nideal J0 = std(I0); print("VDIM0"); vdim(J0);\nquit;\n' % ','.join('I[%d]' % (k + 1) for k in range(len(inv))))
t2 = time.time()
r = subprocess.run(['taskset', '-c', '6-9', 'timeout', str(tmo), 'Singular', '-q', path], capture_output=True, text=True)
print('Singular, ideal (invariant equations, minors):', ' '.join(r.stdout.split())[:300], '(%.1fs)' % (time.time() - t2), flush=True)
