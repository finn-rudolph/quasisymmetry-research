"""Pressure-quotient module reduction on E=y-1-3w !=0. Run via sw X30.

All outputs use X30. This exports equivalent pressure-reduced rows and
necessary coefficient-matrix conditions; it does not assert emptiness.
"""
import argparse,gzip,json,math,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
ap=argparse.ArgumentParser();ap.add_argument('--det',action='store_true')
a=ap.parse_args();start=time.time();base=Path('swarm/X30/runs')
d=json.loads(gzip.decompress((base/'generic_h.json.gz').read_bytes()))
C=fmpq_mpoly_ctx.get(('h','p','w','x','y'),ordering='lex')
h,p,w,x,y=C.gens()
F=fmpq_mpoly(d['equations'][0],C)
guards=[x,y,2*y-1-w,2*y-2-w,y-1-w,x*(y-1)*(3*y-2*w)-y,y-1-3*w]
def degree(f,j):return max((m[j] for m in f.to_dict()),default=-1)
def coeff(f,j,k):
    return C.from_dict({tuple(0 if i==j else z for i,z in enumerate(m)):v
                       for m,v in f.to_dict().items() if m[j]==k})
lc=coeff(F,1,3);assert lc==48*y**6*(y-1-3*w)*(y-1-w)**2
def clean(f):
    powers=[]
    for g in guards:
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
def remainder(f):
    r=f;q=C.constant(0);k=0
    while degree(r,1)>=3:
        dd=degree(r,1);c=coeff(r,1,dd)
        r=lc*r-c*p**(dd-3)*F;q=lc*q+c*p**(dd-3);k+=1
    assert lc**k*f==q*F+r
    z,ps,co=clean(r)
    return z,{'power':k,'quotient':str(q),'guard_powers':ps,'content':co}
rows=[];records=[]
for i,txt in enumerate(d['equations'][1:6]):
    z,rec=remainder(fmpq_mpoly(txt,C));rows.append(z);rec['source_row']=i+1
    records.append(rec)
    print('REDUCED',i+1,'terms',len(z),'pdegree',degree(z,1),'degree',int(z.total_degree()),flush=True)
outrows=[];outmeta=[]
for power in range(3):
    for i,z in enumerate(rows):
        r,rec=remainder(p**power*z);outrows.append(r);outmeta.append({'source':i+1,'multiply_p':power,**rec})
matrix=[]
for r in outrows:
    assert degree(r,0)<=1 and degree(r,1)<=2
    matrix.append([coeff(coeff(r,0,j),1,k) for j in (1,0) for k in (2,1,0)])
def sample(f,vals,prime=32003):
    z=0
    for mon,c in f.to_dict().items():
        t=int(c.p)*pow(int(c.q),-1,prime)%prime
        for i,v in zip((2,3,4),vals):t=t*pow(v,mon[i],prime)%prime
        z=(z+t)%prime
    return z
order=sorted(range(15),key=lambda i:(max(int(f.total_degree()) for f in matrix[i]),sum(len(f) for f in matrix[i])))
sample_records=[]
for vals in [(0,2,3),(2,3,4),(2,5,6)]:
    assert all(sample(g,vals) for g in guards)
    piv={};selected=[]
    for idx in order:
        row=[sample(f,vals) for f in matrix[idx]]
        for j,v in piv.items():
            sc=row[j];row=[(u-sc*b)%32003 for u,b in zip(row,v)]
        nonzero=next((j for j,v in enumerate(row) if v),None)
        if nonzero is not None:
            inv=pow(row[nonzero],-1,32003);piv[nonzero]=[v*inv%32003 for v in row];selected.append(idx)
    rec={'wxy':vals,'rank':len(piv),'selected_rows':selected};sample_records.append(rec);print('SAMPLE',rec,flush=True)
def save():
    data={'source':'generic_h.json.gz','guard_factors':list(map(str,guards)),'F':str(F),
          'reduced_rows':list(map(str,rows)),'reductions':records,
          'module_rows':outmeta,'matrix':[[str(v) for v in r] for r in matrix],
          'columns':['h*p^2','h*p','h','p^2','p','1'],'samples':sample_records,
          'evidence':'exact localized row reductions; sample ranks modulo32003, no zero-set decision'}
    blob=gzip.compress(json.dumps(data).encode(),mtime=0);assert len(blob)<1900000
    (base/'resume_generic_module.json.gz').write_bytes(blob)
save()
# Main chart: original F and equivalent reduced five rows.
guard=C.constant(1)
for g in guards:guard*=g
text='sat,h,p,w,x,y\n0\n'+',\n'.join([str(F)]+list(map(str,rows))+['sat*'+str(guard)])+'\n'
# Emit saturation in its own ring to guarantee fully expanded syntax.
S=fmpq_mpoly_ctx.get(('sat','h','p','w','x','y'),ordering='lex')
sat=S.gens()[0];satrow=sat*fmpq_mpoly(str(guard),S)-1
text='sat,h,p,w,x,y\n0\n'+',\n'.join([str(F)]+list(map(str,rows))+[str(satrow)])+'\n'
assert len(text)<1900000;(base/'resume_generic_reduced.ms').write_text(text)
# E=0 complement, substitute w=(y-1)/3 by exact homogeneous evaluation.
Erows=[]
EE=fmpq_mpoly_ctx.get(('sat','h','p','x','y'),ordering='lex')
esat,eh,ep,ex,ey=EE.gens()
for txt in d['equations']:
    old=fmpq_mpoly(txt,S);powers=[((ey-1)/3)**k for k in range(degree(old,3)+1)]
    f=EE.constant(0)
    for m,c in old.to_dict().items():
        f+=EE.from_dict({m[:3]+m[4:]:c})*powers[m[3]]
    den=math.lcm(*(int(c.q) for c in f.coeffs()));f*=den
    co=math.gcd(*(abs(int(c.p)) for c in f.coeffs()));f/=co
    Erows.append(str(f))
etext='sat,h,p,x,y\n0\n'+',\n'.join(Erows)+'\n'
assert len(etext)<1900000;(base/'resume_generic_E0.ms').write_text(etext)
print('COMPLETE seconds',time.time()-start,flush=True)
