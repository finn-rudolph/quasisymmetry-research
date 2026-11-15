"""Sparse certificate-support census and degree bounds; no RREF/solver."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import time
from flint import fmpq_mpoly, fmpq_mpoly_ctx, nmod_mpoly, nmod_mpoly_ctx
from modular_bezout import read_chunks
from artifacts import equations, read_json

ap = argparse.ArgumentParser()
ap.add_argument('manifest')
ap.add_argument('--tag', default='support_census')
args = ap.parse_args()
started = time.time()
d = json.loads(Path(args.manifest).read_text())
names = d['names']; prime = d['used_primes'][0]
mod = json.loads(Path(str(Path(args.manifest).with_suffix(''))+f'_p{prime}.json').read_text())
Q = fmpq_mpoly_ctx.get(names, ordering='degrevlex')
P = nmod_mpoly_ctx.get(names, prime, ordering='degrevlex')
polys = [fmpq_mpoly(e, Q) for e in equations(read_json(d['model']))]
supports = [set(nmod_mpoly(read_chunks(files), P).to_dict()) for files in mod['multipliers']]
weights = [3 if name.startswith('k4') else 2 if name.startswith('k3') else 1 for name in names]
weight = lambda mon: sum(int(m)*w for m, w in zip(mon, weights))
degree = lambda mon: sum(map(int, mon))
rows = {(0,)*len(names)}
columns = []
nnz = 0
for i, (poly, hs) in enumerate(zip(polys, supports)):
    fs = set(poly.to_dict())
    for m in hs:
        products = [tuple(int(a)+int(b) for a,b in zip(m,n)) for n in fs]
        rows.update(products); nnz += len(products)
        columns.append(dict(multiplier=i+1, degree_min=min(map(degree,products)),
                            degree_max=max(map(degree,products)),
                            weight_min=min(map(weight,products)),weight_max=max(map(weight,products))))
result = dict(variables=names, weights=weights, rows=len(rows), columns=len(columns), exact_nnz=nnz,
              row_total_degree_histogram=dict(sorted(Counter(map(degree,rows)).items())),
              row_weighted_degree_histogram=dict(sorted(Counter(map(weight,rows)).items())))

hall = []
for kind, measure in [('degree',degree),('weight',weight)]:
    values = [measure(m) for m in rows]
    for threshold in sorted(set(values)):
        for direction in ('high','low'):
            if direction == 'high':
                row_count = sum(v>=threshold for v in values)
                neighbor_count = sum(c[kind+'_max']>=threshold for c in columns)
            else:
                row_count = sum(v<=threshold for v in values)
                neighbor_count = sum(c[kind+'_min']<=threshold for c in columns)
            if row_count > neighbor_count:
                hall.append(dict(grading=kind,direction=direction,threshold=threshold,
                                 rows=row_count,neighbor_columns=neighbor_count,
                                 forced_row_rank_defect=row_count-neighbor_count))
result['degree_Hall_defects'] = hall
result['full_row_rank_ruled_out_by_degree_counts'] = bool(hall)
result['degree_rank_upper_bound'] = len(rows)-max([h['forced_row_rank_defect'] for h in hall] or [0])

infinity = []
for kind, measure in [('total_degree',degree),('weighted_degree',weight)]:
    leaders = []
    leading_degrees = []
    for poly in polys:
        support = list(poly.to_dict())
        top = max(map(measure,support)); leading_degrees.append(top)
        leaders.extend(m for m in support if measure(m)==top)
    allowed = []
    for mask in range(1,1<<len(names)):
        # On a coordinate subspace, every leading form vanishes identically
        # iff no surviving monomial is supported only on its coordinates.
        if not any(all(not exponent or mask & (1<<j) for j,exponent in enumerate(m)) for m in leaders):
            allowed.append(mask)
    maximal = [mask for mask in allowed if not any(mask!=other and mask & other==mask for other in allowed)]
    infinity.append(dict(grading=kind,leading_degrees=leading_degrees,
                         coordinate_subspaces_of_common_leading_zero_locus=[
                             [names[j] for j in range(len(names)) if mask & (1<<j)] for mask in maximal],
                         scope='Leading forms only; does not imply a zero of the original inhomogeneous ideal.'))
result['common_infinity_coordinate_tests'] = infinity
result['seconds'] = time.time()-started
result['no_matrix_row_reduction_or_solver'] = True
target = Path('swarm/X29/runs')/(args.tag+'.json')
target.write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2),flush=True)
