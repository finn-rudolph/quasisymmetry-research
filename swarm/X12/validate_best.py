"""Validate a normalized stage9 zero near a saved HP endpoint.
Arb inverse-defect/Banach certificate; exact polynomial derivative coefficients.
No stage10 root is asserted. See optimized_certificate.md.
"""
from highprec import *
from fractions import Fraction
from math import comb,factorial
source=sys.argv[1] if len(sys.argv)>1 else 'swarm/X12/runs/hp_gn.json'
tag=sys.argv[2] if len(sys.argv)>2 else 'optimized_certificate'
P=HP(source,explicit=True);c=P.evaluate(P.q0);c=P.projection.lift(P,c)
strings=[v.mid().str(110,radius=False) for v in c['x']]
x=[arb(s) for s in strings];F,J=P.equations(x,True);f,C=P.constraint(x,F,J);A=sub(C,range(561),P.dep)
print('VALIDATE center residual',upper(f),'starting inverse',flush=True)
Ci=A.inv();Cfixed=arb_mat([[Ci[i,j].mid() for j in range(561)] for i in range(561)])
def infnorm(A):return max(sum(abs(A[i,j]) for j in range(A.ncols())).upper() for i in range(A.nrows()))
Y=infnorm(Cfixed*f);Z=infnorm(arb_mat(np.eye(561,dtype=int).tolist())-Cfixed*A);cn=infnorm(Cfixed)
deps=set(P.dep);hrows=[arb(0) for _ in range(561)];rmap={r:i for i,r in enumerate(P.cr)}
for r,i,j,v in P.terms:
    if r in rmap and i in deps and j in deps:hrows[rmap[r]]+=2*abs(v)
for a,i in enumerate(P.hids):
    for b,j in enumerate(P.hids):
        if i in deps and j in deps:hrows[560]+=abs(int(P.Hnorm[a,b]))
H=max(v.upper() for v in hrows)*cn;rho=arb('1e-40');q=Z+H*rho;selfmap=Y+q*rho
print('BOUNDS',json.dumps(dict(Y=str(Y),Z=str(Z),inverse_norm=str(cn),H=str(H),q=str(q),selfmap=str(selfmap))),flush=True)
assert q<arb('.5') and selfmap<rho
extension_box=[arb(s,'1e-40') if i<594 else arb(s) for i,s in enumerate(strings)]
extension_F,_=P.equations(extension_box)
extension_raw=max(abs(extension_F[i]).upper() for i in P.fr)
extension_weighted=sum((extension_F[i]*w)**2 for i,w in zip(P.fr,P.ws)).sqrt().upper()
xx=[arb(s,'1e-40') for s in strings[:594]]+[arb(0)]*186
B=[arb(0) for _ in range(3)];hh=[arb(0) for _ in range(9)];tt=[arb(0) for _ in range(27)];exact_h=np.zeros_like(P.hm)
# Exact six-column coefficients of translations/rotations acting on chi,
# degrees1..4. Their nonconstant kernel detects magnetic Killing symmetry.
mons=[m for m in P.S.R.mons if 1<=sum(m)<=4];mi={m:i for i,m in enumerate(mons)};K=[[arb(0) for _ in range(6)] for _ in mons]
free=P.S.R.harmonic_basis()[2]
rot=[[(1,2,-1),(2,1,1)],[(0,2,1),(2,0,-1)],[(0,1,-1),(1,0,1)]]
for colid in P.S.chi_cols:
    if P.S.collev[colid]>5:continue
    a,b,zz=free[P.S.cols[colid][2]]
    for i in range(a//2+1):
        for j in range(b//2+1):
            k=i+j;m=(a-2*i,b-2*j,zz+2*k)
            coeff=Fraction((-1)**k*comb(k,i)*factorial(a)*factorial(b)*factorial(zz),factorial(m[0])*factorial(m[1])*factorial(m[2]))
            val=(arb(coeff.numerator)/coeff.denominator)*xx[colid]
            if sum(m)<=3:
                dc=coeff*math.prod(factorial(v) for v in m);assert dc.denominator==1
                if sum(m)==1:
                    for a0 in range(3):
                        if m[a0]==1:B[a0]+=dc.numerator*xx[colid]
                if sum(m)==2:
                    for a0 in range(3):
                        for b0 in range(3):
                            mm=[0,0,0];mm[a0]+=1;mm[b0]+=1
                            if tuple(mm)==m:
                                hh[3*a0+b0]+=dc.numerator*xx[colid];exact_h[3*a0+b0,colid]+=dc.numerator
                if sum(m)==3:
                    for a0 in range(3):
                        for b0 in range(3):
                            for c0 in range(3):
                                mm=[0,0,0];mm[a0]+=1;mm[b0]+=1;mm[c0]+=1
                                if tuple(mm)==m:tt[9*a0+3*b0+c0]+=dc.numerator*xx[colid]
            for ax in range(3):
                if m[ax]:
                    n=list(m);n[ax]-=1
                    if tuple(n) in mi:K[mi[tuple(n)]][ax]+=val*m[ax]
            for ax,pairs in enumerate(rot):
                for deriv,mult,sign in pairs:
                    if m[deriv]:
                        n=list(m);n[deriv]-=1;n[mult]+=1
                        if tuple(n) in mi:K[mi[tuple(n)]][3+ax]+=sign*m[deriv]*val
assert np.array_equal(exact_h,P.hm)
h=lambda i,j:hh[3*i+j];t=lambda i,j,k:tt[9*i+3*j+k]
fgrad=[2*sum(h(i,j)*B[j] for j in range(3)) for i in range(3)]
G=sum(B[i]*fgrad[i] for i in range(3))
ggrad=[4*sum(h(i,j)*h(j,k)*B[k] for j in range(3) for k in range(3))+2*sum(t(i,j,k)*B[j]*B[k] for j in range(3) for k in range(3)) for i in range(3)]
cross=[fgrad[1]*ggrad[2]-fgrad[2]*ggrad[1],fgrad[2]*ggrad[0]-fgrad[0]*ggrad[2],fgrad[0]*ggrad[1]-fgrad[1]*ggrad[0]]
assert not G.contains(0) and any(not v.contains(0) for v in cross)
Km=np.array([[float(v.mid()) for v in row] for row in K]);_,_,piv=qr(Km.T,pivoting=True,mode='economic');sel=piv[:6].tolist()
minor=arb_mat([K[i] for i in sel]).det();assert not minor.contains(0)
record=dict(source=source,precision_digits=ctx.dps,stage=9,radius=str(rho),Y=str(Y),Z=str(Z),inverse_norm=str(cn),H=str(H),q=str(q),selfmap=str(selfmap),
            fixed_extension_raw_residual_upper=str(extension_raw),fixed_extension_weighted_residual_upper=str(extension_weighted),
            dependent_columns=P.dep,retained_rows=P.cr,G=str(G),cross=[str(v) for v in cross],killing_rows=[list(mons[i]) for i in sel],killing_minor=str(minor),
            proof='optimized_certificate.md',center_file='swarm/X12/runs/'+tag+'_center.json')
Path(record['center_file']).write_text(json.dumps(dict(stage=9,source=source,coefficients=strings[:594],fixed_stage10_extension=strings[594:]),indent=2))
Path('swarm/X12/runs',tag+'.json').write_text(json.dumps(record,indent=2))
print('METRICS',json.dumps({k:record[k] for k in ['G','cross','killing_minor']}),flush=True)
print('NORMALIZED STAGE9 CERTIFICATE PASSED',flush=True)
