import sys, qexp
ctx, names, conds, meta = qexp.load(sys.argv[1])
mx = int(sys.argv[2])
for st, lab, f in conds:
    if len(f) <= mx:
        print('stage %d %s [%d terms]: %s' % (st, lab, len(f), f))
