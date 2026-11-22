# Last updated 2026-11-22 17:35 by X41 (Codex), moving-family assistant
"""Exact h-adic pole cancellation modulo F,G using tiny polynomial divisions."""
import hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic
HERE=Path(__file__).resolve().parent

def main():
    t=time.time();mp=HERE/'runs/candidate_maps.json';d=json.loads(mp.read_text())
    qp=HERE/'runs/quadratic_elimination.json';q=json.loads(qp.read_text());names=d['names']
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);h,g,x,y,a8=ctx.gens();zero,one=ctx.constant(0),ctx.constant(1)
    parse=lambda s:parse_generic(s,ctx,names);ath0=lambda f:f.compose(zero,g,x,y,a8)
    F,G=[parse(q[k]) for k in ['F','G']];F0,G0=ath0(F),ath0(G)
    def representation(N):
        if not N:return zero,zero,'zero'
        for fs,gs,swap in [(F0,G0,False),(G0,F0,True)]:
            try:
                a=N/fs;b=zero
                return (b,a,'exact_G') if swap else (a,b,'exact_F')
            except Exception:pass
            a,r=divmod(N,fs)
            try:
                b=r/gs
                return (b,a,'divide_GF') if swap else (a,b,'divide_FG')
            except Exception:pass
        return None
    maps={};certs=[]
    for name,m in d['normal_maps'].items():
        original=parse(m['numerator']);den=parse(m['denominator']);n=original
        k=int(den.degrees()[0]);A=B=zero;steps=[];cancelled=0
        for j in range(k):
            N0=ath0(n);rep=representation(N0)
            if rep is None:
                print('NEEDS_MORE_LINEAR_ALGEBRA',name,'step',j+1,'N0terms',len(N0),'degreeXY',max(sum(mon[2:4]) for mon in N0.to_dict()),flush=True)
                steps.append({'step':j+1,'status':'unresolved','N0':str(N0)});break
            a,b,method=rep;assert N0==a*F0+b*G0
            corrected=n-a*F-b*G;assert not ath0(corrected)
            n=corrected/h;A+=h**j*a;B+=h**j*b;cancelled+=1
            steps.append({'step':j+1,'method':method,'F_multiplier':str(a),'G_multiplier':str(b)})
            assert original==h**cancelled*n+A*F+B*G
        newden=den/h**cancelled;common=n.gcd(newden);nn=n/common;dd=newden/common
        lc=dd.leading_coefficient();nn=nn/lc;dd=dd/lc
        assert original*dd-h**cancelled*common*lc*nn*dd==A*F*dd+B*G*dd
        maps[name]={'numerator':str(nn),'denominator':str(dd)}
        certs.append({'variable':name,'original_numerator':str(original),'original_denominator':str(den),
                      'h_cancelled':cancelled,'F_multiplier':str(A),'G_multiplier':str(B),'steps':steps,
                      'raw_corrected_numerator':str(n),'final_common_factor':str(common*lc)})
        print('CANCEL',name,'h_before',k,'h_after',int(dd.degrees()[0]),'terms',len(nn),'den',str(dd),flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_maps_sha256':hashlib.sha256(mp.read_bytes()).hexdigest(),'names':names,
         'background_maps':d['background_maps'],'normal_maps':maps,'certificates':certs,
         'identity':'original_numerator = h^h_cancelled * raw_corrected_numerator + F_multiplier*F + G_multiplier*G',
         'all_g_only':all(parse(v['denominator']).degrees()[0]==0 for v in maps.values()),
         'elapsed_seconds':time.time()-t,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    dest=HERE/'runs/candidate_hcancel.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n');assert dest.stat().st_size<2000000
    print('DONE all_g_only',out['all_g_only'],'bytes',dest.stat().st_size,'seconds',round(time.time()-t,3),'rss',out['rss_kb'],flush=True)

if __name__=='__main__':main()
