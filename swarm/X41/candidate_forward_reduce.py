# Last updated 2026-11-22 18:10 by X41 (Codex), moving-family assistant
"""Four-column exact FG reduction of the original-J forward polynomial rows."""
import hashlib,json,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive
HERE=Path(__file__).resolve().parent

def main():
    t=time.time();source=HERE/'runs/candidate_forward.json';d=json.loads(source.read_text())
    q=json.loads((HERE/'runs/quadratic_elimination.json').read_text());names=d['names']
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);h,g,x,y,b8=ctx.gens();zero=ctx.constant(0)
    parse=lambda s:parse_generic(s,ctx,names);F,G=[parse(q[k]) for k in ['F','G']]
    def coeff(f,i,j):
        out={}
        for m,c in f.to_dict().items():
            if m[2]==i and m[3]==j:
                mm=list(m);mm[2]=mm[3]=0;out[tuple(mm)]=c
        return ctx.from_dict(out)
    B=coeff(F,2,1);alpha=coeff(F,3,0);L=coeff(G,4,0)
    assert B==-24576 and L==614400*g*g
    rows=[];nonzero=[]
    for row in d['rows']:
        N=parse(row['numerator']);scaled=g*g*N
        beta=coeff(scaled,2,2)/B
        aa=(coeff(scaled,3,1)-beta*alpha)/B
        dd=(coeff(scaled,4,0)-aa*alpha)/L
        cc=coeff(scaled-(aa*x+beta*y)*F-dd*G,2,1)/B
        A=aa*x+beta*y+cc;R=scaled-A*F-dd*G
        assert g*g*N==A*F+dd*G+R
        if R:
            mind=min(int(m[1]) for m in R.to_dict());H=primitive(R/g**mind);S=R/H
            assert not any(S.degrees()[i] for i in range(len(names)) if i!=1)
            nonzero.append({'stage':row['stage'],'label':row['label'],'H':str(H),'g_unit_multiplier':str(S),
                            'h0_restriction':str(H.compose(zero,g,x,y,b8))})
            print('NONZERO',row['stage'],row['label'],'Hterms',len(H),'h0terms',len(H.compose(zero,g,x,y,b8)),flush=True)
        else:H=zero;S=ctx.constant(1)
        rows.append({'stage':row['stage'],'label':row['label'],'F_multiplier':str(A),'G_multiplier':str(dd),
                     'remainder':str(H),'remainder_multiplier':str(S)})
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_forward_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
         'names':names,'identity':'g^2 * forward_row_numerator = F_multiplier*F + G_multiplier*G + remainder_multiplier*remainder',
         'F':str(F),'G':str(G),'rows':rows,'nonzero_remainders':nonzero,'elapsed_seconds':time.time()-t,
         'scope':'Exact polynomial identities on all parameters. On g!=0, F=G=all listedremainders=0 suffices for every ORIGINALJ row to vanish under the regular maps.'}
    dest=HERE/'runs/candidate_forward_reduce.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n');assert dest.stat().st_size<2000000
    print('DONE',len(nonzero),'nonzero rows','bytes',dest.stat().st_size,'seconds',round(time.time()-t,3),flush=True)

if __name__=='__main__':main()
