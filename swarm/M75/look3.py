import sys
sys.path.insert(0, 'swarm/M75')
import m75lib
Lmax = int(sys.argv[1]); top = sys.argv[2]
ctx, rows = m75lib.scaled_matrix(Lmax)
names = m75lib.SNAMES; k = names.index(top)
gens = ctx.gens()
for st, lab, ents in rows:
    if not any(e.degrees()[k] for e in ents): continue
    out = []
    for e in ents:
        d = e.degrees()[k]
        # coefficient of top^d
        co = ctx.from_dict({m[:k] + (0,) + m[k+1:]: c for m, c in e.to_dict().items() if m[k] == d}) if d else None
        if co is None: out.append('deg0')
        else:
            c0, fac = co.factor()
            out.append('deg%d: %s * %s' % (d, c0, ' * '.join('(%s)^%d' % (str(f)[:90], m) for f, m in fac)))
    print(st, lab, ' || '.join(out))
