"""Independent certificate for D2: one preserved projection degree suffices.

No producer imports. Source minors and first resultants are reconstructed by
signed determinants and Sylvester/Bareiss. Final projections are checked on
complete degree-bound grids. Exact transition-kernel and boundary identities
are verified. Output is a characteristic-zero certificate, not solver evidence.
"""
import gzip, itertools, json, math, time
from pathlib import Path
from flint import fmpq, fmpq_mat, fmpq_mpoly, fmpq_mpoly_ctx, nmod_mat, nmod_poly

start=time.time(); base=Path('swarm/X30/runs'); prime=32003
def load(p): return json.load(gzip.open(p,'rt') if str(p).endswith(('.gz','.pkl')) else open(p))
def rows(paths): return sum((load(p) for p in paths),[])
C=fmpq_mpoly_ctx.get(['K','p','y','x'],ordering='lex'); K,p,y,x=C.gens(); zero=C.constant(0)
A=fmpq_mpoly_ctx.get(['T','K2','K','p','y','x'],ordering='lex')
Full=fmpq_mpoly_ctx.get(['sat','T','K2','K','p','y','x'],ordering='lex')
lines=(base/'scope_exception2_system.ms').read_text().splitlines()
assert lines[:2]==['sat,T,K2,K,p,y,x','0']
parts=[s.strip() for s in '\n'.join(lines[2:]).split(',')]; assert len(parts)==9
assert fmpq_mpoly(parts[-1],Full)==Full.gens()[0]*Full.gens()[-1]*Full.gens()[-2]-1
raw=[fmpq_mpoly(s,A) for s in parts[:-1]]
assert all(m[:2]==(0,0) for f in raw[:2] for m in f.monoms())
assert all(m[0]+m[1]<=1 for f in raw[2:] for m in f.monoms())
def drop(f,t,k): return C.from_dict({tuple(m[2:]):c for m,c in zip(f.monoms(),f.coeffs()) if m[:2]==(t,k)})
F,H=[drop(f,0,0) for f in raw[:2]]
geom=[(drop(f,0,1),drop(f,1,0),drop(f,0,0)) for f in raw[2:]]
def coeff(f,index,k):
    return C.from_dict({tuple(0 if j==index else v for j,v in enumerate(m)):c for m,c in zip(f.monoms(),f.coeffs()) if m[index]==k})
def bareiss(M):
    M=[r[:] for r in M]; N=len(M); old=C.constant(1); sign=1
    for k in range(N-1):
        if not M[k][k]:
            j=next(i for i in range(k+1,N) if M[i][k]); M[k],M[j]=M[j],M[k]; sign=-sign
        pivot=M[k][k]
        for i in range(k+1,N):
            for j in range(k+1,N):
                q,r=divmod(pivot*M[i][j]-M[i][k]*M[k][j],old); assert not r; M[i][j]=q
        for i in range(k+1,N): M[i][k]=zero
        old=pivot
    return sign*M[-1][-1]
def resultant(f,g,index):
    m,n=int(f.degrees()[index]),int(g.degrees()[index])
    fc=[coeff(f,index,k) for k in range(m,-1,-1)]; gc=[coeff(g,index,k) for k in range(n,-1,-1)]
    return bareiss([[zero]*i+fc+[zero]*(n-i-1) for i in range(n)] + [[zero]*i+gc+[zero]*(m-i-1) for i in range(m)])
def proportional(a,b):
    assert a and b; c=a.leading_coefficient()/b.leading_coefficient(); assert a==c*b; return c

G={}; E={}; exact_records=[]
for tag in ['012','013','014','023']:
    d=load(base/('cert_exception2_minor_'+tag+'.json.gz'))
    assert fmpq_mpoly(d['F'],C)==F and fmpq_mpoly(d['H'],C)==H
    ids=list(map(int,tag)); minor=zero
    for perm in itertools.permutations(range(3)):
        v=C.constant((-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3)))
        for i,j in enumerate(perm): v*=geom[ids[i]][j]
        minor+=v
    ex,ey=d['removed_xy']; assert min(ex,ey)>=0
    E[tag]=fmpq_mpoly(d['minor'],C)
    assert minor==fmpq(d['removed_content'])*x**ex*y**ey*E[tag]
    R=resultant(H,E[tag],0); ex,ey=d['resultantK_removed_xy']; Rstored=fmpq_mpoly(d['resultantK'],C)
    assert min(ex,ey)>=0 and R==fmpq(d['resultantK_content'])*x**ex*y**ey*Rstored
    R=resultant(F,Rstored,1); ex,ey=d['resultant_removed_xy']; old=fmpq_mpoly(d['resultant'],C)
    assert min(ex,ey)>=0 and R==fmpq(d['resultant_content'])*x**ex*y**ey*old
    clean=load(base/('cert_exception2_clean_'+tag+'.json.gz')); G[tag]=fmpq_mpoly(clean['resultant'],C)
    assert clean['removed_y_minus_one']>=0 and old==(y-1)**clean['removed_y_minus_one']*G[tag]
    exact_records.append({'tag':tag,'degrees':list(map(int,G[tag].degrees()))})
    print('SOURCE_RESULTANTS_PASS',tag,time.time()-start,flush=True)
