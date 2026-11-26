"""M100: which stage-11 rows can be dropped from (AX_p) part (i) / (ii-a) and keep the count's emptiness?
Ranks of the stage-11 Jacobian (pcounts.build, random point) with the level-10 rows E10_* reduced to k of 7, and with
the level-8 rows' top X-order dropped.  usage: subsets.py p seed [--s0zero]"""
import sys, random
import numpy as np
sys.path.insert(0, 'swarm/M100')
import pcounts as pc

pc.P = int(sys.argv[1]); seed = int(sys.argv[2]); s0zero = '--s0zero' in sys.argv
forms = pc.STRATA['s0'] if s0zero else []
names, J, labels, pv, tang = pc.build(11, False, s0zero, False, random.Random(seed), forms)
d = len(tang[0]) + len(tang[1])
Jpar = (J[:, :5] @ np.array(tang[0] + tang[1], dtype=np.int64).T) % pc.P
ucols = [j for j, nm in enumerate(names) if j >= 5 and not (s0zero and nm == 's0')]
rows11 = [i for i, lb in enumerate(labels) if lb[0] <= 11]
e10 = [i for i in rows11 if labels[i][1] == 10]
e8top = [i for i in rows11 if labels[i][1] == 8 and labels[i][3] == 2]
print('stage 11, %s, p = %d: %d rows (%d of level 10, %d of E8[X^2]); parameter directions d = %d'
      % ('s0 = 0' if s0zero else 'generic', pc.P, len(rows11), len(e10), len(e8top), d))
def report(tag, keep):
    occ = [j for j in ucols if J[np.ix_(keep, [j])].any()]
    rc = pc.rank(J[np.ix_(keep, occ)]); rP = pc.rank(np.hstack([J[np.ix_(keep, occ)], Jpar[keep]]))
    R = len(keep)
    print('  %-34s R %2d  S %2d  r_c %2d  r_P %2d  R - r_c %2d  failure dim %s' % (tag, R, len(occ), rc, rP, R - rc,
          'all' if R == rc else d - (R - rc)))
report('all stage-11 rows', rows11)
for k in range(len(e10), -1, -1):
    report('E10 rows kept: first %d of %d' % (k, len(e10)), [i for i in rows11 if i not in e10[k:]])
report('no E10, no E8[X^2]', [i for i in rows11 if i not in e10 and i not in e8top])
