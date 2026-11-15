"""Independent exact certificate audit for the all-eta D1 divisor.

Direct source minors, exact Sylvester/Bareiss first resultants, exact
high/low Toeplitz kernel products and independence, exhaustive modular
determinant interpolation, gcd/Bezout, and exact x=8/3 boundary.
"""
import argparse,gzip,json,time,itertools
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat,fmpq,nmod_poly,nmod_mat
ap=argparse.ArgumentParser();ap.add_argument('--skip-low',action='store_true');args=ap.parse_args()
start=time.time();base=Path('swarm/X30/runs');prime=32003
def load(path):return json.load(gzip.open(path,'rt') if str(path).endswith('.gz') else open(path))
A=fmpq_mpoly_ctx.get(['T','K2','q','y','x'],ordering='lex')
B=fmpq_mpoly_ctx.get(['q','y','x'],ordering='lex');q,y,x=B.gens();zero=B.constant(0)
lines=(base/'scope_exception1_system.ms').read_text().splitlines()
assert lines[:2]==['sat,T,K2,q,y,x','0']
parts=[v.strip() for v in '\n'.join(lines[2:]).split(',')];assert len(parts)==8
Full=fmpq_mpoly_ctx.get(['sat','T','K2','q','y','x'],ordering='lex');sat=Full.gens()[0]
assert fmpq_mpoly(parts[-1],Full)==sat*Full.gens()[-1]*Full.gens()[-2]-1
source=[fmpq_mpoly(v,A) for v in parts[:-1]]
def drop(f,t,k):return B.from_dict({tuple(m[2:]):c for m,c in zip(f.monoms(),f.coeffs()) if m[:2]==(t,k)})
assert all(m[:2]==(0,0) for m in source[0].monoms())
assert all(m[0]+m[1]<=1 for f in source[1:] for m in f.monoms())
F=drop(source[0],0,0);rows=[(drop(f,0,1),drop(f,1,0),drop(f,0,0)) for f in source[1:]]
def coefficient(f,k):return B.from_dict({(0,m[1],m[2]):c for m,c in zip(f.monoms(),f.coeffs()) if m[0]==k})
assert int(F.degrees()[0])==3 and coefficient(F,3)==384*x**2*y**6*(5*y-2)
def bareiss(matrix):
    M=[list(r) for r in matrix];N=len(M);previous=B.constant(1);sign=1
    for k in range(N-1):
        if not M[k][k]:
            j=next(i for i in range(k+1,N) if M[i][k]);M[k],M[j]=M[j],M[k];sign=-sign
        pivot=M[k][k]
        for i in range(k+1,N):
            for j in range(k+1,N):
                qq,rr=divmod(pivot*M[i][j]-M[i][k]*M[k][j],previous)
                assert not rr;M[i][j]=qq
        for i in range(k+1,N):M[i][k]=zero
        previous=pivot
    return sign*M[-1][-1]
G={};first_records=[]
for label in ('012','013','014','023'):
    rec=load(base/('cert_exception1_minor_'+label+'.json.gz'))
    assert rec['triple']==label and fmpq_mpoly(rec['F'],B)==F
    ids=list(map(int,label));det=zero
    for perm in itertools.permutations(range(3)):
        term=B.constant((-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3)))
        for i,j in enumerate(perm):term*=rows[ids[i]][j]
        det+=term
    E=fmpq_mpoly(rec['minor'],B);ex,ey=rec['removed_xy'];content=fmpq(rec['removed_content'])
    assert content and ex>=0 and ey>=0 and det==content*x**ex*y**ey*E
    m=int(F.degrees()[0]);n=int(E.degrees()[0]);fc=[coefficient(F,k) for k in range(m,-1,-1)];ec=[coefficient(E,k) for k in range(n,-1,-1)]
    matrix=[[zero]*i+fc+[zero]*(n-i-1) for i in range(n)]
    matrix += [[zero]*i+ec+[zero]*(m-i-1) for i in range(m)]
    R=bareiss(matrix);g=fmpq_mpoly(rec['resultant'],B)
    ex,ey=rec['resultant_removed_xy'];content=fmpq(rec['resultant_content'])
    restored=content*x**ex*y**ey*g
    assert content and ex>=0 and ey>=0 and (R==restored or R==-restored)
    G[label]=g;first_records.append({'triple':label,'Sylvester_dimension':m+n,'restored_sign':1 if R==restored else -1})
    print('SOURCE_FIRST_RESULTANT_PASS',label,'seconds',time.time()-start,flush=True)

