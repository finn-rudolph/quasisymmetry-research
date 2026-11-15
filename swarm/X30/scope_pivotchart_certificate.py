"""Static exact replay and modular Bezout proof for the w=y-1 chart.

This imports no producer. It checks support/dual bounds, both saved
Toeplitz kernels, the three modular resultants and a three-way Bezout
identity with preserved characteristic-zero degrees.
"""
import gzip
import json
import math
import time
from pathlib import Path

from flint import fmpq_mat, fmpq_mpoly_ctx, fmpq_mpoly
from flint import fmpz_mod_mpoly_ctx, fmpz_mod_mpoly, nmod_poly

start = time.time()
base = Path('swarm/X30/runs')
prime = 32003
source_path = base/'scope_pivotchart_minors.json.gz'
source = json.loads(gzip.decompress(source_path.read_bytes()))
Q = fmpq_mpoly_ctx.get(['y','x'],ordering='lex')
K = fmpz_mod_mpoly_ctx.get(['y','x'],prime,ordering='lex')
qy,qx = Q.gens()
ky,kx = K.gens()
polys = [fmpq_mpoly(source['xy_elimination'][i]['polynomial'],Q) for i in range(4)]
records = {j:json.loads((base/('scope_pivotchart_mod_0_%d_p32003.json'%j)).read_text())
           for j in (1,2,3)}


def coeffs(f, shift=0):
    """Exact dict (x exponent, (y-shift) exponent) -> integer coefficient."""
    out = {}
    for (j,i), c in zip(f.monoms(),f.coeffs()):
        assert c.denominator == 1
        i,j,c = int(i),int(j),int(c)
        for k in range(j+1):
            term = c*math.comb(j,k)*shift**(j-k)
            if term:
                out[i,k] = out.get((i,k),0)+term
    return {m:c for m,c in out.items() if c}


def bounds(record, f, g, upper, shift=0):
    u,v = record['row_potential'],record['column_potential']
    m,n = record['x_degrees']
    assert m == int(f.degrees()[1]) and n == int(g.degrees()[1])
    N = m+n
    assert len(u) == len(v) == N and sum(u)+sum(v) == record['value']
    for offset,count,d,h in ((0,n,m,f),(n,m,n,g)):
        for (xp,yp), c in coeffs(h,shift).items():
            weight = yp if upper else -yp
            for row in range(count):
                col = row+d-xp
                assert u[offset+row]+v[col] >= weight
    return True


for j,record in records.items():
    assert record['indices'] == [0,j] and record['prime'] == prime
    bounds(record['degree_upper'],polys[0],polys[j],True)
    for shift in (0,1,3):
        bounds(record['negative_valuation_lower'][str(shift)],polys[0],polys[j],False,shift)
print('EXACT SUPPORT AND DUAL BOUNDS PASS',time.time()-start,flush=True)


def kernel(kind,j,expected):
    path = base/('scope_pivotchart_kernel_%s_0_%d.json.gz'%(kind,j))
    data = json.loads(gzip.decompress(path.read_bytes()))
    rows = data.get('nullspace')
    if rows is None:
        rows = []
        for name in data['nullspace_chunks']:
            rows.extend(json.loads(gzip.decompress(Path(name).read_bytes())))
    V = fmpq_mat(rows)
    order,N = data['order'],data['block_size']
    assert V.nrows() == N*(order+1) == data['dimension']
    assert V.ncols() == expected == data['nullity'] == data['target']
    free = data['free_coordinates']
    assert len(free) == expected and len(set(free)) == expected
    assert all(V[row,col] == (k == col) for k,row in enumerate(free) for col in range(expected))
    record = records[j]['degree_upper'] if kind == 'degree' else records[j]['negative_valuation_lower']['0']
    u,v = record['row_potential'],record['column_potential']
    m,n = record['x_degrees']
    assert m+n == N
    f,g = coeffs(polys[0]),coeffs(polys[j])
    As = []
    for k in range(order+1):
        A = fmpq_mat(N,N)
        for offset,count,d,h in ((0,n,m,f),(n,m,n,g)):
            for row in range(count):
                for shift in range(d+1):
                    rr,cc = offset+row,row+shift
                    yp = u[rr]+v[cc]-k if kind == 'degree' else k-u[rr]-v[cc]
                    A[rr,cc] = h.get((d-shift,yp),0)
        As.append(A)
    blocks = [fmpq_mat([[V[k*N+r,c] for c in range(expected)] for r in range(N)])
              for k in range(order+1)]
    for k in range(order+1):
        residual = fmpq_mat(N,expected)
        for l in range(k+1):
            residual += As[k-l]*blocks[l]
        assert residual == fmpq_mat(N,expected)
    result = {'path':str(path),'kind':kind,'indices':[0,j],'order':order,
              'block_size':N,'kernel_dimension':expected,'identity_minor_verified':True,
              'all_toeplitz_blocks_verified':True}
    print('EXACT KERNEL PASS',kind,j,'nullity',expected,'seconds',time.time()-start,flush=True)
    return result


