# Last updated 2026-11-22 16:56 by X41 (Codex), moving-family assistant
"""Termwise exact sign quotient of UNCONDITIONAL five-variable affine model.
No candidate low-normal equation is imposed; no solver is launched.
"""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--L',type=int,choices=(10,11),required=True)
    args=ap.parse_args();start=time.time()
    source=HERE/'runs'/f'affine{args.L}.json.gz';data=json.loads(gzip.decompress(source.read_bytes()))
    oldnames=['h0','g0','vs1','vr2','vr3','a2v','a3v']
    oldweights=[1,1,2,1,3,3,5];newnames=['S','R2','R3','A','B','r','z']
    old=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
    new=fmpq_mpoly_ctx.get(newnames,ordering=Ordering.lex)
    S,R2,R3,A,B,r,z=new.gens();delta=r*(r+8)*(r+16)*(r-2)*(r-8)
    unique={}
    for row in data['rows']:
        text=row['polynomial']
        if text=='0':continue
        unique.setdefault(text,[]).append([row['stage'],row['label']])
    rows=[]
    for i,(text,labels) in enumerate(unique.items()):
        f=parse(text,old,oldnames);terms=f.to_dict()
        weights={sum(int(v)*w for v,w in zip(m,oldweights)) for m in terms}
        W=max(weights);assert len({w%2 for w in weights})==1,(i,labels,weights)
        transformed={}
        for m,c in terms.items():
            ih,j,p,q,s,k,l=map(int,m);gap=W-(ih+j+2*p+q+3*s+3*k+5*l)
            assert gap>=0 and gap%2==0
            exponent=(p,q,s,k,l,j,gap//2);assert exponent not in transformed
            transformed[exponent]=c
        F=new.from_dict(transformed);back={}
        for m,c in F.to_dict().items():
            p,q,s,k,l,j,n=map(int,m);ih=W-j-2*p-q-3*s-3*k-5*l-2*n
            assert ih>=0
            back[(ih,j,p,q,s,k,l)]=c
        assert old.from_dict(back)==f
        degrees=dict(zip(newnames,map(int,F.degrees())))
        rows.append({'labels':labels,'weight_max':W,'weight_min':min(weights),'weights':sorted(weights),
                     'polynomial':str(F),'terms':len(F),'degrees':degrees,'total_degree':int(F.total_degree())})
        print('ROW',i,'weight_range',min(weights),W,'terms',len(F),'degrees',degrees,
              'total_degree',F.total_degree(),flush=True)
    scaled_guards=[]
    for text in data['guards']:
        f=parse(text,old,oldnames);terms=f.to_dict()
        assert all(not any(m[2:]) for m in terms)
        degrees={int(m[0]+m[1]) for m in terms};assert len(degrees)==1,(text,degrees)
        degree=next(iter(degrees))
        terms2={}
        for m,c in terms.items():
            ex=(0,0,0,0,0,int(m[1]),0);terms2[ex]=c
        F=new.from_dict(terms2)
        remainder=F
        while not remainder.is_constant():
            common=remainder.gcd(delta);assert not common.is_constant(),('new guard',text,F)
            remainder=remainder/common
        assert remainder
        scaled_guards.append({'original':text,'h_power':degree,'scaled':str(F)})
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    output={'updated':stamp+' by X41 (Codex)','L':args.L,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'names':newnames,'old_names':oldnames,'old_weights':dict(zip(oldnames,oldweights)),
            'chart':'h!=0; r=g/h,z=1/h^2,S=vs1/h^2,R2=vr2/h,R3=vr3/h^3,A=a2/h^3,B=a3/h^5',
            'guard':str(z*delta),'scaled_source_guards':scaled_guards,'rows':rows,
            'exact_identity':'old_row=h^weight_max*scaled_row under the stated chart; checked by inverse exponent map for every monomial',
            'scope':'UNCONDITIONAL exact chart model relative to affine reduction. No low-normal candidate relation imposed.'}
    dest=HERE/'runs'/f'scaled_affine{args.L}.json.gz'
    with gzip.open(dest,'wt') as fh:json.dump(output,fh,separators=(',',':'));fh.write('\n')
    print('CHECKED source_rows',len(data['rows']),'unique',len(rows),'guards',len(scaled_guards),
          'terms',sum(row['terms'] for row in rows),'max_z_degree',max(row['degrees']['z'] for row in rows),
          'bytes',dest.stat().st_size,'sha256',hashlib.sha256(dest.read_bytes()).hexdigest(),
          'seconds',round(time.time()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    assert dest.stat().st_size<2000000
if __name__=='__main__':main()
