import sys
sys.path.insert(0, 'swarm/M75')
import r2lib
L = int(sys.argv[1])
rows = r2lib.load(L)
c = r2lib.ctx()
print('L', L, 'rows', len(rows))
for lab, f in rows:
    degs = [max(m[i] for m in f) for i in range(7)]
    print(lab[0], len(f), 'deg S R2 R3 A B r z:', degs, end=' ')
    # leading coefficient in B
    top, g = r2lib.initial(f, (0, 0, 0, 0, 1))
    gg = r2lib.to_flint(c, {m[:4] + (0,) + m[5:]: v for m, v in g.items()})
    co, fac = gg.factor()
    print('| lc_B (B^%d):' % top, [(str(a)[:80], e) for a, e in fac][:4])
