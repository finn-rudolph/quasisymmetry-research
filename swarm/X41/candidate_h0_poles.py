# Last updated 2026-11-22 17:36 by X41 (Codex), moving-family assistant
"""Light exact first divisibility test for remaining h poles in the FG algebra."""
import argparse,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--maps',default='candidate_maps');ap.add_argument('--tag',default='candidate_h0_poles');args=ap.parse_args()
    assert args.maps.replace('_','').isalnum() and args.tag.replace('_','').isalnum()
    t=time.time();mp=HERE/'runs'/f'{args.maps}.json';d=json.loads(mp.read_text())
    qp=HERE/'runs/quadratic_elimination.json';q=json.loads(qp.read_text())
    names=d['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);h,g,x,y,a8=ctx.gens();zero=ctx.constant(0)
    parse=lambda s:parse_generic(s,ctx,names)
    ath0=lambda f:f.compose(zero,g,x,y,a8)
    P,U,V=[ath0(parse(q[k])) for k in ['P','U','V']]
    def coefficients(f,j):
        ds={}
        for m,c in f.to_dict().items():
            mm=list(m);k=int(mm[j]);mm[j]=0;ds.setdefault(k,{})[tuple(mm)]=c
        return {k:ctx.from_dict(v) for k,v in ds.items()}
    lead=coefficients(P,2)[9];records=[]
    for name,m in d['normal_maps'].items():
        den=parse(m['denominator'])
        if den.degrees()[0]<=0:continue
        num=ath0(parse(m['numerator']));cs=coefficients(num,3);dy=max(cs,default=0)
        raw=sum((f*(-V)**k*U**(dy-k) for k,f in cs.items()),zero)
        r=raw;M=ctx.constant(1);Q=zero
        while r and r.degrees()[2]>=9:
            deg=int(r.degrees()[2]);lc=coefficients(r,2)[deg]
            Q=lead*Q+lc*x**(deg-9);M=lead*M;r=lead*r-lc*x**(deg-9)*P
        assert M*raw==Q*P+r
        rec={'variable':name,'h_denominator_order':int(den.degrees()[0]),'h0_numerator':str(num),'graph_denominator_power':dy,
             'remainder':str(r),'M':str(M),'Q':str(Q),'remainder_zero':not bool(r)}
        records.append(rec)
        print('H0_POLE',name,'h_order',rec['h_denominator_order'],'N0terms',len(num),'remainder_terms',len(r),
              'degreeX',int(r.degrees()[2]) if r else -1,'zero',not bool(r),flush=True)
    # Check the four old ratio-guard lines do not create a common F,G component.
    lines=[]
    for ratio in [-16,-8,2,8]:
        specialized=parse(q['P']).compose(h,ratio*h,x,y,a8)
        assert specialized
        lines.append({'ratio':ratio,'P_nonzero':True,'P_terms':len(specialized),'degree_a2':int(specialized.degrees()[2]),
                      'P':str(specialized),'F_a3_square_coefficient':str(-4608*(6+ratio)*h)})
    graph=json.loads((HERE/'runs/graph_stage11.json').read_text());ru=ath0(parse(graph['graph_resultant']));assert ru
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_maps_sha256':hashlib.sha256(mp.read_bytes()).hexdigest(),
         'source_quadratic_sha256':hashlib.sha256(qp.read_bytes()).hexdigest(),'names':names,'P0':str(P),'U0':str(U),'V0':str(V),
         'graph_resultant_at_h0':str(ru),'normal_poles':records,'ratio_lines':lines,
         'scope':'Nonzero h0 remainder proves the corresponding numerator is nonzero moduloFG on the generic g/graph chart, so that displayed h pole cannot be removed by FG congruence. Zero is only a first divisibility test.',
         'elapsed_seconds':time.time()-t,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    dest=HERE/'runs'/f'{args.tag}.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n')
    assert dest.stat().st_size<2000000
    print('DONE',dest.name,'bytes',dest.stat().st_size,'seconds',round(time.time()-t,3),'rss',out['rss_kb'],flush=True)

if __name__=='__main__':main()