def coeffs(f):
    result={}
    for m,c in zip(f.monoms(),f.coeffs()):
        assert m[0]==0 and c.denominator==1
        result.setdefault(int(m[1]),{})[int(m[2])]=int(c)
    return result
def polynomial_mod_x(f):
    d=coeffs(f);assert set(d)<=set([0]);d=d.get(0,{})
    return nmod_poly([d.get(i,0)%prime for i in range(max(d,default=0)+1)],prime)
def verify_kernel(entries,metadata,potentials,low=False):
    N=len(entries);order=metadata['order'];D=N*(order+1)
    assert D==metadata['dimension'];u=potentials['row_potential'];v=potentials['column_potential']
    if 'nullspace_chunks' in metadata:
        data=[]
        for path in metadata['nullspace_chunks']:data.extend(load(path))
    else:data=metadata['nullspace']
    V=fmpq_mat(data);k=V.ncols();free=metadata['free_coordinates'];del data
    assert V.nrows()==D and k==metadata['nullity']==len(free) and len(set(free))==k
    assert all(V[free[i],j]==int(i==j) for i in range(k) for j in range(k))
    T=fmpq_mat(D,D)
    for bi in range(order+1):
        for bj in range(bi+1):
            ell=bi-bj
            for i in range(N):
                for j in range(N):
                    power=ell-u[i]-v[j] if low else u[i]+v[j]-ell
                    value=entries[i][j].get(power,0)
                    if value:T[bi*N+i,bj*N+j]=value
    print('KERNEL_MATRIX_READY',('low' if low else 'high'),D,k,'seconds',time.time()-start,flush=True)
    assert T*V==fmpq_mat(D,k)
    return k

records=[];H=[]
for label in ('013','014','023'):
    pair='012_'+label;rec=load(base/('cert_exception1_mod_resultant_'+pair+'_p32003.json'))
    assert rec['prime']==prime and rec['pairs']==['012',label]
    fd,gd=[coeffs(G[v]) for v in rec['pairs']];m,n=max(fd),max(gd);N=m+n
    assert [m,n]==rec['bounds']['w_degrees']
    entries=[[{} for j in range(N)] for i in range(N)]
    for i in range(n):
        for j in range(m+1):entries[i][i+j]=fd.get(m-j,{})
    for i in range(m):
        for j in range(n+1):entries[n+i][i+j]=gd.get(n-j,{})
    for name,sign in (('degree_upper',1),('valuation_lower_negative',-1)):
        dual=rec['bounds'][name];u=dual['row_potential'];v=dual['column_potential'];sigma=dual['assignment']
        assert len(u)==len(v)==len(sigma)==N and sorted(sigma)==list(range(N))
        assert sum(u)+sum(v)==dual['value'];selected=0
        for i in range(N):
            for j in range(N):
                if entries[i][j]:assert u[i]+v[j]>=(max(entries[i][j]) if sign==1 else -min(entries[i][j]))
            assert entries[i][sigma[i]]
            selected+=max(entries[i][sigma[i]]) if sign==1 else -min(entries[i][sigma[i]])
        assert selected==dual['value']
    high=load(base/('cert_exception1_degree_toeplitz_'+pair+'.json.gz'))
    assert high['pairs']==rec['pairs']
    k=verify_kernel(entries,high,rec['bounds']['degree_upper'])
    degree=rec['bounds']['degree_upper']['value']-k
    assert degree==high['refined_degree_upper']==rec['mod_degree']
    lower=-rec['bounds']['valuation_lower_negative']['value'];lowk=None
    if label=='013' and not args.skip_low:
        low=load(base/('cert_exception1_valuation_toeplitz_'+pair+'.json.gz'))
        assert low['pairs']==rec['pairs']
        lowk=verify_kernel(entries,low,rec['bounds']['valuation_lower_negative'],True)
        lower+=lowk
        assert lower==low['refined_valuation_lower']==rec['mod_valuation']==597
        print('LOW_VALUATION_KERNEL_PASS',lower,'seconds',time.time()-start,flush=True)
    fq=[nmod_poly([fd.get(j,{}).get(i,0)%prime for i in range(max(fd.get(j,{}),default=0)+1)],prime) for j in range(m,-1,-1)]
    gq=[nmod_poly([gd.get(j,{}).get(i,0)%prime for i in range(max(gd.get(j,{}),default=0)+1)],prime) for j in range(n,-1,-1)]
    assert fq[0] and gq[0]
    normalized=polynomial_mod_x(fmpq_mpoly(rec['normalized_resultant'],B))
    assert normalized[0]!=0
    R=normalized*nmod_poly([0,1],prime)**rec['mod_valuation']
    assert R.degree()==degree and degree<prime
    for value in range(degree+1):
        fv=[int(f(value)) for f in fq];gv=[int(g(value)) for g in gq]
        matrix=[[0]*i+fv+[0]*(n-i-1) for i in range(n)]
        matrix += [[0]*i+gv+[0]*(m-i-1) for i in range(m)]
        assert int(nmod_mat(matrix,prime).det())==int(R(value)),(pair,value)
    H.append(normalized if label=='013' else R)
    records.append({'pair':pair,'degree':degree,'grid_points':degree+1,'high_kernel_columns':k,
                    'valuation_lower':lower,'low_kernel_columns':lowk,'y_degrees_preserved':[m,n]})
    print('MODULAR_RESULTANT_GRID_PASS',pair,'seconds',time.time()-start,flush=True)