d=load(base/'cert_exception2_clean_pair012_013.json.gz'); tag='pair012_013'
R=resultant(E['012'],E['013'],0); Rstored=fmpq_mpoly(d['resultantK'],C); ex,ey,ey1=d['resultantK_removed']; assert min(ex,ey,ey1)>=0
proportional(R,x**ex*y**ey*(y-1)**ey1*Rstored)
R=resultant(F,Rstored,1); G[tag]=fmpq_mpoly(d['resultant'],C); ex,ey,ey1=d['resultant_removed']; assert min(ex,ey,ey1)>=0
proportional(R,x**ex*y**ey*(y-1)**ey1*G[tag]); print('PAIR_SOURCE_RESULTANTS_PASS',time.time()-start,flush=True)

def xycoeff(f):
    d={}
    for m,c in zip(f.monoms(),f.coeffs()):
        assert m[:2]==(0,0) and c.denominator==1
        d.setdefault(int(m[2]),{})[int(m[3])]=int(c)
    return d
def entries(rec):
    fd,gd=[xycoeff(G[t]) for t in rec['pairs']]; m,n=max(fd),max(gd); N=m+n
    assert rec['bounds']['w_degrees']==[m,n]
    M=[[{} for j in range(N)] for i in range(N)]
    for i in range(n):
        for j in range(m+1): M[i][i+j]=fd.get(m-j,{})
    for i in range(m):
        for j in range(n+1): M[n+i][i+j]=gd.get(n-j,{})
    for name,sgn in [('degree_upper',1),('valuation_lower_negative',-1)]:
        r=rec['bounds'][name]; u,v,sigma=r['row_potential'],r['column_potential'],r['assignment']
        assert len(u)==len(v)==len(sigma)==N and sorted(sigma)==list(range(N)); assert sum(u)+sum(v)==r['value']
        selected=0
        for i in range(N):
            for j in range(N):
                if M[i][j]: assert u[i]+v[j]>=(max(M[i][j]) if sgn==1 else -min(M[i][j]))
            assert M[i][sigma[i]]; selected+=(max(M[i][sigma[i]]) if sgn==1 else -min(M[i][sigma[i]]))
        assert selected==r['value']
    return M,fd,gd,m,n

