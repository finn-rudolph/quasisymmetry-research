"""Independent complete E0 main exact-Q exclusion certificate replay.

No multivariate resultant computation or producer elimination is used.
Exact source identities, signed determinants, rational kernel transitions,
complete finite-field Sylvester determinant grids and Bezout are checked.
"""
import gzip,itertools,json,runpy,time
from pathlib import Path
from flint import fmpq,fmpq_poly,fmpq_mat,fmpq_mpoly,fmpq_mpoly_ctx,nmod_poly,nmod_mat
t=time.time();b=Path('swarm/X30/runs');prime=32003
def load(p):return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
runpy.run_path('swarm/X30/resume_generic_audit.py',run_name='__main__')
C=fmpq_mpoly_ctx.get(('x','y'),ordering='lex');x,y=C.gens()
D=fmpq_mpoly_ctx.get(('q','x','y'),ordering='lex')
ed=load(b/'resume_generic_E0module.json.gz');extra=load(b/'resume_generic_E0_more_minors.json.gz')
fs=[fmpq_mpoly(r['poly'],C) for r in ed['minors']]
new=[fmpq_mpoly(r['poly'],C) for r in extra['minors']]
matrix=[[fmpq_mpoly(s,C) for s in row] for row in ed['matrix']]
guards=[fmpq_mpoly(s,C) for s in ed['guards']]
for rec,f in zip(extra['minors'],new):
    total=C.constant(0)
    for perm in itertools.permutations(range(4)):
        term=C.constant((-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4)))
        for i,j in enumerate(perm):term*=matrix[rec['rows'][i]][j]
        total+=term
    claimed=f*fmpq(rec['content'])
    for g,k in zip(guards,rec['guard_powers']):claimed*=g**k
    assert total==claimed and f
print('ALL_EIGHT_EXACT_MINORS_PASS',time.time()-t,flush=True)
def shift_y(f,s):
    out=C.constant(0)
    for k in range(int(f.degrees()[1]),-1,-1):
        cs=C.from_dict({(int(m[0]),0):c for m,c in f.to_dict().items() if m[1]==k})
        out=out*(y+s)+cs
    return out
def matrix_entries(f,g):
    def coeffs(f):
        out={}
        for m,c in f.to_dict().items():out.setdefault(int(m[0]),{})[int(m[1])]=c
        return out
    fd,gd=coeffs(f),coeffs(g);m,n=max(fd),max(gd);N=m+n
    M=[[{} for _ in range(N)] for _ in range(N)]
    for i in range(n):
        for j in range(m+1):M[i][i+j]=fd.get(m-j,{})
    for i in range(m):
        for j in range(n+1):M[n+i][i+j]=gd.get(n-j,{})
    return M,fd,gd,m,n
def check_dual(M,rec,kind):
    N=len(M);u,v,sigma=rec['row_potential'],rec['column_potential'],rec['assignment']
    assert len(u)==len(v)==len(sigma)==N and sorted(sigma)==list(range(N))
    assert sum(u)+sum(v)==rec['value'];attained=0
    for i in range(N):
        for j in range(N):
            if M[i][j]:assert u[i]+v[j]>=(max(M[i][j]) if kind=='degree' else -min(M[i][j]))
        assert M[i][sigma[i]]
        attained+=max(M[i][sigma[i]]) if kind=='degree' else -min(M[i][sigma[i]])
    assert attained==rec['value']
def kernel(prefix,M,rec):
    cert=load(b/(prefix+'_valuation_0_1_factor.json'))
    assert cert['prime']==0 and cert['attained'] and cert['initial'] is None
    N=len(M);limit=cert['order'];dual=rec['bounds']['valuation_lower_negative']
    u,v=dual['row_potential'],dual['column_potential']
    A=[fmpq_mat([[M[i][j].get(k-u[i]-v[j],0) for j in range(N)] for i in range(N)]) for k in range(limit+1)]
    residual={i:fmpq_mat(N,0) for i in range(limit+1)};oldk=0;free=[]
    for order,step in enumerate(cert['steps']):
        assert step['order']==order and step['old_nullity']==oldk
        B=fmpq_mat(sum((load(p) for p in step['matrix_chunks']),[]));k=B.ncols()
        assert B.nrows()==oldk+N and k==step['nullity']
        local=step['free_rows'];assert len(local)==len(set(local))==k
        assert all(B[i,j]==int(r==j) for r,i in enumerate(local) for j in range(k))
        R=residual.pop(order)
        W=fmpq_mat([[R[i,j] for j in range(oldk)]+[A[0][i,j] for j in range(N)] for i in range(N)])
        assert W*B==fmpq_mat(N,k)
        top=fmpq_mat([[B[i,j] for j in range(k)] for i in range(oldk)]) if oldk else fmpq_mat(0,k)
        bottom=fmpq_mat([[B[oldk+i,j] for j in range(k)] for i in range(N)])
        for ell in range(order+1,limit+1):residual[ell]=residual[ell]*top+A[ell-order]*bottom
        choices=free+list(range(order*N,(order+1)*N));free=[choices[j] for j in local];oldk=k
    assert order==limit and oldk==cert['nullity']==cert['target'] and free==cert['free_coordinates']
    return oldk
def to_mod(c):return int(c.numerator)%prime*pow(int(c.denominator),-1,prime)%prime
def record_mod(rec):
    f=fmpq_mpoly(rec['normalized_resultant'],D);cs=[0]*(int(f.degrees()[1])+1)
    for m,c in f.to_dict().items():assert not m[0] and not m[2];cs[int(m[1])]=to_mod(c)
    return nmod_poly(cs,prime)*nmod_poly([0,1],prime)**rec['mod_valuation']
