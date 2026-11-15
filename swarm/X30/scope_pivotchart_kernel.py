"""Exact incremental Toeplitz kernels for pivot-chart resultant bounds.

Uses the same finite-jet/Smith-valuation argument as the independent
lower-exception certificate. Each saved kernel has an identity minor,
so its number of columns is a proved lower bound on determinant order.
"""
import argparse
import gzip
import json
import time
from pathlib import Path

from flint import fmpq_mat, fmpq_mpoly, fmpq_mpoly_ctx

parser = argparse.ArgumentParser()
parser.add_argument('--pair', default='0,2')
parser.add_argument('--kind', choices=['degree','low'], default='degree')
parser.add_argument('--order', type=int, default=2)
parser.add_argument('--resume', action='store_true')
args = parser.parse_args()
i,j = map(int,args.pair.split(','))
base = Path('swarm/X30/runs')
projection_path = base/('scope_pivotchart_mod_%d_%d_p32003.json'%(i,j))
projection = json.loads(projection_path.read_text())
source_path = base/'scope_pivotchart_minors.json.gz'
source = json.loads(gzip.decompress(source_path.read_bytes()))
record = projection['degree_upper'] if args.kind == 'degree' else projection['negative_valuation_lower']['0']
target = projection['degree_gap'] if args.kind == 'degree' else projection['valuation_gaps']['0']
upper,lower = record['value'],-record['value']
u,v = record['row_potential'],record['column_potential']
m,n = record['x_degrees']
N = m+n
Q = fmpq_mpoly_ctx.get(['x','y'],ordering='lex')
polys = [fmpq_mpoly(source['xy_elimination'][k]['polynomial'],Q) for k in (i,j)]
f,g = [{tuple(map(int,mon)):int(c) for mon,c in zip(poly.monoms(),poly.coeffs())} for poly in polys]
start = time.time()
prefix = base/('scope_pivotchart_kernel_%s_%d_%d'%(args.kind,i,j))
meta_path = Path(str(prefix)+'.json.gz')


def matrix(k):
    result = fmpq_mat(N,N)
    for row in range(n):
        for shift in range(m+1):
            power = u[row]+v[row+shift]-k if args.kind == 'degree' else k-u[row]-v[row+shift]
            result[row,row+shift] = f.get((m-shift,power),0)
    for row in range(m):
        for shift in range(n+1):
            power = u[n+row]+v[row+shift]-k if args.kind == 'degree' else k-u[n+row]-v[row+shift]
            result[n+row,row+shift] = g.get((n-shift,power),0)
    return result


def block(V,k):
    return fmpq_mat([[V[k*N+i,c] for c in range(V.ncols())] for i in range(N)])


if args.resume:
    previous = json.loads(gzip.decompress(meta_path.read_bytes()))
    rows = previous.get('nullspace')
    if rows is None:
        rows = []
        for path in previous['nullspace_chunks']:
            rows.extend(json.loads(gzip.decompress(Path(path).read_bytes())))
    V = fmpq_mat(rows)
    free = previous['free_coordinates']
    initial = previous['order']
else:
    V,free,initial = fmpq_mat(0,0),[],-1
assert all(V[row,col] == (k == col) for k,row in enumerate(free) for col in range(len(free)))
As = [matrix(k) for k in range(max(args.order,initial)+1)]
for k in range(initial+1):
    total = fmpq_mat(N,V.ncols())
    for l in range(k+1):
        total += As[k-l]*block(V,l)
    assert total == fmpq_mat(N,V.ncols())


def checkpoint(order,V,free):
    metadata = {'projection':str(projection_path),'source':str(source_path),
                'kind':args.kind,'indices':[i,j],'order':order,'block_size':N,
                'dimension':V.nrows(),'nullity':V.ncols(),'target':target,
                'target_attained':V.ncols()==target,'free_coordinates':free,
                'seconds':time.time()-start}
    if args.kind == 'degree':
        metadata['refined_degree_upper'] = upper-V.ncols()
    else:
        metadata['refined_valuation_lower'] = lower+V.ncols()
    rows = [[str(V[row,col]) for col in range(V.ncols())] for row in range(V.nrows())]
    blob = gzip.compress(json.dumps(rows,separators=(',',':')).encode(),mtime=0)
    if len(blob) < 1_700_000:
        metadata['nullspace'] = rows
    else:
        chunks = []
        for first in range(0,len(rows),10):
            path = str(prefix)+'_order%d_rows%d.json.gz'%(order,first//10)
            chunk = gzip.compress(json.dumps(rows[first:first+10],separators=(',',':')).encode(),mtime=0)
            assert len(chunk) < 1_900_000
            Path(path).write_bytes(chunk)
            chunks.append(path)
        metadata['nullspace_chunks'] = chunks
    encoded = gzip.compress(json.dumps(metadata,separators=(',',':')).encode(),mtime=0)
    assert len(encoded) < 1_900_000
    meta_path.write_bytes(encoded)
    print('CHECKPOINT',args.kind,(i,j),'order',order,'nullity',V.ncols(),'target',target,
          'attained',metadata['target_attained'],'seconds',time.time()-start,flush=True)


for order in range(initial+1,args.order+1):
    if V.ncols() == target:
        break
    previous_nullity = V.ncols()
    residual = fmpq_mat(N,previous_nullity)
    for l in range(order):
        residual += As[order-l]*block(V,l)
    W = fmpq_mat([[residual[row,col] for col in range(previous_nullity)]+
                  [As[0][row,col] for col in range(N)] for row in range(N)])
    echelon,rank = W.rref()
    D = previous_nullity+N
    pivots = [next(col for col in range(D) if echelon[row,col]) for row in range(rank)]
    newfree = [col for col in range(D) if col not in pivots]
    B = fmpq_mat(D,len(newfree))
    for column,index in enumerate(newfree):
        B[index,column] = 1
        for row,pivot in enumerate(pivots):
            B[pivot,column] = -echelon[row,index]
    assert W*B == fmpq_mat(N,len(newfree))
    if previous_nullity:
        top = V*fmpq_mat([[B[row,col] for col in range(len(newfree))] for row in range(previous_nullity)])
        top_rows = [[top[row,col] for col in range(len(newfree))] for row in range(top.nrows())]
    else:
        top_rows = [[] for _ in range(V.nrows())]
        assert not top_rows
    V = fmpq_mat(top_rows+[[B[previous_nullity+row,col] for col in range(len(newfree))] for row in range(N)])
    choices = free+list(range(order*N,(order+1)*N))
    free = [choices[col] for col in newfree]
    assert all(V[row,col] == (k == col) for k,row in enumerate(free) for col in range(len(free)))
    assert len(free) <= target
    checkpoint(order,V,free)
print('BOUNDED EXACT KERNEL RUN COMPLETE',args.kind,(i,j),'nullity',V.ncols(),'target',target,flush=True)