def kernel(rec,M,kind):
    path=base/('resume_d2_'+kind+'_kernel.json')
    if not path.exists(): path=base/('cert_exception2_'+kind+'_012_013_factor.json')
    d=load(path); assert d['attained'] and d['prime']==0
    N=len(M); limit=d['order']; key='valuation_lower_negative' if kind=='valuation' else 'degree_upper'
    u,v=rec['bounds'][key]['row_potential'],rec['bounds'][key]['column_potential']; As=[]
    for k in range(limit+1):
        As.append(fmpq_mat([[M[i][j].get(k-u[i]-v[j] if kind=='valuation' else u[i]+v[j]-k,0) for j in range(N)] for i in range(N)]))
    oldk=0; m0=-1; residuals={ell:fmpq_mat(N,0) for ell in range(limit+1)}; free=[]
    initial=None
    if d['initial']:
        ini=load(d['initial']); V=fmpq_mat(ini.get('nullspace') or rows(ini['nullspace_chunks'])); m0=ini['order']; oldk=V.ncols(); free=ini['free_coordinates']
        assert V.nrows()==N*(m0+1) and oldk==len(free)==ini['nullity']
        assert all(V[i,j]==int(k==j) for k,i in enumerate(free) for j in range(oldk))
        blocks=[fmpq_mat([[V[k*N+i,j] for j in range(oldk)] for i in range(N)]) for k in range(m0+1)]
        for ell in range(limit+1):
            R=fmpq_mat(N,oldk)
            for j in range(min(ell,m0)+1): R+=As[ell-j]*blocks[j]
            if ell<=m0: assert R==fmpq_mat(N,oldk)
            else: residuals[ell]=R
        # Publish every initial kernel chunk under a nonignored extension.
        initial=dict(ini); published=[]
        for i,pth in enumerate(ini.get('nullspace_chunks',[])):
            dest=base/('resume_d2_high_initial_'+str(i)+'.json.gz')
            if Path(pth)!=dest: dest.write_bytes(Path(pth).read_bytes())
            published.append(str(dest))
        if published: initial['nullspace_chunks']=published
        initial_path=base/'resume_d2_high_initial.json'; initial_path.write_text(json.dumps(initial,indent=2)); initial=str(initial_path)
        print('INITIAL_KERNEL_PASS',kind,m0,oldk,time.time()-start,flush=True)
    for step in d['steps']:
        order=step['order']; assert order==m0+1 and step['old_nullity']==oldk
        B=fmpq_mat(rows(step['matrix_chunks'])); k=B.ncols(); assert B.nrows()==oldk+N and k==step['nullity']
        localfree=step['free_rows']; assert len(localfree)==k and len(set(localfree))==k
        assert all(B[i,j]==int(r==j) for r,i in enumerate(localfree) for j in range(k))
        R=residuals.pop(order)
        W=fmpq_mat([[R[i,j] for j in range(oldk)]+[As[0][i,j] for j in range(N)] for i in range(N)])
        assert W*B==fmpq_mat(N,k)
        top=fmpq_mat([[B[i,j] for j in range(k)] for i in range(oldk)]) if oldk else fmpq_mat(0,k)
        bottom=fmpq_mat([[B[oldk+i,j] for j in range(k)] for i in range(N)])
        for ell in range(order+1,limit+1): residuals[ell]=residuals[ell]*top+As[ell-order]*bottom
        choices=free+list(range(order*N,(order+1)*N)); free=[choices[i] for i in localfree]
        oldk=k; m0=order
    assert oldk==d['nullity']==d['target'] and free==d['free_coordinates']
    published=dict(d); published['initial']=initial
    (base/('resume_d2_'+kind+'_kernel.json')).write_text(json.dumps(published,indent=2))
    return oldk

projections=[]; modular=[]
for tag in ['013','014','023','pair012_013']:
    rec=load(base/('cert_exception2_mod_resultant_012_'+tag+'_p32003.json')); assert rec['prime']==prime and rec['pairs']==['012',tag]
    M,fd,gd,m,n=entries(rec); N=m+n; upper=rec['bounds']['degree_upper']['value']
    if tag=='013':
        high=kernel(rec,M,'degree'); low=kernel(rec,M,'valuation')
        assert upper-high==rec['mod_degree']==1783
        assert -rec['bounds']['valuation_lower_negative']['value']+low==rec['mod_valuation']==516
        print('EXACT_DEGREE_AND_VALUATION_PASS',time.time()-start,flush=True)
    normalized=fmpq_mpoly(rec['normalized_resultant'],C); nd=xycoeff(normalized); assert set(nd)=={0}
    dd=nd[0]; h=nmod_poly([dd.get(j,0) for j in range(max(dd)+1)],prime); assert h[0]
    R=h*nmod_poly([0,1],prime)**rec['mod_valuation']; assert R.degree()==rec['mod_degree'] and R.degree()<=upper<prime
    fp=[nmod_poly([fd.get(j,{}).get(k,0) for k in range(max(fd.get(j,{}),default=0)+1)],prime) for j in range(m,-1,-1)]
    gp=[nmod_poly([gd.get(j,{}).get(k,0) for k in range(max(gd.get(j,{}),default=0)+1)],prime) for j in range(n,-1,-1)]
    assert fp[0] and gp[0]
    # The raw assignment bound, not the observed modular degree, is used here.
    for value in range(upper+1):
        fv=[int(f(value)) for f in fp]; gv=[int(f(value)) for f in gp]
        mat=[[0]*i+fv+[0]*(n-i-1) for i in range(n)]+[[0]*i+gv+[0]*(m-i-1) for i in range(m)]
        assert int(nmod_mat(mat,prime).det())==int(R(value)),(tag,value)
    modular.append(h if tag=='013' else R)
    projections.append({'tag':tag,'bound':upper,'mod_degree':rec['mod_degree'],'grid_checks':upper+1,'preserved_degree':tag=='013'})
    print('MODULAR_PROJECTION_PASS',tag,time.time()-start,flush=True)
g=modular[0]; multipliers=[nmod_poly([1],prime)]
for h in modular[1:]:
    g,a,b=g.xgcd(h); multipliers=[a*v for v in multipliers]+[b]
