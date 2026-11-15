"""Independent exact audit of the w=y-1 pivot-chart exclusion.

Source polynomial identities; allowed units only; exact high/low kernel
products; exhaustive modular Sylvester determinants; explicit gcd Bezout.
"""
import gzip,json,itertools,math,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat,nmod_poly,nmod_mat
start=time.time();base=Path('swarm/X30/runs');prime=32003
def load(path):return json.load(gzip.open(path,'rt') if str(path).endswith('.gz') else open(path))
data=load(base/'scope_pivotchart_minors.json.gz');source=load(data['source'])
assert data['guard_factors']==source['guard_factors']==['x','y','y-1','y-3']
C=fmpq_mpoly_ctx.get(['p','T','K2','x','y'],ordering='lex');p,T,K2,x,y=C.gens();one=C.constant(1);zero=C.constant(0)
poly=lambda text:fmpq_mpoly(text,C)
guards=[x,y,y-1,y-3]
def unit(f):
    assert f
    for g in guards:
        while True:
            q,r=divmod(f,g)
            if r:break
            f=q
    assert f and f.total_degree()==0
def coefficient(f,i,k):
    return C.from_dict({tuple(0 if j==i else v for j,v in enumerate(m)):c
                       for m,c in zip(f.monoms(),f.coeffs()) if m[i]==k})
F=poly(source['equations'][0]['equation']);assert F==poly(data['pressure_polynomial'])
assert all(m[0]<=2 and m[1]+m[2]==0 for m in F.monoms())
L=coefficient(F,0,2);assert L==poly(data['pressure_leading'])==-32*x*y**5*(y-1);unit(L)
assert len(source['equations'])==7 and len(data['row_reductions'])==6
rows=[]
for i,record in enumerate(data['row_reductions']):
    assert record['index']==i
    raw=poly(source['equations'][i+1]['equation']);red=poly(record['reduced'])
    scale,removed=poly(record['scale']),poly(record['removed_factor']);unit(scale);unit(removed)
    assert scale*raw==poly(record['quotient'])*F+removed*red
    assert all(m[0]<=1 and m[1]+m[2]<=1 for m in red.monoms())
    a,b=coefficient(red,2,1),coefficient(red,1,1);c=red-a*K2-b*T
    assert all(m[1]+m[2]==0 for f in (a,b,c) for m in f.monoms());rows.append((a,b,c))
affine=[]
assert len(data['minor_reductions'])==4
for record in data['minor_reductions']:
    ids=record['rows'];assert len(ids)==len(set(ids))==3
    determinant=zero
    for perm in itertools.permutations(range(3)):
        term=C.constant((-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3)))
        for i,j in enumerate(perm):term*=rows[ids[i]][j]
        determinant+=term
    red=poly(record['polynomial']);scale,removed=poly(record['scale']),poly(record['removed_factor'])
    unit(scale);unit(removed)
    assert scale*determinant==poly(record['quotient'])*F+removed*red
    assert all(m[0]<=1 and m[1]+m[2]==0 for m in red.monoms())
    affine.append((coefficient(red,0,1),coefficient(red,0,0)))
F1,F0=coefficient(F,0,1),coefficient(F,0,0)
Q=fmpq_mpoly_ctx.get(['x','y'],ordering='lex');qx,qy=Q.gens();G=[]
assert len(data['xy_elimination'])==10
for record in data['xy_elimination']:
    red,removed=poly(record['polynomial']),poly(record['removed_factor']);unit(removed)
    assert all(m[0]+m[1]+m[2]==0 for m in red.monoms())
    if record['type']=='quadratic-linear':
        a,b=affine[record['minor']];expected=L*b*b-F1*a*b+F0*a*a
    else:
        assert record['type']=='linear-linear';i,j=record['minors'];a,b=affine[i];c,d=affine[j];expected=a*d-b*c
    assert expected==removed*red
    G.append(fmpq_mpoly(record['polynomial'],Q))