kernels = [kernel('degree',2,32),kernel('low',1,73)]
assert records[1]['degree_upper']['value'] == 898
assert records[2]['degree_upper']['value']-32 == 976
assert records[3]['degree_upper']['value'] == 974
assert -records[1]['negative_valuation_lower']['0']['value']+73 == 216
assert all(-records[j]['negative_valuation_lower']['1']['value'] == 4 for j in (1,2,3))
known_y = {1:216,2:154,3:154}
known_degree = {1:898,2:976,3:974}
modular_quotients = []
projection_checks = []
for j,record in records.items():
    f = fmpz_mod_mpoly(str(polys[0]),K)
    g = fmpz_mod_mpoly(str(polys[j]),K)
    assert tuple(f.degrees()) == tuple(polys[0].degrees())
    assert tuple(g.degrees()) == tuple(polys[j].degrees())
    resultant = f.resultant(g,'x')
    restored = fmpz_mod_mpoly(record['normalized_modular_resultant'],K)
    for a in (0,1,3):
        restored *= (ky-a)**record['modular_guard_valuations'][str(a)]
    assert resultant == restored or resultant == -restored
    sign = 1 if resultant == restored else -1
    assert int(resultant.degrees()[0]) == record['modular_degree'] == known_degree[j]
    quotient,remainder = divmod(restored,ky**known_y[j]*(ky-1)**4)
    assert not remainder
    assert int(quotient.degrees()[1]) == 0
    coefficients = [0]*(int(quotient.degrees()[0])+1)
    for (yp,xp),c in zip(quotient.monoms(),quotient.coeffs()):
        assert int(xp) == 0
        coefficients[int(yp)] = int(c)
    h = nmod_poly(coefficients,prime)
    assert h.degree() == known_degree[j]-known_y[j]-4
    modular_quotients.append(h)
    projection_checks.append({'indices':[0,j],'rational_degree':known_degree[j],
                              'proved_y_power':known_y[j],'proved_y_minus_one_power':4,
                              'quotient_degree':h.degree(),'quotient_mod_ascending':coefficients,
                              'recomputed_resultant_sign':sign})
    print('MODULAR RESULTANT AND PRESERVED DEGREE PASS',j,h.degree(),time.time()-start,flush=True)

g,u,v = modular_quotients[0].xgcd(modular_quotients[1])
unit,a,b = g.xgcd(modular_quotients[2])
assert unit == 1
multipliers = [a*u,a*v,b]
assert sum((u*h for u,h in zip(multipliers,modular_quotients)),nmod_poly([],prime)) == 1
out = {'verified':True,'prime':prime,'source':str(source_path),
       'kernels':kernels,'projections':projection_checks,
       'bezout_ascending':[list(map(int,u.coeffs())) for u in multipliers],
       'conclusion':'exact Q exclusion of w=y-1 chart on x*y*(y-1)*(y-3)!=0',
       'seconds':time.time()-start}
Path('swarm/X30/runs/scope_pivotchart_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('EXACT Q PIVOT-CHART CERTIFICATE PASS seconds',time.time()-start,flush=True)
