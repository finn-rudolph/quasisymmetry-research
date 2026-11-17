"""M32 gx2: greedy constant-pivot reduction of a system exported by gx1_export.py (msolve format, xz), mod p.
Repeatedly: pick an equation f and a variable v with deg_v f = 1 and constant coefficient, substitute v in all other
equations (smallest f first).  Prints what is left and writes runs/<name>_red.ms (+ a Singular file for dim)."""
import sys, os, lzma, json, time
from flint import nmod_mpoly_ctx, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'runs')
base = sys.argv[1]                      # e.g. core_axis_1_2_1_3_m1_p32003_A63
maxstage = int(sys.argv[2]) if len(sys.argv) > 2 else 10
maxterms = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
meta = json.load(open(os.path.join(OUT, base + '.json')))
p = meta['prime']
names = meta['variables']
parts = sorted(f for f in os.listdir(OUT) if f.startswith(base + '.ms') and f.endswith('.xz'))
txt = ''.join(lzma.open(os.path.join(OUT, f), 'rt').read() for f in parts)
lines = txt.strip().split('\n')
assert int(lines[1]) == p
ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
G = list(ctx.gens())
gi = {nm: i for i, nm in enumerate(names)}


def parse(s):
    d = {}
    for term in s.split('+'):
        e = [0] * len(names); c = 1
        for fac in term.split('*'):
            if fac[0].isdigit():
                c = c * int(fac) % p
            elif '^' in fac:
                v, k = fac.split('^'); e[gi[v]] += int(k)
            else:
                e[gi[fac]] += 1
        key = tuple(e)
        d[key] = (d.get(key, 0) + c) % p
    return ctx.from_dict(d)


polys = [parse(l.rstrip(',')) for l in lines[2:]]
stages = meta['stage_of_equation']
eqs = [(L, f) for L, f in zip(stages, polys) if L <= maxstage and not f.is_zero()]
print('%s: %d variables, %d equations of stage <= %d' % (base, len(names), len(eqs), maxstage), flush=True)
t0 = time.time()
elim = []
while True:
    best = None
    for idx, (L, f) in enumerate(eqs):
        dg = f.degrees()
        for i, d in enumerate(dg):
            if d != 1:
                continue
            cf = f.derivative(i)
            if cf.is_constant() and not cf.is_zero():
                key = (len(f), L)
                if best is None or key < best[0]:
                    best = (key, idx, i, int(cf.coefficient(0)))
    if best is None:
        break
    _, idx, i, cv = best
    L, f = eqs[idx]
    expr = (f - G[i] * cv) * (p - pow(cv, -1, p))
    imgs = list(G); imgs[i] = expr
    new = []
    for j, (L2, f2) in enumerate(eqs):
        if j == idx:
            continue
        if f2.degrees()[i] > 0:
            f2 = f2.compose(*imgs)
        if not f2.is_zero():
            new.append((L2, f2))
    eqs = new
    elim.append((names[i], L))
    mt = max([len(f) for L, f in eqs] or [0])
    if mt > maxterms:
        print('stopping: max terms', mt)
        break
seen = set(); out = []
for L, f in eqs:
    f = f * pow(int(f.leading_coefficient()), -1, p)
    k = str(f) if len(f) < 5000 else (len(f), f.total_degree())
    if k not in seen:
        seen.add(k); out.append((L, f))
eqs = out
used = set()
for L, f in eqs:
    for i, d in enumerate(f.degrees()):
        if d:
            used.add(i)
vs = [names[i] for i in range(len(names)) if i in used]
print('eliminated %d variables: %s' % (len(elim), ' '.join('%s@%d' % e for e in elim)))
print('left: %d equations in %d variables %s (%.1fs)' % (len(eqs), len(vs), vs, time.time() - t0))
for L, f in eqs:
    print('   stage %d: %d terms, degree %d, %d vars' % (L, len(f), f.total_degree(), sum(1 for d in f.degrees() if d)))
tag = base + ('_red%d' % maxstage)
with open(os.path.join(OUT, tag + '.ms'), 'w') as fh:
    fh.write(','.join(vs) + '\n%d\n' % p + ',\n'.join(str(f).replace(' ', '') for L, f in eqs) + '\n')
with open(os.path.join(OUT, tag + '.sing'), 'w') as fh:
    fh.write('ring R = %d,(%s),dp;\nideal I =\n%s;\noption(redSB); ideal J = std(I); print("DIM"); dim(J); print("VDIM"); vdim(J); print("SIZE"); size(J);\nquit;\n'
             % (p, ','.join(vs), ',\n'.join(str(f).replace(' ', '') for L, f in eqs)))
print('written runs/%s.ms, .sing' % tag)