B=22257*x**3-60112*x**2+64864*x+17664; Bmod=nmod_poly([17664,64864,-60112,22257],prime)
expected=nmod_poly([-8,3],prime)**2*Bmod; expected*=pow(int(expected[expected.degree()]),-1,prime)
assert g==expected and sum((a*f for a,f in zip(multipliers,modular)),nmod_poly([],prime))==expected

# The identified degree-five boundary factor is an exact divisor of every
# projection: B gives a common y=0 root; c=8/3 has multiplicity two.
assert Bmod.degree()==3 and Bmod.factor()[1]==[(Bmod*pow(22257,-1,prime),1)]
def at_x(f,c):
    d={}
    for m,a in zip(f.monoms(),f.coeffs()):
        z=(0,0,m[2],0); d[z]=d.get(z,fmpq(0))+a*c**m[3]
    return C.from_dict(d)
tags=list(G); special={t:at_x(f,fmpq(8,3)) for t,f in G.items()}
valuations={t:min(int(m[2]) for m in f.monoms()) for t,f in special.items()}
assert all(valuations[t]>=2 for t in ['012','013','014','pair012_013']) and valuations['023']==1
assert coeff(G['012'],2,0)%(3*x-8)**2==0 and coeff(G['012'],2,1)%(3*x-8)==0
assert all(coeff(f,2,0)%B==0 for f in G.values())
assert Bmod[0] # The other factor has constant term -8: neither vanishes at x=0.

boundary=load(base/'cert_exception2_boundary_certificate.json.gz'); assert boundary['prime']==prime and fmpq_mpoly(boundary['cubic'],C)==B
linear=boundary['linear_boundary']; polys=[]
for tag,val,cs in zip(linear['tags'],linear['removed_y'],linear['specialized_quotients']):
    assert val>=0 and val==valuations[tag]
    primitive=sum((C.constant(c)*y**i for i,c in enumerate(cs)),zero)
    proportional(special[tag],y**val*primitive)
    h=nmod_poly(cs,prime); assert h.degree()==int(primitive.degrees()[2]); polys.append(h)
u,v=[nmod_poly(cs,prime) for cs in linear['mod_bezout']]; assert u*polys[0]+v*polys[1]==1

def cmod(c): return int(c.numerator)%prime*pow(int(c.denominator)%prime,-1,prime)%prime
z=nmod_poly([],prime); one=nmod_poly([1],prime)
def trim(a):
    while a and not a[-1]: a.pop()
    return a
def add(a,b): return trim([(a[i] if i<len(a) else z)+(b[i] if i<len(b) else z) for i in range(max(len(a),len(b)))])
def mul(a,b):
    out=[z]*max(0,len(a)+len(b)-1)
    for i,c in enumerate(a):
        for j,d in enumerate(b): out[i+j]=(out[i+j]+c*d)%Bmod
    return trim(out)
def decode(a): return [nmod_poly(c,prime) for c in a]
cubic=boundary['cubic_boundary']; cpolys=[]
for tag,val,rem,encoded in zip(cubic['tags'],cubic['removed_y'],cubic['remainders'],cubic['mod_polynomials']):
    quotient,remainder=divmod(G[tag],B); reduced=fmpq_mpoly(rem,C)
    assert val>=1 and remainder==y**val*reduced
    deg=int(reduced.degrees()[2]); result=[]
    for i in range(deg+1):
        f=coeff(reduced,2,i); cs=[0]*3
        for m,c in zip(f.monoms(),f.coeffs()): assert m[3]<3; cs[int(m[3])]=cmod(c)
        result.append(nmod_poly(cs,prime))
    assert result[-1] and result==decode(encoded); cpolys.append(result)
u,v=[decode(a) for a in cubic['mod_bezout']]; assert add(mul(u,cpolys[0]),mul(v,cpolys[1]))==[one]

out={'verified':True,'prime':prime,'source_resultants':exact_records,'projection_audits':projections,
     'single_preserved_projection':'R013/x^516','degree':1267,'gcd':'(3*x-8)^2*(22257*x^3-60112*x^2+64864*x+17664)',
     'projection_bezout':[[int(c) for c in f] for f in multipliers],
     'exact_boundary_y_valuations':valuations,'boundary_quotients_coprime':True,'seconds':time.time()-start,
     'meaning':'D2 chart x*y*(y-1)!=0 excluded over Q; y=1 covered independently'}
(base/'resume_d2_audit.json').write_text(json.dumps(out,indent=2)+'\n')
print('EXACT_D2_CERTIFICATE_PASS',time.time()-start,flush=True)