R13=nmod_poly(load(b/'resume_generic_E0_mod_13_p32003.json')['raw_resultant_ascending'],prime)
kernel_checks=[]
for suffix,s,kernel_needed in [('0',fmpq(0),True),('1',fmpq(1),True),('1d3',fmpq(1,3),False)]:
    prefix='resume_generic_coord_E0r13_shift'+suffix
    rec=load(b/(prefix+'_mod_resultant_0_1_p32003.json'));polys=[];scales=[]
    for tag,idx in [('0',1),('1',3)]:
        saved=load(b/(prefix+'_minor_'+tag+'.json.gz'));p=fmpq_mpoly(saved['resultant'],D)
        assert all(not m[0] for m in p.monoms())
        f=C.from_dict({(int(m[2]),int(m[1])):c for m,c in p.to_dict().items()})
        scale=fmpq(saved['integer_multiplier']);assert scale and f==scale*shift_y(fs[idx],s)
        polys.append(f);scales.append(scale)
    M,fd,gd,m,n=matrix_entries(*polys);assert rec['bounds']['w_degrees']==[m,n]
    check_dual(M,rec['bounds']['degree_upper'],'degree')
    check_dual(M,rec['bounds']['valuation_lower_negative'],'valuation')
    if not s:assert rec['bounds']['degree_upper']['value']==R13.degree()==1506
    expected=nmod_poly([],prime);lin=nmod_poly([to_mod(s),1],prime)
    for c in reversed(R13.coeffs()):expected=expected*lin+int(c)
    expected*=to_mod(scales[0]**n*scales[1]**m)
    assert record_mod(rec)==expected
    k=kernel(prefix,M,rec) if kernel_needed else 0
    bound=-rec['bounds']['valuation_lower_negative']['value']+k
    assert bound==rec['mod_valuation']
    kernel_checks.append({'prefix':prefix,'shift':str(s),'columns':k,'valuation':bound})
    print('EXACT_LOCAL_KERNEL_PASS',prefix,k,bound,time.time()-t,flush=True)
# Complete raw degree grids; scalar determinants preserve formal degrees
# at specialized leading-coefficient drops. No polynomial resultant call.
proof=load(b/'resume_generic_coord_E0bezout.json.gz');assert len(proof['selected'])==2
chosen=proof['selected'][1];assert chosen['kind']=='new' and chosen['new_minor']==0 and chosen['old_minor']==1
projection=next(r for r in extra['minors'][0]['projection_records'] if r['old_minor']==1)
Rnew=nmod_poly(projection['raw_mod_ascending'],prime);grids=[]
for name,f,g,R in [('13',fs[1],fs[3],R13),('1_new2345',fs[1],new[0],Rnew)]:
    M,fd,gd,m,n=matrix_entries(f,g)
    bound=m*int(g.degrees()[1])+n*int(f.degrees()[1])
    assert R.degree()<=bound<prime
    fp=[nmod_poly([to_mod(fd.get(j,{}).get(k,fmpq(0))) for k in range(max(fd.get(j,{}),default=0)+1)],prime) for j in range(m,-1,-1)]
    gp=[nmod_poly([to_mod(gd.get(j,{}).get(k,fmpq(0))) for k in range(max(gd.get(j,{}),default=0)+1)],prime) for j in range(n,-1,-1)]
    for value in range(bound+1):
        fv=[int(p(value)) for p in fp];gv=[int(p(value)) for p in gp]
        mat=[[0]*i+fv+[0]*(n-i-1) for i in range(n)]+[[0]*i+gv+[0]*(m-i-1) for i in range(m)]
        assert int(nmod_mat(mat,prime).det())==int(R(value)),(name,value)
    grids.append({'pair':name,'raw_degree_bound':bound,'points':bound+1,'resultant_degree':R.degree()})
    print('COMPLETE_SCALAR_DETERMINANT_GRID_PASS',name,bound+1,time.time()-t,flush=True)
factor=nmod_poly([0,1],prime)**238*nmod_poly([-1,1],prime)**69*nmod_poly([-1,3],prime)**3
H,rem=divmod(R13,factor);assert not rem and H.degree()==1196
saved=[nmod_poly(cs,prime) for cs in proof['polynomials_mod']]
assert saved==[H,Rnew]
bez=[nmod_poly(cs,prime) for cs in proof['bezout_mod']]
assert sum((u*f for u,f in zip(bez,saved)),nmod_poly([],prime))==1
print('EXPLICIT_MODULAR_BEZOUT_PASS',time.time()-t,flush=True)
runpy.run_path('swarm/X30/resume_generic_E0_main_boundary.py',run_name='__main__')
boundary=load(b/'resume_generic_E0_main_boundary.json.gz')
assert boundary['verified'] and boundary['independent_fraction_identity_verified']
assert boundary['gcd_ascending']==['0','1'] and boundary['guard_power']==1
out={'verified':True,'source_module_audit':'resume_generic_audit.json','exact_minor_count':8,
     'degree_bound_R13':1506,'local_kernel_checks':kernel_checks,'modular_grids':grids,
     'normalization':'y^238*(y-1)^69*(3*y-1)^3','quotient_degree':1196,
     'bezout_source':'resume_generic_coord_E0bezout.json.gz','boundary':'resume_generic_E0_main_boundary.json.gz',
     'seconds':time.time()-t,'meaning':'Exact Q exclusion on E=0 and original g0*L nonzero chart'}
blob=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(blob)<1900000
(b/'resume_generic_E0_main_audit.json.gz').write_bytes(blob)
print('EXACT_Q_E0_MAIN_CERTIFICATE_PASS',time.time()-t,flush=True)
