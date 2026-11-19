"""M52: planted control (brief step 3). Writes an M31-format export of a SUBSYSTEM of the symbolic core over Q, for
M41's census.py (an independent pointwise pipeline: its own numeric linear elimination, msolve per point).

Last updated 2026-11-19 08:48 by M52 (Claude Opus 5.5)
usage: swarm/sw run M52 swarm/M52/control.py --keep 0,1,...,11,22 [--withL 1] --out swarm/M52/work/ctrl_export.json
  --keep : indices of core polynomials (stage-10 core of swarm/M52/work/core_iia_L10_nr2_top_allow.json; 0-11 =
           stage-9 core, 12-26 stage-10 rows);
  --withL: append L (the non-unit factor of the a3v-coefficient of the core row c4 = E0, computed here over Q from the
           core, not from chart.py), i.e. the census then sees chart B (L = 0) only.
Every polynomial is written with stage 9 so that census.py --L 9 or 10 takes all of them.
"""
import argparse, json, os, sys
from flint import fmpq_mpoly_ctx, fmpq, Ordering

ap = argparse.ArgumentParser()
ap.add_argument('--core', default='swarm/M52/work/core_iia_L10_nr2_top_allow.json')
ap.add_argument('--keep', required=True)
ap.add_argument('--withL', type=int, default=0)
ap.add_argument('--out', required=True)
A = ap.parse_args()
d = json.load(open(A.core))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
gen = dict(zip(names, ctx.gens()))


def fq(c):
    num, _, den = c.partition('/')
    return fmpq(int(num), int(den) if den else 1)


polys = d['stage10']['polys']
keep = [int(x) for x in A.keep.split(',')]
conds = []
for k in keep:
    conds.append([9, 'c%d' % k, {','.join(str(e) for e in m): c for m, c in polys[k]}])
info = {'keep': keep}
if A.withL:
    E0 = ctx.from_dict({tuple(m): fq(c) for m, c in polys[4]})
    ia = names.index('a3v')
    isv = names.index('s1v')
    assert E0.degrees()[ia] == 1
    c = E0.derivative(ia)
    co, fac = c.factor()
    cand = [(q, e) for q, e in fac if q.degrees()[isv] == 1]
    assert len(cand) == 1 and cand[0][1] == 1, [str(q) for q, e in fac]
    Lq = cand[0][0]
    others = [str(q) + '^%d' % e for q, e in fac if q.degrees()[isv] == 0]
    info.update(L=str(Lq), unit_factors=others, constant=str(co))
    conds.append([9, 'L', {','.join(str(e) for e in m): str(v) for m, v in Lq.to_dict().items()}])
json.dump({'names': names, 'conds': conds, 'note': 'M52 control export: core subsystem %s' % info}, open(A.out, 'w'))
print('CONTROL', json.dumps(info))
