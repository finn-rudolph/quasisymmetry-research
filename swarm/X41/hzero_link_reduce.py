# Last updated 2026-11-22 20:08 by X41 (Codex), moving-family assistant
"""Exact necessary equations from the original h0 affine zero-offset system."""
import hashlib,json,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive
HERE=Path(__file__).resolve().parent

def main():
    t=time.time();source=HERE/'runs/hzero_affine_link.json';d=json.loads(source.read_text());names=d['names']
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);g,x,y=ctx.gens();zero,one=ctx.constant(0),ctx.constant(1)
    parse=lambda s:parse_generic(s,ctx,names);F,G=parse(d['candidate_targets']['F0']),parse(d['candidate_targets']['G0'])
    def coeff(f,i,j):
        out={}
        for m,c in f.to_dict().items():
            if m[1]==i and m[2]==j:out[(m[0],0,0)]=c
        return ctx.from_dict(out)
    B=coeff(F,2,1);alpha=coeff(F,3,0);L=coeff(G,4,0)
    def four(N):
        N=g*g*N;beta=coeff(N,2,2)/B;aa=(coeff(N,3,1)-beta*alpha)/B
        dd=(coeff(N,4,0)-aa*alpha)/L;cc=coeff(N-(aa*x+beta*y)*F-dd*G,2,1)/B
        A=aa*x+beta*y+cc;R=N-A*F-dd*G;return A,dd,R
    Q=[parse(r['polynomial']) for r in d['unique_residuals']]
    assert Q[0]==-g*g*F
    A,D,R=four(Q[1]);assert not R and D==-g**3
    assert g**5*G==-A*Q[0]-g**4*Q[1]
    needed={'F':'Q0=-g²*F','G_identity':{'left_multiplier':'g0^5','Q0_multiplier':str(-A),'Q1_multiplier':str(-g**4)}}
    differences=[]
    for row in d['background_pivots']:
        N=parse(row['difference_numerator']);a,b,r=four(N);assert not r
        differences.append({'variable':row['variable'],'difference_numerator':str(N),'F_multiplier':str(a),'G_multiplier':str(b),
                            'identity':'g²*difference_numerator=F_multiplier*F0+G_multiplier*G0'})
    c=json.loads((HERE/'runs/candidate_compare.json').read_text());cn=c['names'];cc=fmpq_mpoly_ctx.get(cn,ordering=Ordering.lex)
    def cv(s):
        f=parse_generic(s,cc,cn);out={}
        for m,co in f.to_dict().items():
            assert not m[0] and not m[4]
            out[(int(m[1]),int(m[2]),int(m[3]))]=co
        return ctx.from_dict(out)
    P,U,V=[cv(c[k]) for k in ['P0','U0','V0']]
    def coefficients(f,j):
        out={}
        for m,co in f.to_dict().items():
            mm=list(m);k=int(mm[j]);mm[j]=0;out.setdefault(k,{})[tuple(mm)]=co
        return {k:ctx.from_dict(v) for k,v in out.items()}
    lead=coefficients(P,1)[9];records=[];nonzero=[]
    for i,N in enumerate(Q):
        cs=coefficients(N,2);dy=max(cs,default=0);raw=sum((p*(-V)**k*U**(dy-k) for k,p in cs.items()),zero)
        r=raw;M=one;quot=zero
        while r and r.degrees()[1]>=9:
            degree=int(r.degrees()[1]);lc=coefficients(r,1)[degree]
            quot=lead*quot+lc*x**(degree-9);M=lead*M;r=lead*r-lc*x**(degree-9)*P
        assert M*raw==quot*P+r
        if r:
            mind=min(int(m[0]) for m in r.to_dict());rr=primitive(r/g**mind);scalar=r/rr
            nonzero.append((len(rr),i,rr));print('SOURCE_REMAINDER',i,'terms',len(rr),'gcddegreeX',int(P.gcd(rr).degrees()[1]),flush=True)
        else:rr=zero;scalar=one
        records.append({'index':i,'labels':d['unique_residuals'][i]['labels'],'a3_power':dy,'M':str(M),'P_quotient':str(quot),'scalar':str(scalar),'remainder':str(rr)})
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,
         'necessary_FG':needed,'background_difference_certificates':differences,'P':str(P),'U':str(U),'V':str(V),'source_graph_remainders':records,
         'nonzero_count':len(nonzero),'elapsed_seconds':time.time()-t}
    dest=HERE/'runs/hzero_link_reduce.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n');assert dest.stat().st_size<2000000
    print('DONE nonzero',len(nonzero),'bytes',dest.stat().st_size,'seconds',round(time.time()-t,3),flush=True)

if __name__=='__main__':main()
