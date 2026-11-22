# Last updated 2026-11-22 17:37 by X41 (Codex), moving-family assistant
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
    def fraction(n,d=one):
        if not n:return zero,one
        z=n.gcd(d);n=n/z;d=d/z;c=d.leading_coefficient();return n/c,d/c
    def plus(a,b):return fraction(a[0]*b[1]+b[0]*a[1],a[1]*b[1])
    def times(a,b):return fraction(a[0]*b[0],a[1]*b[1])
    def negate(a):return -a[0],a[1]
    def inv(a):assert a[0];return fraction(a[1],a[0])
    def bgcoeffs(f):
        pieces={}
        for m,c in f.to_dict().items():
            assert not m[0]
            key=(m[2],m[3]);mm=list(m);mm[2]=mm[3]=0
            pieces.setdefault(key,{})[tuple(mm)]=c
        return {k:ctx.from_dict(v) for k,v in pieces.items()}
    def small_linear_representation(N):
        basis=[x*F0,y*F0,F0,G0];cols=[bgcoeffs(f) for f in basis];rhs=bgcoeffs(N)
        mons=sorted(set(rhs).union(*(set(c) for c in cols)),reverse=True)
        rows=[[fraction(c.get(m,zero)) for c in cols]+[fraction(rhs.get(m,zero))] for m in mons]
        at=0;pivots=[]
        for j in range(4):
            options=[(len(rows[k][j][0]),k) for k in range(at,len(rows)) if rows[k][j][0]]
            if not options:continue
            k=min(options)[1];rows[k],rows[at]=rows[at],rows[k]
            scale=inv(rows[at][j]);rows[at]=[times(v,scale) for v in rows[at]]
            for k in range(len(rows)):
                if k!=at and rows[k][j][0]:
                    c=rows[k][j];rows[k]=[plus(v,negate(times(c,w))) for v,w in zip(rows[k],rows[at])]
            pivots.append(j);at+=1
        if any(all(not v[0] for v in row[:4]) and row[4][0] for row in rows):return None
        sol=[(zero,one)]*4
        for i,j in enumerate(pivots):sol[j]=rows[i][4]
        try:values=[n/d for n,d in sol]
        except Exception:return None
        A=values[0]*x+values[1]*y+values[2];B=values[3]
        assert N==A*F0+B*G0
        return A,B,'four_column_linear_algebra'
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
        return small_linear_representation(N)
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
