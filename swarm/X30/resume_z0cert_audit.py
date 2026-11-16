"""Complete independent exact-Q Z0 certificate replay.

Reuses only the independent source auditor (never a producer). Reconstructs
coordinate/centering identities by polynomial Horner evaluation, checks all
rational transition kernels, certifies modular resultants by complete raw-bound
determinant grids, checks Bezout=1 and exact boundary gcd identities.
"""
import gzip,json,math,runpy,time
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment
from flint import fmpq,fmpq_poly,fmpq_mat,fmpq_mpoly,fmpq_mpoly_ctx,nmod_poly,nmod_mat
start=time.time();base=Path('swarm/X30/runs');prime=32003
def load(p):return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
runpy.run_path('swarm/X30/resume_z0_source_audit.py',run_name='__main__')
C=fmpq_mpoly_ctx.get(['y','a'],ordering='lex');y,a=C.gens();zero=C.constant(0)
Old=fmpq_mpoly_ctx.get(['p','y','x'],ordering='lex');D=fmpq_mpoly_ctx.get(['q','x','y'],ordering='lex')
tags=['012','013','014','023','015','123'];G={};transforms={}
def coefficient(f,index,k):
    return C.from_dict({tuple(0 if j==index else v for j,v in enumerate(m)):c for m,c in zip(f.monoms(),f.coeffs()) if m[index]==k})
def horner(f,index,value):
    out=zero
    for k in range(int(f.degrees()[index]),-1,-1):out=out*value+coefficient(f,index,k)
    return out
for tag in tags:
    source=load(base/('cert_z0_minor_'+tag+'.json.gz'));f=fmpq_mpoly(source['resultant'],Old)
    assert all(m[0]==0 for m in f.monoms());m=int(f.degrees()[2]);cs={}
    for k in range(m+1):cs[k]=C.from_dict({(int(mm[1]),0):c for mm,c in zip(f.monoms(),f.coeffs()) if mm[2]==k})
    value=cs[m]
    for k in range(1,m+1):value=value*y*a+cs[m-k]*(y-1)**k
    rec=load(base/('resume_z0cert_scaled_'+tag+'.json.gz'));g=fmpq_mpoly(rec['resultant'],C)
    assert rec['clear_y_minus_one']==m and rec['removed_guards'][0]==0 and rec['removed_guards'][3:]==[0,0,0]
    ey,ey1=rec['removed_guards'][1:3];scale=fmpq(rec['multiplier']);assert scale
    assert value==g*y**ey*(y-1)**ey1/scale
    G[tag]=g;transforms[tag]={'x_degree':m,'removed_y':ey,'removed_y1':ey1,'scale':str(scale)}
print('EXACT_SCALED_COORDINATES_PASS',time.time()-start,flush=True)

def rename_data(f):
    assert all(m[0]==0 for m in f.monoms())
    return C.from_dict({(int(m[1]),int(m[2])):c for m,c in zip(f.monoms(),f.coeffs())})
def matrix_entries(f,g):
    def columns(f):
        dd={}
        for mon,c in zip(f.monoms(),f.coeffs()):
            assert c.denominator==1
            dd.setdefault(int(mon[1]),{})[int(mon[0])]=int(c)
        return dd
    fd,gd=columns(f),columns(g);m,n=max(fd),max(gd);N=m+n;M=[[{} for j in range(N)] for i in range(N)]
    for i in range(n):
        for j in range(m+1):M[i][i+j]=fd.get(m-j,{})
    for i in range(m):
        for j in range(n+1):M[n+i][i+j]=gd.get(n-j,{})
    return M,fd,gd,m,n
def check_dual(M,r,kind):
    N=len(M);u,v,sigma=r['row_potential'],r['column_potential'],r['assignment'];assert len(u)==len(v)==len(sigma)==N and sorted(sigma)==list(range(N))
    assert sum(u)+sum(v)==r['value'];val=0
    for i in range(N):
        for j in range(N):
            if M[i][j]:assert u[i]+v[j]>=(max(M[i][j]) if kind=='degree' else -min(M[i][j]))
        assert M[i][sigma[i]];val+=max(M[i][sigma[i]]) if kind=='degree' else -min(M[i][sigma[i]])
    assert val==r['value']
