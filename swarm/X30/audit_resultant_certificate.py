"""Independent exact audit of the compact eta=-1 resultant certificate.

First resultants: independently assembled Sylvester matrices and fraction-
free determinant. Second resultants: check every value on a grid larger
than the rigorously certified degree, using scalar finite-field matrix
determinants. Degree certificates: exact dual inequalities and independent
Toeplitz-kernel products; no numerical rank is used.
"""
import gzip,json,time,hashlib,itertools
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat,nmod_poly,nmod_mat
base=Path('swarm/X30/runs');start=time.time();prime=32003
A=fmpq_mpoly_ctx.get(['h','P','x','w'],ordering='lex')
C=fmpq_mpoly_ctx.get(['P','x','w'],ordering='lex');P,x,w=C.gens()
text=Path('swarm/X28/runs/circular_parametric_linear_reduced.sing').read_text()
parts=text.split('ideal I=',1)[1].split(';',1)[0].split(',')
assert parts[-1].strip()=='sat*x*w*(w-1)-1'
original=[fmpq_mpoly(v.strip(),A) for v in parts[:-1]]
def drop(f,k):return C.from_dict({tuple(m[1:]):c for m,c in zip(f.monoms(),f.coeffs()) if m[0]==k})
assert all(m[0]==0 for m in original[0].monoms())
assert all(m[0]<=1 for f in original[1:] for m in f.monoms())
F=drop(original[0],0);rows=[(drop(f,1),drop(f,0)) for f in original[1:]]
def coefficient(f,k):return C.from_dict({(0,m[1],m[2]):c for m,c in zip(f.monoms(),f.coeffs()) if m[0]==k})
assert F.degrees()[0]==3 and coefficient(F,3)==9*w**3
def proportional(f,g):
    assert f and g
    c=f.leading_coefficient()/g.leading_coefficient()
    assert f==c*g
    return str(c)
def bareiss(M):
    M=[list(r) for r in M];N=len(M);previous=C.constant(1);sign=1
    for k in range(N-1):
        if not M[k][k]:
            j=next(i for i in range(k+1,N) if M[i][k]);M[k],M[j]=M[j],M[k];sign=-sign
        pivot=M[k][k]
        for i in range(k+1,N):
            for j in range(k+1,N):
                q,r=divmod(pivot*M[i][j]-M[i][k]*M[k][j],previous)
                assert not r;M[i][j]=q
        for i in range(k+1,N):M[i][k]=C.constant(0)
        previous=pivot
    return sign*M[-1][-1]
G={};stage1=[]
for pair in ('01','02','03','12'):
    rec=json.load(open(base/('cert_resultant_P_'+pair+'.json')))
    i,j=map(int,pair);aa,bb=rows[i];cc,dd=rows[j]
    E0=aa*dd-cc*bb;E=E0;quot=C.constant(0);power=0
    for k in range(int(E.degrees()[0]),2,-1):
        ck=coefficient(E,k);quot=9*w**3*quot+ck*P**(k-3)
        E=9*w**3*E-ck*P**(k-3)*F;power+=1
    assert (9*w**3)**power*E0==quot*F+E
    exported=fmpq_mpoly(rec['E'],C);unit=C.constant(1)
    for u,e in zip((x,w,w-1),rec['E_removed_units']):unit*=u**e
    ce=proportional(E,unit*exported)
    m=int(F.degrees()[0]);n=int(exported.degrees()[0])
    fc=[coefficient(F,k) for k in range(m,-1,-1)]
    ec=[coefficient(exported,k) for k in range(n,-1,-1)]
    zero=C.constant(0)
    matrix=[[zero]*i+fc+[zero]*(n-i-1) for i in range(n)]
    matrix += [[zero]*i+ec+[zero]*(m-i-1) for i in range(m)]
    resultant=bareiss(matrix)
    g=fmpq_mpoly(rec['resultant'],C);unit=C.constant(1)
    for u,e in zip((x,w,w-1),rec['resultant_removed_units']):unit*=u**e
    cr=proportional(resultant,unit*g);G[pair]=g
    stage1.append({'pair':pair,'prem_scalar':ce,'resultant_scalar':cr})
    print('FIRST_RESULTANT_PASS',pair,'seconds',time.time()-start,flush=True)

def coeffs(f):
    ans={}
    for m,c in zip(f.monoms(),f.coeffs()):
        assert m[0]==0 and c.denominator==1
        ans.setdefault(int(m[2]),{})[int(m[1])]=int(c)
    return ans
def modpoly(f):
    cc=coeffs(f);assert set(cc)<=set([0]);a=cc.get(0,{})
    return nmod_poly([a.get(i,0)%prime for i in range(max(a,default=0)+1)],prime)
