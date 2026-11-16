"""Independent source/substitution/module/minor audit. Run via sw X30."""
import gzip,itertools,json,math,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
start=time.time();base=Path('swarm/X30/runs')
src=json.loads(gzip.decompress((base/'generic_h.json.gz').read_bytes()))
d=json.loads(gzip.decompress((base/'resume_generic_module.json.gz').read_bytes()))
C=fmpq_mpoly_ctx.get(('h','p','w','x','y'),ordering='lex');h,p,w,x,y=C.gens()
F=fmpq_mpoly(src['equations'][0],C);guards=[fmpq_mpoly(g,C) for g in d['guard_factors']]
lc=48*y**6*(y-1-3*w)*(y-1-w)**2
def original(f,j):
    D={}
    for m,c in f.to_dict().items():
        if m[1]==j:D[(m[0],0)+m[2:]]=c
    return C.from_dict(D)
assert original(F,3)==lc
def multiplier(ctx,guards,record):
    z=fmpq_mpoly(record['content'],ctx)
    for g,k in zip(guards,record.get('guard_powers',record.get('removed_guard_powers'))):z*=g**k
    return z
R=[fmpq_mpoly(r,C) for r in d['reduced_rows']]
for i,(r,rec) in enumerate(zip(R,d['reductions'])):
    f=fmpq_mpoly(src['equations'][i+1],C)
    assert lc**rec['power']*f==fmpq_mpoly(rec['quotient'],C)*F+multiplier(C,guards,rec)*r
for row,rec in zip(d['matrix'],d['module_rows']):
    rr=sum((fmpq_mpoly(c,C)*m for c,m in zip(row,[h*p*p,h*p,h,p*p,p,C.constant(1)])),C.constant(0))
    ff=R[rec['source']-1]*p**rec['multiply_p']
    assert lc**rec['power']*ff==fmpq_mpoly(rec['quotient'],C)*F+multiplier(C,guards,rec)*rr
print('GENERIC15_MODULE_IDENTITIES_PASS',flush=True)
# Independently specialize with a Horner recurrence in w.
SC=fmpq_mpoly_ctx.get(('sat','h','p','w','x','y'),ordering='lex')
TC=fmpq_mpoly_ctx.get(('sat','h','p','x','y'),ordering='lex');ts,th,tp,tx,ty=TC.gens()
specialized=[]
for text in src['equations']:
    f=fmpq_mpoly(text,SC);powers=f.to_dict();m=max(v[3] for v in powers)
    z=TC.constant(0)
    for j in range(m,-1,-1):
        coef=TC.from_dict({e[:3]+e[4:]:c for e,c in powers.items() if e[3]==j})
        z=z*(ty-1)/3+coef
    specialized.append(z)
text=''.join((base/'resume_generic_E0.ms').read_text().splitlines()[2:])
e0=[fmpq_mpoly(t,TC) for t in text.split(',')]
for a,b in zip(specialized,e0):
    ratio=a.coeffs()[0]/b.coeffs()[0];assert ratio and a==ratio*b
assert len(e0)==7
D1=(5*ty-2)/3;D2=5*(ty-1)/3;D3=2*(ty-1)/3;Zh=tx*(ty-1)*(7*ty+2)-3*ty
g0=tx*ty*(ty-1)*(5*ty-2)*Zh
gactual=tx*ty*D1*D2*D3*Zh/3
assert gactual==g0*(ty-1)*10/81
print('E0_ALL_SOURCE_HORNER_AND_GUARDS_PASS',flush=True)
ed=json.loads(gzip.decompress((base/'resume_generic_E0module.json.gz').read_bytes()))
Q=fmpq_mpoly_ctx.get(('h','p','x','y'),ordering='lex');hh,pp,xx,yy=Q.gens()
raw=[fmpq_mpoly(str(f),Q) for f in e0[:-1]];FF=raw[0]
LL=fmpq_mpoly(ed['lc'],Q);gg=[fmpq_mpoly(s,Q) for s in ed['guards']]
matrix=[[fmpq_mpoly(s,Q) for s in r] for r in ed['matrix']]
for row,rec in zip(matrix,ed['proofs']):
    rr=sum((f*m for f,m in zip(row,[hh*pp,hh,pp,Q.constant(1)])),Q.constant(0))
    ff=raw[rec['source']]*pp**rec['p_power']
    assert LL**rec['power']*ff==fmpq_mpoly(rec['quotient'],Q)*FF+multiplier(Q,gg,rec)*rr
print('E0_TEN_MODULE_IDENTITIES_PASS',flush=True)
def det4(M):
    total=Q.constant(0)
    for perm in itertools.permutations(range(4)):
        inv=sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
        v=Q.constant((-1)**inv)
        for i,j in enumerate(perm):v*=M[i][j]
        total+=v
    return total
for rec in ed['minors']:
    got=det4([matrix[i] for i in rec['rows']])
    claimed=fmpq_mpoly(rec['poly'],Q)
    assert got==multiplier(Q,gg,rec)*claimed
    assert claimed and all(m[0]==m[1]==0 for m in claimed.to_dict())
    print('SIGNED_MINOR_PASS',rec['rows'],flush=True)
out={'verified':True,'generic_initial_identities':5,'generic_module_identities':15,
     'E0_source_specializations':7,'E0_module_identities':10,'signed_four_minors':len(ed['minors']),
     'seconds':time.time()-start,'evidence':'exact Q identities; no ideal emptiness assertion'}
(Path('swarm/X35/source_audit/runs')/'resume_generic_audit.json').write_text(json.dumps(out,indent=2));print(out,flush=True)
