"""Independent exact replay of Z=0 minors and first pressure resultants."""
import gzip,json,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
t=time.time();base=Path('swarm/X30/runs')
raw=json.loads((base/'scope_z0_system.json').read_text())
A=fmpq_mpoly_ctx.get(('K2','T','p','y','x'),ordering='lex')
C=fmpq_mpoly_ctx.get(('p','y','x'),ordering='lex')
p,y,x=C.gens();zero=C.constant(0)
polys=[fmpq_mpoly(s,A) for s in raw['equations'][:-1]]
assert len(polys)==7
def part(f,k,l):
    return C.from_dict({m[2:]:c for m,c in f.to_dict().items() if m[:2]==(k,l)})
assert all(m[:2]==(0,0) for m in polys[0].monoms())
assert all(m[0]+m[1]<=1 for f in polys[1:] for m in f.monoms())
F=part(polys[0],0,0)
rows=[(part(f,1,0),part(f,0,1),part(f,0,0)) for f in polys[1:]]
guards=[fmpq_mpoly(s,C) for s in raw['guards']]
def coeff(f,j):
    return C.from_dict({(0,m[1],m[2]):c for m,c in f.to_dict().items() if m[0]==j})
def determinant(M):
    M=[r[:] for r in M];n=len(M);old=C.constant(1);sign=1
    for k in range(n-1):
        if not M[k][k]:
            j=next(i for i in range(k+1,n) if M[i][k])
            M[k],M[j]=M[j],M[k];sign=-sign
        pivot=M[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                q,r=divmod(pivot*M[i][j]-M[i][k]*M[k][j],old)
                assert not r;M[i][j]=q
        for i in range(k+1,n):M[i][k]=zero
        old=pivot
    return sign*M[-1][-1]
def resultant(f,g):
    m=int(f.degrees()[0]);n=int(g.degrees()[0])
    fc=[coeff(f,j) for j in range(m,-1,-1)]
    gc=[coeff(g,j) for j in range(n,-1,-1)]
    M=[[zero]*i+fc+[zero]*(n-1-i) for i in range(n)]
    M+=[[zero]*i+gc+[zero]*(m-1-i) for i in range(m)]
    return determinant(M)
records=[]
for tag in ('012','013','014','023','015','123'):
    d=json.loads(gzip.decompress((base/('cert_z0_minor_'+tag+'.json.gz')).read_bytes()))
    assert F==fmpq_mpoly(d['F'],C)
    i,j,k=map(int,tag);a,b,c=rows[i];dd,e,f=rows[j];g,h,ii=rows[k]
    minor=a*e*ii+b*f*g+c*dd*h-c*e*g-b*dd*ii-a*f*h
    exported=fmpq_mpoly(d['minor'],C)
    unit=C.constant(1)
    for factor,power in zip(guards,d['removed_guard_powers']):unit*=factor**power
    ratio=minor.leading_coefficient()/(unit*exported).leading_coefficient()
    assert minor==ratio*unit*exported
    R=resultant(F,exported);G=fmpq_mpoly(d['resultant'],C)
    unit=C.constant(1)
    for factor,power in zip(guards,d['resultant_removed_guard_powers']):unit*=factor**power
    ratio=R.leading_coefficient()/(unit*G).leading_coefficient()
    assert R==ratio*unit*G
    records.append({'tag':tag,'pressure_degrees':[int(F.degrees()[0]),int(exported.degrees()[0])],
                    'resultant_degrees':list(map(int,G.degrees()[1:]))})
    print('EXACT_SOURCE_TO_BIVARIATE_PASS',tag,time.time()-t,flush=True)
solver=(base/'resume_z0_project.ms').read_text().splitlines()
assert solver[:2]==['sat,y,x','0']
D=fmpq_mpoly_ctx.get(('sat','y','x'),ordering='degrevlex');sat,yy,xx=D.gens()
parts=[fmpq_mpoly(s.strip(),D) for s in '\n'.join(solver[2:]).split(',')]
for g,tag in zip(parts[:-1],('012','013','014','023','015')):
    record=json.loads(gzip.decompress((base/('cert_z0_minor_'+tag+'.json.gz')).read_bytes()))
    assert g==fmpq_mpoly(record['resultant'],D)
guard=xx*yy*(yy-1)*(xx*(yy-1)*(yy-2)+yy)*(xx*(yy-1)*(yy-4)+yy)*(-xx*(yy-1)*(yy+2)+yy)
assert parts[-1]==sat*guard-1 and len(parts)==6
out={'verified':True,'records':records,'seconds':time.time()-t,
     'meaning':'Exact Q necessary bivariate system; no Q zero-set conclusion'}
(base/'resume_z0_source_audit.json').write_text(json.dumps(out,indent=2))
print('ALL_Z0_SOURCE_AUDIT_PASS',time.time()-t,flush=True)
