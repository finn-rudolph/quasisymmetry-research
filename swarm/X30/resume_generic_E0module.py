"""Small pressure module on E=y-1-3w=0. All output is X30; run via sw.

Separate the degree-drop leading coefficient explicitly. Exact module
remainders and necessary maximal minors never solve by a geometry pivot.
"""
import argparse,gzip,json,math,time,itertools
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
ap=argparse.ArgumentParser();ap.add_argument('--minors',action='store_true')
a=ap.parse_args();t=time.time();base=Path('swarm/X30/runs')
lines=(base/'resume_generic_E0.ms').read_text().splitlines();texts=''.join(lines[2:]).split(',')
C=fmpq_mpoly_ctx.get(('h','p','x','y'),ordering='lex');h,p,x,y=C.gens()
raw=[fmpq_mpoly(q,C) for q in texts[:-1]];F=raw[0]
guards=[x,y,y-1,5*y-2,x*(y-1)*(7*y+2)-3*y]
def degree(f,j):return max((m[j] for m in f.to_dict()),default=-1)
def coeff(f,j,k):
    return C.from_dict({tuple(0 if i==j else z for i,z in enumerate(m)):v
                       for m,v in f.to_dict().items() if m[j]==k})
fd=degree(F,1);lc=coeff(F,1,fd)
assert fd==2
print('F pressure degree',fd,'lc factors',lc.factor(),flush=True)
def clean(f,gs):
    powers=[]
    for g in gs:
        k=0
        while f:
            q,r=divmod(f,g)
            if r:break
            f=q;k+=1
        powers.append(k)
    if not f:return f,powers,'1'
    den=math.lcm(*(int(c.q) for c in f.coeffs()));f*=den
    co=math.gcd(*(abs(int(c.p)) for c in f.coeffs()))
    return f/co,powers,str(co)+'/'+str(den)
extra,epow,eco=clean(lc,guards)
print('EXTRA_LC',extra,flush=True)
guards_main=guards+([extra] if int(extra.total_degree())>0 else [])
def remainder(f):
    z=f;q=C.constant(0);k=0
    while degree(z,1)>=fd:
        dd=degree(z,1);c=coeff(z,1,dd)
        z=lc*z-c*p**(dd-fd)*F;q=lc*q+c*p**(dd-fd);k+=1
    assert lc**k*f==q*F+z
    r,ps,co=clean(z,guards_main)
    return r,{'power':k,'quotient':str(q),'removed_guard_powers':ps,'content':co}
rows=[];proof=[]
for i,f in enumerate(raw[1:]):
    for k in range(fd):
        r,rec=remainder(p**k*f);rows.append(r);proof.append({'source':i+1,'p_power':k,**rec})
        print('ROW',i+1,k,'terms',len(r),'degree',int(r.total_degree()),flush=True)
matrix=[[coeff(coeff(r,0,j),1,k) for j in (1,0) for k in (1,0)] for r in rows]
record={'source':'resume_generic_E0.ms','F':str(F),'lc':str(lc),'extra_lc':str(extra),
        'guards':list(map(str,guards_main)),'matrix':[[str(z) for z in r] for r in matrix],
        'proofs':proof,'columns':['h*p','h','p','1'],'minors':[],
        'evidence':'exact necessary minors on E=0 and lc!=0; lc=0 complement retained separately'}
def save():
    blob=gzip.compress(json.dumps(record).encode(),mtime=0);assert len(blob)<1900000
    (base/'resume_generic_E0module.json.gz').write_bytes(blob)
save()
S=fmpq_mpoly_ctx.get(('sat','h','p','x','y'),ordering='lex');sat=S.gens()[0]
g=C.constant(1)
for v in guards:g*=v
def export(name,eqs,guard):
    text='sat,h,p,x,y\n0\n'+',\n'.join(list(map(str,eqs))+[str(sat*fmpq_mpoly(str(guard),S)-1)])+'\n'
    assert len(text)<1900000;(base/name).write_text(text)
export('resume_generic_E0simple.ms',raw,g)
export('resume_generic_E0lc0.ms',raw+[extra],g)
export('resume_generic_E0reduced.ms',[F]+rows[::2],g*extra)
if a.minors:
    def determinant(A):
        A=[list(r) for r in A];prev=C.constant(1);sgn=1;n=len(A)
        for k in range(n-1):
            if not A[k][k]:
                j=next(i for i in range(k+1,n) if A[i][k]);A[k],A[j]=A[j],A[k];sgn=-sgn
            pv=A[k][k]
            for i in range(k+1,n):
                for j in range(k+1,n):
                    num=pv*A[i][j]-A[i][k]*A[k][j]
                    A[i][j],rem=divmod(num,prev);assert not rem
                A[i][k]=C.constant(0)
            prev=pv
        return sgn*A[-1][-1]
    for ids in [(0,1,2,3),(0,1,2,4),(0,1,2,6),(0,1,2,8),(0,2,4,6)]:
        z=determinant([matrix[i] for i in ids]);z,powers,content=clean(z,guards_main)
        record['minors'].append({'rows':list(ids),'poly':str(z),'guard_powers':powers,'content':content})
        print('MINOR',ids,'terms',len(z),'degree',int(z.total_degree()),'seconds',time.time()-t,flush=True);save()
    # Drop unused h,p variables from the bivariate solver input.
    B=fmpq_mpoly_ctx.get(('sat','x','y'),ordering='lex');bs=B.gens()[0]
    text='sat,x,y\n0\n'+',\n'.join([v['poly'] for v in record['minors']]+[str(bs*fmpq_mpoly(str(g*extra),B)-1)])+'\n'
    assert len(text)<1900000;(base/'resume_generic_E0minors.ms').write_text(text)
print('COMPLETE seconds',time.time()-t,flush=True)
