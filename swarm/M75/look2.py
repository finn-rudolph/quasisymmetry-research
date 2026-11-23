import sys
sys.path.insert(0, 'swarm/M75')
import m75lib
Lmax = int(sys.argv[1])
ctx, rows = m75lib.scaled_matrix(Lmax)
print('distinct rows', len(rows))
for st, lab, ents in rows:
    print(st, lab, [(len(e), list(e.degrees())) for e in ents])
if Lmax <= 9:
    for st, lab, ents in rows[:3]:
        for e in ents:
            c, fac = e.factor()
            print(lab, 'factors:', [(str(f)[:300], m) for f, m in fac])
