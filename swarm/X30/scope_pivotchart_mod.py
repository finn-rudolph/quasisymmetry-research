"""Modular univariate projections, with exact tropical determinant bounds.

Bounds are rational support certificates; a modular degree/valuation
matching a bound also certifies its characteristic-zero value. This
probe does not claim such equality when cancellations leave a gap.
"""
import argparse
import gzip
import json
import math
import time
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import fmpq_mpoly_ctx, fmpq_mpoly, fmpz_mod_mpoly_ctx, fmpz_mod_mpoly

parser = argparse.ArgumentParser()
parser.add_argument('--indices', default='0,1,2,3')
parser.add_argument('--prime', type=int, default=32003)
args = parser.parse_args()
start = time.time()
indices = [int(v) for v in args.indices.split(',')]
source = 'swarm/X30/runs/scope_pivotchart_minors.json.gz'
data = json.loads(gzip.decompress(Path(source).read_bytes()))
Q = fmpq_mpoly_ctx.get(['x','y'],ordering='lex')
K = fmpz_mod_mpoly_ctx.get(['x','y'],args.prime,ordering='lex')
qx,qy = Q.gens()
kx,ky = K.gens()
polys = [fmpq_mpoly(data['xy_elimination'][i]['polynomial'],Q) for i in indices]


def shift_y(f, a):
    if a == 0:
        return f
    terms = {}
    for (i,j), c in zip(f.monoms(),f.coeffs()):
        i,j = int(i),int(j)
        for k in range(j+1):
            terms[i,k] = terms.get((i,k),0)+c*math.comb(j,k)*a**(j-k)
    return Q.from_dict(terms)


def bound(f,g,upper):
    m,n = int(f.degrees()[0]),int(g.degrees()[0])
    N = m+n
    def degrees(h):
        out = {}
        for (i,j), c in zip(h.monoms(),h.coeffs()):
            i,j = int(i),int(j)
            assert c.denominator == 1
            weight = j if upper else -j
            out[i] = max(out.get(i,-10**6),weight)
        return out
    fd,gd = degrees(f),degrees(g)
    weights = np.full((N,N),-10**6,dtype=np.int64)
    for row in range(n):
        for k,value in fd.items():
            weights[row,row+m-k] = value
    for row in range(m):
        for k,value in gd.items():
            weights[n+row,row+n-k] = value
    row,column = linear_sum_assignment(weights,maximize=True)
    assignment = list(map(int,column))
    assert list(row) == list(range(N))
    assert all(weights[i,assignment[i]] > -10**5 for i in range(N))
    v = [0]*N
    for _ in range(N):
        changed = False
        for i in range(N):
            k = assignment[i]
            chosen = int(weights[i,k])
            for j in range(N):
                if weights[i,j] < -10**5:
                    continue
                lower = v[k]+int(weights[i,j])-chosen
                if v[j] < lower:
                    v[j] = lower
                    changed = True
        if not changed:
            break
    u = [int(weights[i,assignment[i]])-v[assignment[i]] for i in range(N)]
    assert all(u[i]+v[j] >= int(weights[i,j]) for i in range(N)
               for j in range(N) if weights[i,j] > -10**5)
    value = sum(u)+sum(v)
    assert value == sum(int(weights[i,assignment[i]]) for i in range(N))
    return {'value':value,'row_potential':u,'column_potential':v,
            'assignment':assignment,'x_degrees':[m,n]}


records = []
common = None
for index,g in zip(indices[1:],polys[1:]):
    f = polys[0]
    upper = bound(f,g,True)
    lower = {str(a):bound(shift_y(f,a),shift_y(g,a),False) for a in (0,1,3)}
    print('BOUNDS',indices[0],index,'degree',upper['value'],
          'guard valuations',{a:-record['value'] for a,record in lower.items()},flush=True)
    fm,gm = fmpz_mod_mpoly(str(f),K),fmpz_mod_mpoly(str(g),K)
    assert tuple(fm.degrees()) == tuple(f.degrees())
    assert tuple(gm.degrees()) == tuple(g.degrees())
    resultant = fm.resultant(gm,'x')
    assert resultant
    degree = int(resultant.degrees()[1])
    reduced = resultant
    valuations = {}
    for a in (0,1,3):
        power = 0
        while True:
            q,r = divmod(reduced,ky-a)
            if r:
                break
            reduced = q
            power += 1
        valuations[str(a)] = power
    common = reduced if common is None else common.gcd(reduced)
    record = {'indices':[indices[0],index],'prime':args.prime,'degree_upper':upper,
              'negative_valuation_lower':lower,'modular_degree':degree,
              'modular_guard_valuations':valuations,'normalized_modular_resultant':str(reduced),
              'degree_gap':upper['value']-degree,
              'valuation_gaps':{a:valuations[a]+lower[a]['value'] for a in lower},
              'common_normalized_gcd':str(common),'seconds':time.time()-start}
    records.append(record)
    path = 'swarm/X30/runs/scope_pivotchart_mod_%d_%d_p%d.json'%(indices[0],index,args.prime)
    Path(path).write_text(json.dumps(record,indent=2)+'\n')
    print('MODULAR',indices[0],index,'degree',degree,'degree_gap',record['degree_gap'],
          'valuation_gaps',record['valuation_gaps'],'common_gcd_degree',common.degrees(),
          'seconds',time.time()-start,flush=True)
Path('swarm/X30/runs/scope_pivotchart_mod_summary.json').write_text(json.dumps(
    {'source':source,'indices':indices,'prime':args.prime,'common_normalized_gcd':str(common),
     'records':[{'indices':r['indices'],'degree_gap':r['degree_gap'],'valuation_gaps':r['valuation_gaps']}
                for r in records],'seconds':time.time()-start},indent=2)+'\n')
