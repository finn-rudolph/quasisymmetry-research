# Last updated 2026-11-22 16:54 by X41 (Codex), moving-family assistant
"""Exact h!=0 sign-quotient model for all conditional stage11 rows.
No Groebner basis, resultant, or solver is run.
"""
import hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic
HERE=Path(__file__).resolve().parent

def main():
    start=time.time();source=HERE/'runs'/'candidate_presentation.json';d=json.loads(source.read_text())
    oldnames=['h0','g0','a2v','a3v'];newnames=['A','B','r','z']
    old=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
    new=fmpq_mpoly_ctx.get(newnames,ordering=Ordering.lex)
    parse=lambda s:parse_generic(s,old,oldnames)
    rows={}
    for row in d['residual']:
        if row['poly']=='0':continue
        rows.setdefault(row['poly'],[]).append([row['stage'],row['label']])
    output=[]
    for i,(text,labels) in enumerate(rows.items()):
        f=parse(text);terms=f.to_dict()
        weights={m[0]+m[1]+3*m[2]+5*m[3] for m in terms}
        W=int(max(weights));assert len({int(w)%2 for w in weights})==1,(labels,weights)
        transformed={}
        for m,c in terms.items():
            i0,j,k,l=map(int,m);gap=W-(i0+j+3*k+5*l)
            assert gap>=0 and gap%2==0
            exponent=(k,l,j,gap//2)
            assert exponent not in transformed
            transformed[exponent]=c
        F=new.from_dict(transformed)
        # Independent inverse exponent map proves exact row identity, not sampling.
        back={}
        for m,c in F.to_dict().items():
            k,l,j,n=map(int,m);i0=W-j-3*k-5*l-2*n
            assert i0>=0
            back[(i0,j,k,l)]=c
        assert old.from_dict(back)==f
        degrees=list(map(int,F.degrees()))
        output.append({'labels':labels,'weight_max':W,'weight_min':int(min(weights)),
                       'weights':sorted(map(int,weights)),'poly':str(F),'terms':len(F),
                       'degrees':dict(zip(newnames,degrees)),'total_degree':int(F.total_degree())})
        print('ROW',i,'labels',labels,'weights',sorted(map(int,weights)),'degrees',
              dict(zip(newnames,degrees)),'terms',len(F),'total_degree',F.total_degree(),flush=True)
    A,B,r,z=new.gens();guard=z*r*(r+8)*(r+16)*(r-2)*(r-8)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
         'names':newnames,'old_weights':{'h0':1,'g0':1,'a2v':3,'a3v':5},
         'chart':'h0!=0; r=g0/h0, z=1/h0^2, A=a2v/h0^3, B=a3v/h0^5',
         'guard':str(guard),'rows':output,
         'exact_identity':'old_row(h,g,a2,a3)=h^weight_max * new_row(a2/h^3,a3/h^5,g/h,1/h^2)',
         'inverse_chart':'choose h with h^2*z=1; g=r*h,a2=A*h^3,a3=B*h^5',
         'scope':'Exact sign-quotient transformation of CONDITIONAL family; low-normal necessity remains separate.'}
    dest=HERE/'runs'/'scaled_conditional.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n')
    print('ALL ROW IDENTITIES CHECKED; count',len(output),'zdegree_max',max(row['degrees']['z'] for row in output),
          'bytes',dest.stat().st_size,'sha256',hashlib.sha256(dest.read_bytes()).hexdigest(),
          'seconds',round(time.time()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    assert dest.stat().st_size<2000000
if __name__=='__main__':main()