ms=(base/'scope_pivotchart_system.ms').read_text().splitlines()
assert ms[:2]==[','.join(source['variables']),'0']
parts=[t.strip() for t in '\n'.join(ms[2:]).split(',')]
assert len(parts)==8 and [poly(t) for t in parts[:-1]]==[poly(r['equation']) for r in source['equations']]
S=fmpq_mpoly_ctx.get(source['variables'],ordering='lex');ss={v:g for v,g in zip(source['variables'],S.gens())}
assert fmpq_mpoly(parts[-1],S)==ss['sat']*ss['x']*ss['y']*(ss['y']-1)*(ss['y']-3)-1
print('SOURCE_PRESSURE_MINOR_IDENTITIES_PASS 6rows 4minors 10eliminants',time.time()-start,flush=True)

def coefficients(f,shift=0):
    answer={}
    for m,c in zip(f.monoms(),f.coeffs()):
        assert c.denominator==1
        xx,yy=map(int,m);d=answer.setdefault(xx,{})
        for k in (range(yy+1) if shift else [yy]):
            d[k]=d.get(k,0)+int(c)*math.comb(yy,k)*shift**(yy-k)
    return {i:{j:c for j,c in d.items() if c} for i,d in answer.items() if any(d.values())}
def entries_from(fd,gd,m,n):
    N=m+n;entries=[[{} for j in range(N)] for i in range(N)]
    for i in range(n):
        for j in range(m+1):entries[i][i+j]=fd.get(m-j,{})
    for i in range(m):
        for j in range(n+1):entries[n+i][i+j]=gd.get(n-j,{})
    return entries
def verify_dual(entries,record,upper):
    N=len(entries);u=record['row_potential'];v=record['column_potential'];sigma=record['assignment']
    assert len(u)==len(v)==len(sigma)==N and sorted(sigma)==list(range(N))
    assert sum(u)+sum(v)==record['value'];selected=0
    for i in range(N):
        for j in range(N):
            if entries[i][j]:assert u[i]+v[j]>=(max(entries[i][j]) if upper else -min(entries[i][j]))
        assert entries[i][sigma[i]]
        selected+=max(entries[i][sigma[i]]) if upper else -min(entries[i][sigma[i]])
    assert selected==record['value']
def verify_kernel(entries,record,metadata,upper):
    N=len(entries);u,v=record['row_potential'],record['column_potential'];order=metadata['order'];D=N*(order+1)
    rows=metadata.get('nullspace')
    if rows is None:
        rows=[]
        for path in metadata['nullspace_chunks']:rows.extend(load(path))
    V=fmpq_mat(rows);k=V.ncols();free=metadata['free_coordinates']
    assert D==metadata['dimension']==V.nrows() and N==metadata['block_size']
    assert k==metadata['nullity']==len(free) and len(set(free))==k
    assert all(V[free[i],j]==int(i==j) for i in range(k) for j in range(k))
    M=fmpq_mat(D,D)
    for bi in range(order+1):
        for bj in range(bi+1):
            ell=bi-bj
            for i in range(N):
                for j in range(N):
                    exponent=u[i]+v[j]-ell if upper else ell-u[i]-v[j]
                    value=entries[i][j].get(exponent,0)
                    if value:M[bi*N+i,bj*N+j]=value
    assert M*V==fmpq_mat(D,k)
    print('EXACT_KERNEL_PASS',metadata['kind'],D,k,'seconds',time.time()-start,flush=True)
    return k

