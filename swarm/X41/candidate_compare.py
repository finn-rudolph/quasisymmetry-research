# Last updated 2026-11-22 18:12 by X41 (Codex), moving-family assistant
"""Exact old/new stage11 comparison and light h0 graph gcd check."""
import hashlib,json,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic
HERE=Path(__file__).resolve().parent

def main():
    t=time.time();fp=HERE/'runs/candidate_forward_reduce.json';d=json.loads(fp.read_text())
    c=json.loads((HERE/'runs/candidate_presentation.json').read_text());q=json.loads((HERE/'runs/quadratic_elimination.json').read_text())
    names=d['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);h,g,x,y,b=ctx.gens();zero,one=ctx.constant(0),ctx.constant(1)
    parse=lambda s:parse_generic(s,ctx,names);F,G=parse(d['F']),parse(d['G'])
    def coeff(f,i,j):
        ds={}
        for m,v in f.to_dict().items():
            if m[2]==i and m[3]==j:
                mm=list(m);mm[2]=mm[3]=0;ds[tuple(mm)]=v
        return ctx.from_dict(ds)
    B=coeff(F,2,1);alpha=coeff(F,3,0);L=coeff(G,4,0);comparisons=[]
    ath0=lambda f:f.compose(zero,g,x,y,b)
    P0,U0,V0=[ath0(parse(q[k])) for k in ['P','U','V']]
    def varcoeffs(f,j):
        out={}
        for m,c in f.to_dict().items():
            mm=list(m);k=int(mm[j]);mm[j]=0;out.setdefault(k,{})[tuple(mm)]=c
        return {k:ctx.from_dict(v) for k,v in out.items()}
    lcP=varcoeffs(P0,2)[9];h0rows=[];remainders=[]
    for row in d['nonzero_remainders']:
        old=parse(next(r['poly'] for r in c['residual'] if r['label']==row['label']));new=parse(row['H'])
        N=g*g*old;beta=coeff(N,2,2)/B;aa=(coeff(N,3,1)-beta*alpha)/B
        dd=(coeff(N,4,0)-aa*alpha)/L;cc=coeff(N-(aa*x+beta*y)*F-dd*G,2,1)/B;A=aa*x+beta*y+cc
        factor=(N-A*F-dd*G)/new;assert factor==h*h*g*g/960
        assert g*g*old==A*F+dd*G+factor*new
        comparisons.append({'label':row['label'],'old':str(old),'new':str(new),'F_multiplier':str(A),'G_multiplier':str(dd),'new_multiplier':str(factor)})
        N0=ath0(new);cs=varcoeffs(N0,3);dy=max(cs);raw=sum((v*(-V0)**k*U0**(dy-k) for k,v in cs.items()),zero)
        r=raw;M=one;Q=zero
        while r and r.degrees()[2]>=9:
            degree=int(r.degrees()[2]);lc=varcoeffs(r,2)[degree]
            Q=lcP*Q+lc*x**(degree-9);M=lcP*M;r=lcP*r-lc*x**(degree-9)*P0
        assert M*raw==Q*P0+r
        remainders.append(r);individual=P0.gcd(r)
        h0rows.append({'label':row['label'],'H0':str(N0),'a3_denominator_power':dy,'M':str(M),'Q':str(Q),'remainder':str(r),'gcd_with_P0':str(individual)})
        print('COMPARE',row['label'],'factor',factor,'h0Rterms',len(r),'individual_gcd_X_degree',int(individual.degrees()[2]),flush=True)
    common=P0
    for r in remainders:common=common.gcd(r)
    print('H0_COMMON_GCD',common,'Xdegree',int(common.degrees()[2]),flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_forward_reduce_sha256':hashlib.sha256(fp.read_bytes()).hexdigest(),'names':names,
         'comparisons':comparisons,'old_new_identity':'g²*H_old = A*F+B*G + h²*g²*H_new/960',
         'P0':str(P0),'U0':str(U0),'V0':str(V0),'h0_rows':h0rows,'h0_common_gcd':str(common),
         'scope':'Old and new constraints agree moduloFG on h*g!=0. Old constraints lose h² on specialization h=0. Generic h0 graph gcd is not an all-g classification and does not examine E41=0.',
         'elapsed_seconds':time.time()-t}
    dest=HERE/'runs/candidate_compare.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n');assert dest.stat().st_size<2000000
    print('DONE',dest.name,'bytes',dest.stat().st_size,'seconds',round(time.time()-t,3),flush=True)

if __name__=='__main__':main()
