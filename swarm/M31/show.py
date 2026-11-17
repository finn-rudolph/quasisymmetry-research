import sys, qexp
ctx, names, conds, meta = qexp.load(sys.argv[1])
mx = int(sys.argv[2]) if len(sys.argv) > 2 else 40
for st, lab, f in conds:
    dg = {n: d for n, d in zip(names, f.degrees()) if d}
    if len(f) <= mx:
        print('stage %d %s [%d terms]: %s' % (st, lab, len(f), f.factor()))
    else:
        print('stage %d %s [%d terms] degrees %s' % (st, lab, len(f), dg))