def kernel(prefix,kind,M,rec):
    cert=load(base/(prefix+'_'+kind+'_012_013_factor.json'));assert cert['prime']==0 and cert['attained'] and cert['initial'] is None
    N=len(M);limit=cert['order'];key='degree_upper' if kind=='degree' else 'valuation_lower_negative';dual=rec['bounds'][key];u,v=dual['row_potential'],dual['column_potential']
    As=[fmpq_mat([[M[i][j].get(u[i]+v[j]-k if kind=='degree' else k-u[i]-v[j],0) for j in range(N)] for i in range(N)]) for k in range(limit+1)]
    residuals={i:fmpq_mat(N,0) for i in range(limit+1)};oldk=0;free=[]
    for order,step in enumerate(cert['steps']):
        assert step['order']==order and step['old_nullity']==oldk
        data=sum((load(p) for p in step['matrix_chunks']),[]);B=fmpq_mat(data);k=B.ncols();assert B.nrows()==oldk+N and k==step['nullity']
        local=step['free_rows'];assert len(local)==len(set(local))==k
        assert all(B[i,j]==int(r==j) for r,i in enumerate(local) for j in range(k))
        R=residuals.pop(order);W=fmpq_mat([[R[i,j] for j in range(oldk)]+[As[0][i,j] for j in range(N)] for i in range(N)])
        assert W*B==fmpq_mat(N,k)
        top=fmpq_mat([[B[i,j] for j in range(k)] for i in range(oldk)]) if oldk else fmpq_mat(0,k)
        bottom=fmpq_mat([[B[oldk+i,j] for j in range(k)] for i in range(N)])
        for ell in range(order+1,limit+1):residuals[ell]=residuals[ell]*top+As[ell-order]*bottom
        choices=free+list(range(order*N,(order+1)*N));free=[choices[j] for j in local];oldk=k
    assert order==limit and oldk==cert['nullity']==cert['target'] and free==cert['free_coordinates']
    return oldk
def univariate_mod(f,index=0):
    cs=[0]*(int(f.degrees()[index])+1)
    for mon,c in zip(f.monoms(),f.coeffs()):
        assert all(j==index or e==0 for j,e in enumerate(mon));cs[int(mon[index])]=int(c.numerator)%prime*pow(int(c.denominator)%prime,-1,prime)%prime
    return nmod_poly(cs,prime)
def record_mod(rec):
    f=rename_data(fmpq_mpoly(rec['normalized_resultant'],D));return univariate_mod(f)*nmod_poly([0,1],prime)**rec['mod_valuation']
base_rec=load(base/'resume_z0cert_shift0_mod_resultant_012_013_p32003.json');Rbase=record_mod(base_rec)
kernel_records=[]
specs=[('resume_z0cert_shift0',0,fmpq(0),'degree'),('resume_z0cert_shift0_center1d2',0,fmpq(1,2),'valuation'),
       ('resume_z0cert_shift1_center1d3',1,fmpq(1,3),'valuation'),('resume_z0cert_shift3',3,fmpq(0),'valuation'),
       ('resume_z0cert_shiftm2',-2,fmpq(0),None)]
for prefix,shift,center,kind in specs:
    rec=load(base/(prefix+'_mod_resultant_012_013_p32003.json'));polys=[];scalars=[]
    for tag in ['012','013']:
        d=load(base/(prefix+'_minor_'+tag+'.json.gz'));f=rename_data(fmpq_mpoly(d['resultant'],D));value=horner(horner(G[tag],0,y+shift),1,a+center)
        scalar=fmpq(d.get('integer_multiplier','1'));assert scalar and f==scalar*value;polys.append(f);scalars.append(scalar)
    M,fd,gd,m,n=matrix_entries(*polys);assert rec['bounds']['w_degrees']==[m,n]
    check_dual(M,rec['bounds']['degree_upper'],'degree');check_dual(M,rec['bounds']['valuation_lower_negative'],'valuation')
    shifted=nmod_poly([],prime);linear=nmod_poly([shift,1],prime)
    for c in reversed(Rbase.coeffs()):shifted=shifted*linear+int(c)
    scale=scalars[0]**n*scalars[1]**m;sm=int(scale.numerator)%prime*pow(int(scale.denominator)%prime,-1,prime)%prime
    assert record_mod(rec)==shifted*sm
    k=kernel(prefix,kind,M,rec) if kind else 0
    bound=(rec['bounds']['degree_upper']['value']-k) if kind=='degree' else (-rec['bounds']['valuation_lower_negative']['value']+k)
    assert bound==(rec['mod_degree'] if kind=='degree' else rec['mod_valuation'])
    kernel_records.append({'prefix':prefix,'kind':kind or 'weight bound only','shift':shift,'center':str(center),'columns':k,'attained':bound})
    print('RATIONAL_KERNEL_PASS',prefix,k,bound,time.time()-start,flush=True)

def raw_bound(M):
    N=len(M);W=np.full((N,N),-10**6,dtype=np.int64)
    for i in range(N):
        for j in range(N):
            if M[i][j]:W[i,j]=max(M[i][j])
    rr,cc=linear_sum_assignment(W,maximize=True);sigma=list(map(int,cc));v=[0]*N
    for _ in range(N):
        changed=False
        for i in range(N):
            j0=sigma[i];s=int(W[i,j0]);assert s>-10**5
            for j in range(N):
                if W[i,j]<=-10**5:continue
                z=v[j0]+int(W[i,j])-s
                if v[j]<z:v[j]=z;changed=True
        if not changed:break
    u=[int(W[i,sigma[i]])-v[sigma[i]] for i in range(N)];rec={'value':sum(u)+sum(v),'row_potential':u,'column_potential':v,'assignment':sigma}
    check_dual(M,rec,'degree');return rec['value']
