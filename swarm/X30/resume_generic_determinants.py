"""Bounded generic 6x6-module minor exporter, for sw X30 or approved cluster.

This expensive optional route has not been used in any emptiness proof.
"""
import argparse,gzip,json,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx,fmpz_mod_mpoly,fmpz_mod_mpoly_ctx
ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=32003)
ap.add_argument('--rows',default='0,1,2,5,6,4')
ap.add_argument('--batch',action='store_true');a=ap.parse_args();t=time.time()
base=Path('swarm/X30/runs');d=json.loads(gzip.decompress((base/'resume_generic_module.json.gz').read_bytes()))
if a.prime:
    C=fmpz_mod_mpoly_ctx.get(('w','x','y'),a.prime,ordering='lex');constructor=fmpz_mod_mpoly
else:
    C=fmpq_mpoly_ctx.get(('w','x','y'),ordering='lex');constructor=fmpq_mpoly
sets=[list(map(int,a.rows.split(',')))] if not a.batch else [
    [0,1,2,5,6,4],[0,1,2,5,6,3],[0,1,2,5,6,7],
    [0,1,3,5,6,8],[0,5,10,1,6,11]]
records=[]
for ids in sets:
    assert len(set(ids))==6
    M=[[constructor(s,C) for s in d['matrix'][i]] for i in ids]
    powers=[0]*len(d['guard_factors'])
    # Remove only guarded common column factors before multiplication.
    for j in range(6):
        for gi,guard in enumerate(d['guard_factors']):
            g=constructor(guard,C)
            while any(M[i][j] for i in range(6)):
                qr=[divmod(M[i][j],g) for i in range(6)]
                if any(r for q,r in qr):break
                for i,(q,r) in enumerate(qr):M[i][j]=q
                powers[gi]+=1
    prev=C.constant(1);sgn=1
    for k in range(5):
        candidates=[i for i in range(k,6) if M[i][k]]
        if not candidates:break
        q=min(candidates,key=lambda i:(int(M[i][k].total_degree()),len(M[i][k])))
        if q!=k:M[k],M[q]=M[q],M[k];sgn=-sgn
        pivot=M[k][k]
        for i in range(k+1,6):
            for j in range(k+1,6):
                M[i][j],rem=divmod(pivot*M[i][j]-M[i][k]*M[k][j],prev);assert not rem
            M[i][k]=C.constant(0)
        prev=pivot
        print('ROWS',ids,'PIVOT',k,'remaining_terms',sum(len(M[i][j]) for i in range(k+1,6) for j in range(k+1,6)),
              'seconds',time.time()-t,flush=True)
    else:
        D=sgn*M[-1][-1]
        if not D:continue
        for gi,guard in enumerate(d['guard_factors']):
            g=constructor(guard,C)
            while D:
                q,r=divmod(D,g)
                if r:break
                D=q;powers[gi]+=1
        out={'source':'resume_generic_module.json.gz','prime':a.prime,'rows':ids,
             'guard_factors':d['guard_factors'],'removed_guard_powers':powers,
             'determinant':str(D),'terms':len(D),'degrees':list(map(int,D.degrees())),
             'seconds':time.time()-t,'evidence':'necessary determinant; characteristic equals prime parameter'}
        blob=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(blob)<1900000
        stem='_'.join(map(str,ids))+'_p'+str(a.prime)
        (base/('resume_generic_minor_'+stem+'.json.gz')).write_bytes(blob);records.append(out)
        print('COMPLETE_MINOR',ids,out['terms'],out['degrees'],out['seconds'],flush=True)
if records:
    SC=(fmpz_mod_mpoly_ctx.get(('sat','w','x','y'),a.prime,ordering='lex') if a.prime
        else fmpq_mpoly_ctx.get(('sat','w','x','y'),ordering='lex'))
    g=SC.constant(1)
    for guard in d['guard_factors']:g*=constructor(guard,SC)
    text='sat,w,x,y\n'+str(a.prime)+'\n'+',\n'.join([z['determinant'] for z in records]+[str(SC.gens()[0]*g-1)])+'\n'
    assert len(text)<1900000
    (base/('resume_generic_minors_p'+str(a.prime)+'.ms')).write_text(text)
print('BATCH_COMPLETE',len(records),'seconds',time.time()-t,flush=True)