g,u,v=H[0].xgcd(H[1]);h,a,b=g.xgcd(H[2]);mult=[a*u,a*v,b]
expected=nmod_poly([(-8*pow(3,-1,prime))%prime,1],prime)
assert h==expected and sum((m*f for m,f in zip(mult,H)),nmod_poly([],prime))==expected
boundary=load(base/'cert_exception1_boundary.json');assert boundary['prime']==prime
assert boundary['pairs']==list(G) and fmpq(boundary['x0'])==fmpq(8,3)
x0=fmpq(8,3);special=[]
for label,f in G.items():
    d={}
    for m,c in zip(f.monoms(),f.coeffs()):
        key=(0,m[1],0);d[key]=d.get(key,fmpq(0))+c*x0**m[2]
    p=B.from_dict(d)
    assert sum(c for m,c in zip(p.monoms(),p.coeffs()) if m[1]==0)==0
    special.append(p)
assert boundary['at_x0_y0']==['0']*4
boundary_mod=[];boundary_scalars=[]
for f,coefficients in zip(special[:2],boundary['primitive_special_quotients_ascending']):
    original,rem=divmod(f,y);assert not rem
    primitive=sum((B.constant(c)*y**i for i,c in enumerate(coefficients)),zero)
    scalar=original.leading_coefficient()/primitive.leading_coefficient()
    assert scalar and original==scalar*primitive
    modular=nmod_poly(coefficients,prime)
    assert modular.degree()==primitive.degrees()[1]
    boundary_mod.append(modular);boundary_scalars.append(str(scalar))
assert [f.degree() for f in boundary_mod]==boundary['special_degrees']==[34,39]
ub,vb=[nmod_poly(v,prime) for v in boundary['bezout_ascending']]
assert ub*boundary_mod[0]+vb*boundary_mod[1]==nmod_poly([1],prime)
out={'verified':not args.skip_low,'low_kernel_skipped':args.skip_low,'prime':prime,'source_first_resultants':first_records,
     'projection_certificates':records,'projection_gcd':'x-8/3',
     'projection_bezout_ascending':[[int(c) for c in f] for f in mult],
     'boundary_quotient_scalars':boundary_scalars,'boundary_degrees':[f.degree() for f in boundary_mod],
     'meaning':'exact Q unit ideal for w=2y-1 chart with sole guard x*y!=0' if not args.skip_low else 'partial audit only: low valuation kernel not checked',
     'seconds':time.time()-start}
filename='audit_exception1_certificate_partial.json' if args.skip_low else 'audit_exception1_certificate.json'
(base/filename).write_text(json.dumps(out,indent=2)+'\n')
print('EXACT_EXCEPTION1_CERTIFICATE_PASS' if not args.skip_low else 'PARTIAL_EXCEPTION1_PASS',out['seconds'],flush=True)
