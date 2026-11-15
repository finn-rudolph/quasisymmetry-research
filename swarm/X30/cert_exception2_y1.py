"""Exact elimination on y=1 without silently discarding pressure/profile pivots."""
import pathlib,json,itertools,math,time,gzip
from flint import fmpq_mpoly_ctx,fmpq_mpoly,nmod_poly
b=pathlib.Path('swarm/X30/runs');lines=(b/'scope_exception2_system.ms').read_text().splitlines();A=fmpq_mpoly_ctx.get(['T','K2','K','p','y','x'],ordering='lex');B=fmpq_mpoly_ctx.get(['T','K2','K','p','x'],ordering='lex');T,K2,K,p,x=B.gens();raw=[];start=time.time()
for txt in '\n'.join(lines[2:]).split(',')[:-1]:
 f=fmpq_mpoly(txt.strip(),A);terms={}
 for m,c in zip(f.monoms(),f.coeffs()):key=tuple(map(int,m[:4]))+(int(m[5]),);terms[key]=terms.get(key,0)+c
 raw.append(B.from_dict(terms))
def coeff(f,iv,k):
 out={}
 for m,c in zip(f.monoms(),f.coeffs()):
  if m[iv]==k:mon=list(map(int,m));mon[iv]=0;out[tuple(mon)]=c
 return B.from_dict(out)
def subst(f,iv,num,den):
 d=max(int(m[iv]) for m in f.monoms());return sum((coeff(f,iv,k)*num**k*den**(d-k) for k in range(d+1)),B.constant(0)),d
def primitive(f):
 if not f:return f
 den=1
 for c in f.coeffs():den=math.lcm(den,int(c.denominator))
 content=math.gcd(*(abs(int(c*den)) for c in f.coeffs()))
 if f.coeffs()[0]<0:content=-content
 return f*(B.constant(den)/B.constant(content))
def clean(f,units):
 powers=[]
 for unit in units:
  k=0
  while f:
   z,r=divmod(f,unit)
   if r:break
   f=z;k+=1
  powers.append(k)
 return primitive(f),powers
def univar(f):
 assert all(all(e==0 for e in m[:-1]) for m in f.monoms());degree=int(f.degrees()[-1]);z=[0]*(degree+1)
 for m,c in zip(f.monoms(),f.coeffs()):assert c.denominator==1;z[int(m[-1])]=int(c)
 return z
def coprime(A,B,name):
 aa,bb=map(univar,[primitive(A),primitive(B)]);pa,pb=[nmod_poly([v%32003 for v in z],32003) for z in [aa,bb]];assert pa.degree()==len(aa)-1 and pb.degree()==len(bb)-1;g,u,v=pa.xgcd(pb);print(name,'degrees',pa.degree(),pb.degree(),'modgcd',g,flush=True);assert g==1 and u*pa+v*pb==1;return {'polynomials_ascending':[aa,bb],'bezout_ascending':[list(map(int,u.coeffs())),list(map(int,v.coeffs()))]}
F,H=raw[:2];assert max(m[3] for m in F.monoms())==1;L=coeff(F,3,1);N=coeff(F,3,0);out={'prime':32003,'pressure':{'L':str(L),'N':str(N)},'pressure_pivot_coprime':coprime(L,N,'PRESSURE')};H,exp=subst(H,3,-N,L);H,hunits=clean(H,[x,L]);a=coeff(H,2,1);c=coeff(H,2,0);assert H==a*K+c;out['profile']={'H':str(H),'a':str(a),'b':str(c),'pressure_denominator_power':exp,'removed_unit_powers':hunits};out['profile_pivot_coprime']=coprime(a,c,'PROFILE')
rows=[]
for f in raw[2:]:
 f,_=subst(f,3,-N,L);f,_=subst(f,2,-c,a);f,units=clean(f,[x,L,a]);rows.append((coeff(f,1,1),coeff(f,0,1),coeff(coeff(f,1,0),0,0)));assert rows[-1][0]*K2+rows[-1][1]*T+rows[-1][2]==f
out['rows']=[[str(v) for v in row] for row in rows];common=None;minors=[]
for inds in itertools.combinations(range(6),3):
 i,j,k=inds;ai,bi,ci=rows[i];aj,bj,cj=rows[j];ak,bk,ck=rows[k];E=ai*(bj*ck-cj*bk)-bi*(aj*ck-cj*ak)+ci*(aj*bk-bj*ak);E,units=clean(E,[x,L,a]);minors.append({'rows':inds,'polynomial':str(E),'removed_unit_powers':units});common=E if common is None else common.gcd(E);print('MINOR',inds,'degree',E.degrees()[-1],'gcddegree',common.degrees()[-1],flush=True)
 if common.is_one():
  if len(minors)==2:out['geometry_coprime']=coprime(fmpq_mpoly(minors[0]['polynomial'],B),E,'GEOMETRY')
  break
out['minors']=minors;out['gcd']=str(common);out['verified']=common.is_one();data=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(data)<1900000;(b/'cert_exception2_y1.json.gz').write_bytes(data);print('FINISHED',out['verified'],'seconds',time.time()-start,flush=True)