H=[];records=[]
for j in (1,2,3):
    record=load(base/('scope_pivotchart_mod_0_%d_p32003.json'%j))
    assert record['indices']==[0,j] and record['prime']==prime
    fd,gd=coefficients(G[0]),coefficients(G[j]);m,n=max(fd),max(gd);N=m+n
    assert [m,n]==record['degree_upper']['x_degrees']
    entries=entries_from(fd,gd,m,n);verify_dual(entries,record['degree_upper'],True)
    lower={}
    for a in (0,1,3):
        dual=record['negative_valuation_lower'][str(a)]
        assert dual['x_degrees']==[m,n]
        shifted=entries_from(coefficients(G[0],a),coefficients(G[j],a),m,n)
        verify_dual(shifted,dual,False);lower[a]=-dual['value']
    highk=0;lowk=0
    if j==2:
        kernel=load(base/'scope_pivotchart_kernel_degree_0_2.json.gz')
        assert kernel['indices']==[0,2] and kernel['kind']=='degree'
        highk=verify_kernel(entries,record['degree_upper'],kernel,True)
        assert record['degree_upper']['value']-highk==kernel['refined_degree_upper']
    degree=record['degree_upper']['value']-highk
    assert degree==record['modular_degree']
    if j==1:
        kernel=load(base/'scope_pivotchart_kernel_low_0_1.json.gz')
        assert kernel['indices']==[0,1] and kernel['kind']=='low'
        lowk=verify_kernel(entries,record['negative_valuation_lower']['0'],kernel,False)
        lower[0]+=lowk
        assert lower[0]==kernel['refined_valuation_lower']==216
        assert all(lower[a]==record['modular_guard_valuations'][str(a)] for a in (0,1,3))
    fq=[nmod_poly([fd.get(k,{}).get(i,0)%prime for i in range(max(fd.get(k,{}),default=0)+1)],prime) for k in range(m,-1,-1)]
    gq=[nmod_poly([gd.get(k,{}).get(i,0)%prime for i in range(max(gd.get(k,{}),default=0)+1)],prime) for k in range(n,-1,-1)]
    assert fq[0] and gq[0]
    norm=fmpq_mpoly(record['normalized_modular_resultant'],Q);assert all(mm[0]==0 for mm in norm.monoms())
    nd={int(mm[1]):int(c) for mm,c in zip(norm.monoms(),norm.coeffs())}
    normalized=nmod_poly([nd.get(k,0) for k in range(max(nd)+1)],prime);R=normalized
    for a in (0,1,3):
        assert normalized(a)!=0
        R*=nmod_poly([-a,1],prime)**record['modular_guard_valuations'][str(a)]
    assert R.degree()==degree and degree<prime
    for value in range(degree+1):
        fv=[int(f(value)) for f in fq];gv=[int(g(value)) for g in gq]
        M=[[0]*i+fv+[0]*(n-i-1) for i in range(n)]
        M += [[0]*i+gv+[0]*(m-i-1) for i in range(m)]
        assert int(nmod_mat(M,prime).det())==int(R(value)),(j,value)
    H.append(normalized if j==1 else R)
    records.append({'pair':[0,j],'degree':degree,'grid_points':degree+1,'high_kernel_columns':highk,'low_kernel_columns':lowk,
                    'proved_guard_valuation_lower':lower,'input_x_degrees_preserved':[m,n]})
    print('MODULAR_SYLVESTER_GRID_PASS',0,j,'seconds',time.time()-start,flush=True)
g,u,v=H[0].xgcd(H[1]);h,a,b=g.xgcd(H[2]);multipliers=[a*u,a*v,b]
assert h==nmod_poly([1],prime)
assert sum((u*f for u,f in zip(multipliers,H)),nmod_poly([],prime))==nmod_poly([1],prime)
out={'verified':True,'prime':prime,'source_row_identities':6,'source_minor_identities':4,'xy_eliminant_identities':10,
     'projection_certificates':records,'modular_bezout_ascending':[[int(c) for c in f] for f in multipliers],
     'meaning':'exact Q unit ideal for w=y-1 chart on x*y*(y-1)*(y-3)!=0', 'seconds':time.time()-start}
(base/'audit_pivotchart_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('EXACT_PIVOTCHART_CERTIFICATE_PASS',out['seconds'],'seconds',flush=True)