projected={};grids=[]
for tag in ['013','014','023','015','123']:
    if tag=='013':R=Rbase
    elif tag=='123':
        rec=load(base/'resume_z0cert_projection_012_123_p32003.json.gz');R=univariate_mod(fmpq_mpoly(rec['raw_resultant'],C))
    else:
        rec=load(base/('cert_z0_modx_resultant_012_'+tag+'_p32003.json'));old=univariate_mod(fmpq_mpoly(rec['normalized_resultant'],C))*nmod_poly([0,1],prime)**rec['mod_valuation']
        f,g=transforms['012'],transforms[tag];m,n=f['x_degree'],g['x_degree'];ey=n*f['removed_y']+m*g['removed_y']-m*n;ey1=n*f['removed_y1']+m*g['removed_y1']-m*n
        assert ey>=0 and ey1>=0 and f['scale']==g['scale']=='1'
        R,rem=divmod(old,nmod_poly([0,1],prime)**ey*nmod_poly([-1,1],prime)**ey1);assert not rem
    M,fd,gd,m,n=matrix_entries(G['012'],G[tag]);bound=raw_bound(M);assert R.degree()<=bound<prime
    fp=[nmod_poly([fd.get(j,{}).get(k,0) for k in range(max(fd.get(j,{}),default=0)+1)],prime) for j in range(m,-1,-1)]
    gp=[nmod_poly([gd.get(j,{}).get(k,0) for k in range(max(gd.get(j,{}),default=0)+1)],prime) for j in range(n,-1,-1)]
    assert fp[0] and gp[0]
    for value in range(bound+1):
        fv=[int(f(value)) for f in fp];gv=[int(f(value)) for f in gp]
        mat=[[0]*i+fv+[0]*(n-i-1) for i in range(n)]+[[0]*i+gv+[0]*(m-i-1) for i in range(m)]
        assert int(nmod_mat(mat,prime).det())==int(R(value)),(tag,value)
    projected[tag]=R;grids.append({'pair':['012',tag],'bound':bound,'points':bound+1,'mod_degree':R.degree()})
    print('COMPLETE_MODULAR_GRID_PASS',tag,bound+1,time.time()-start,flush=True)
factor=nmod_poly([0,1],prime)**384*nmod_poly([-1,1],prime)**125*nmod_poly([-3,1],prime)**8*nmod_poly([2,1],prime)**65
H,rem=divmod(Rbase,factor);assert not rem and H.degree()==2831
mods=[H]+[projected[tag] for tag in ['014','023','015','123']]
g=mods[0];multipliers=[nmod_poly([1],prime)]
for h in mods[1:]:
    g,u,v=g.xgcd(h);multipliers=[u*z for z in multipliers]+[v]
assert g==1 and sum((u*h for u,h in zip(multipliers,mods)),nmod_poly([],prime))==1

# Exact rational boundary identities, independently recomputed from scaled G.
boundary=[]
for y0 in [3,-2]:
    polys=[]
    for tag in tags:
        d={}
        for mon,c in zip(G[tag].monoms(),G[tag].coeffs()):d[int(mon[1])]=d.get(int(mon[1]),fmpq(0))+c*y0**int(mon[0])
        polys.append(fmpq_poly([d.get(k,0) for k in range(max(d)+1)]))
    common=polys[0];be=[fmpq_poly([1])]
    for h in polys[1:]:
        common,u,v=common.xgcd(h);be=[u*z for z in be]+[v]
    expected=fmpq_poly([fmpq(1,25),fmpq(-2,5),1]) if y0==3 else fmpq_poly([1])
    assert common==expected and sum((u*h for u,h in zip(be,polys)),fmpq_poly([]))==expected
    if y0==3:assert fmpq_poly([1,-5])**2==25*expected
    boundary.append({'y':y0,'gcd_ascending':[str(c) for c in common.coeffs()],'identity_verified':True,'meaning':'G3 guard vanishes' if y0==3 else 'no common root'})
    print('EXACT_BOUNDARY_BEZOUT_PASS',y0,time.time()-start,flush=True)
out={'verified':True,'prime':prime,'kernels':kernel_records,'modular_grids':grids,'normalizing_factor':'y^384*(y-1)^125*(y-3)^8*(y+2)^65',
     'normalized_projection_degree':2831,'bezout_ascending':[[int(c) for c in f.coeffs()] for f in multipliers],
     'boundary_identities':boundary,'seconds':time.time()-start,
     'meaning':'Exact Q exclusion of Z0 generic chart with original x*y*(y-1)*G1*G2*G3 guard only'}
blob=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(blob)<1900000;(base/'resume_z0cert_audit.json.gz').write_bytes(blob)
print('EXACT_Q_Z0_CERTIFICATE_PASS',time.time()-start,flush=True)