records=[];rawmod=[]
for pair in ('01_02','01_03','01_12'):
    rec=json.load(open(base/('cert_mod_resultant_'+pair+'_p32003.json')))
    kernel=json.load(gzip.open(base/('cert_degree_toeplitz_'+pair+'.json.gz'),'rt'))
    assert rec['prime']==prime and kernel['pairs']==rec['pairs']
    f,g=[G[v] for v in rec['pairs']];fd,gd=coeffs(f),coeffs(g)
    m,n=max(fd),max(gd);N=m+n
    assert [m,n]==rec['bounds']['w_degrees']
    # Each entry is represented by its exact x-coefficient dictionary.
    entries=[[{} for j in range(N)] for i in range(N)]
    for i in range(n):
        for j in range(m+1):entries[i][i+j]=fd.get(m-j,{})
    for i in range(m):
        for j in range(n+1):entries[n+i][i+j]=gd.get(n-j,{})
    for key,sign in (('degree_upper',1),('valuation_lower_negative',-1)):
        cert=rec['bounds'][key];u=cert['row_potential'];v=cert['column_potential'];sigma=cert['assignment']
        assert len(u)==len(v)==len(sigma)==N and sorted(sigma)==list(range(N))
        assert sum(u)+sum(v)==cert['value']
        selected=0
        for i in range(N):
            for j in range(N):
                if not entries[i][j]:continue
                weight=max(entries[i][j]) if sign==1 else -min(entries[i][j])
                assert u[i]+v[j]>=weight
            assert entries[i][sigma[i]]
            selected+=max(entries[i][sigma[i]]) if sign==1 else -min(entries[i][sigma[i]])
        assert selected==cert['value']
    upper=rec['bounds']['degree_upper'];u=upper['row_potential'];v=upper['column_potential']
    order=kernel['order'];D=N*(order+1);assert D==kernel['dimension']
    V=fmpq_mat(kernel['nullspace']);k=V.ncols();free=kernel['free_coordinates']
    assert V.nrows()==D and k==kernel['nullity']==len(free)
    assert all(V[free[i],j]==int(i==j) for i in range(k) for j in range(k))
    Toe=fmpq_mat(D,D)
    for bi in range(order+1):
        for bj in range(bi+1):
            ell=bi-bj
            for i in range(N):
                for j in range(N):
                    value=entries[i][j].get(u[i]+v[j]-ell,0)
                    if value:Toe[bi*N+i,bj*N+j]=value
    assert Toe*V==fmpq_mat(D,k)
    refined=upper['value']-k
    assert refined==kernel['refined_degree_upper']==rec['mod_degree']
    print('DEGREE_KERNEL_PASS',pair,'dimension',D,'independent_kernel',k,'bound',refined,flush=True)
    # Independent determinant values at enough distinct field points certify
    # the entire stored modular resultant polynomial, not just random checks.
    fq=[nmod_poly([fd.get(j,{}).get(i,0)%prime for i in range(max(fd.get(j,{}),default=0)+1)],prime) for j in range(m,-1,-1)]
    gq=[nmod_poly([gd.get(j,{}).get(i,0)%prime for i in range(max(gd.get(j,{}),default=0)+1)],prime) for j in range(n,-1,-1)]
    assert fq[0] and gq[0],'w degree dropped modulo prime'
    H=modpoly(fmpq_mpoly(rec['normalized_resultant'],C))
    Rmod=H*nmod_poly([0,1],prime)**rec['mod_valuation']
    assert Rmod.degree()==refined and refined<prime
    for value in range(refined+1):
        fvalues=[int(v(value)) for v in fq];gvalues=[int(v(value)) for v in gq]
        mat=[[0]*i+fvalues+[0]*(n-i-1) for i in range(n)]
        mat += [[0]*i+gvalues+[0]*(m-i-1) for i in range(m)]
        assert int(nmod_mat(mat,prime).det())==int(Rmod(value)),(pair,value)
    lower=-rec['bounds']['valuation_lower_negative']['value']
    if pair=='01_02':
        assert lower==rec['mod_valuation']==600
        assert H[0]!=0
        rawmod.append(H)
    else:rawmod.append(Rmod)
    records.append({'pair':pair,'degree':refined,'valuation_lower':lower,'kernel_columns':k,
                    'grid_points':refined+1,'w_degrees_preserved':[m,n]})
    print('MODULAR_RESULTANT_GRID_PASS',pair,'points',refined+1,'seconds',time.time()-start,flush=True)

g,u,v=rawmod[0].xgcd(rawmod[1]);h,a,b=g.xgcd(rawmod[2]);one=nmod_poly([1],prime)
assert h==one
mult=[a*u,a*v,b]
assert sum((m*f for m,f in zip(mult,rawmod)),nmod_poly([],prime))==one
out={'verified':True,'prime':prime,'stage1':stage1,'degree_certificates':records,
     'modular_bezout_ascending':[[int(c) for c in f] for f in mult],
     'meaning':'exact characteristic-zero coprimality of (Res01_02/x^600,Res01_03,Res01_12), hence generic eta=-1 inconsistency',
     'seconds':time.time()-start}
Path(base/'audit_resultant_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('EXACT_Q_CERTIFICATE_PASS',out['seconds'],'seconds',flush=True)
