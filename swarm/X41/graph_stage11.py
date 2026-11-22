# Last updated 2026-11-22 16:37 by X41 (Codex), moving-family assistant
"""Exact graph guard and conditional stage11 residues; no Groebner computation."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive
HERE=Path(__file__).resolve().parent

def main():
    start=time.time();qp=HERE/'runs'/'quadratic_elimination.json';cp=HERE/'runs'/'candidate_presentation.json'
    q=json.loads(qp.read_text());c=json.loads(cp.read_text());names=['h0','g0','a2v','a3v']
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);h,g,x,y=ctx.gens()
    zero,one=ctx.constant(0),ctx.constant(1);parse=lambda s:parse_generic(s,ctx,names)
    P,U,V=[parse(q[k]) for k in ['P','U','V']]
    guard=h*g*(g+8*h)*(g+16*h)*(g-2*h)*(g-8*h)*(g+6*h)
    def coeffs(f,j):
        out={}
        for m,co in f.to_dict().items():
            k=int(m[j]);m=list(m);m[j]=0;out.setdefault(k,{})[tuple(m)]=co
        return {k:ctx.from_dict(v) for k,v in out.items()}
    lead=coeffs(P,2)[9]
    print('BEGIN graph resultant degree9 bydegree3',flush=True)
    RU=P.resultant(U,'a2v')
    print('GRAPH_RESULTANT terms',len(RU),'degree',RU.total_degree(),'seconds',round(time.time()-start,3),
          'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    assert not any(RU.degrees()[2:]);assert RU
    co,fs=RU.factor()
    factors={'rational_content':str(co),'factors':[[str(f),int(e)] for f,e in fs]}
    print('GRAPH_FACTORS content',co,'factors',
          [(str(f) if len(str(f))<100 else 'saved in JSON',int(e),int(f.total_degree()),len(f)) for f,e in fs],flush=True)
    # Independent resultant relation because P modulo U equals V^2/(2654208*g^2).
    uv=U.resultant(V,'a2v');lu=coeffs(U,2)[int(U.degrees()[2])]
    content=parse(q['resultant_parameter_content'])
    assert RU*content**3==-lu*uv**2
    print('GRAPH_RESULTANT independently checked via Res(U,V)^2',flush=True)
    def clean(f):
        if not f:return zero,one
        original=f
        while True:
            d=f.gcd(guard)
            if d.is_constant():break
            f=f/d
        f=primitive(f)
        removed=original/f
        assert not any(removed.degrees()[2:])
        return f,removed
    residuals=[]
    unique={}
    for row in c['residual']:
        if row['stage']!=11 or row['poly']=='0':continue
        unique.setdefault(row['poly'],[]).append(row['label'])
    for i,(text,labels) in enumerate(unique.items()):
        f=parse(text);cs=coeffs(f,3);dy=max(cs)
        raw=sum((p*(-V)**k*U**(dy-k) for k,p in cs.items()),zero)
        r,removed=clean(raw);M=one;Q=zero;S=removed
        # Certificate M*raw=Q*P+S*r; every scalar multiplier is a parameter unit
        # on the explicitly stated guard chart.
        steps=0
        while r and r.degrees()[2]>=9:
            deg=int(r.degrees()[2]);lc=coeffs(r,2)[deg]
            rr=lead*r-lc*x**(deg-9)*P
            rr,fac=clean(rr)
            M=lead*M;Q=lead*Q+S*lc*x**(deg-9);S=S*fac;r=rr;steps+=1
        assert M*raw==Q*P+S*r
        assert not r or r.degrees()[2]<9
        residuals.append({'labels':labels,'a3_denominator_power':dy,'pseudo_steps':steps,
                          'remainder':str(r),'M':str(M),'Q':str(Q),'S':str(S)})
        print('STAGE11',i,'labels',labels,'raw_terms',len(raw),'remainder_terms',len(r),
              'a2degree',r.degrees()[2] if r else -1,'steps',steps,'seconds',round(time.time()-start,3),
              'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>204800:
            print('LIGHTWEIGHT_MEMORY_THRESHOLD; preserve partial data and inform parent',flush=True);break
    nonzero={row['remainder'] for row in residuals if row['remainder']!='0'}
    print('DISTINCT NONZERO STAGE11 REMAINDERS',len(nonzero),flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_quadratic_sha256':hashlib.sha256(qp.read_bytes()).hexdigest(),
         'source_presentation_sha256':hashlib.sha256(cp.read_bytes()).hexdigest(),'names':names,'P':str(P),'U':str(U),'V':str(V),
         'graph_resultant':str(RU),'graph_resultant_factorization':factors,'Res_U_V':str(uv),
         'additional_parameter_chart':'6*h0+g0 != 0 and graph_resultant != 0, in addition to priorD',
         'residuals':residuals,'scope':'Exact CONDITIONAL residues and graph guard; low-normal necessity unproved; excluded parameter strata retained for separate analysis.',
         'residue_identity':'M * U^dy * f(a2,-V/U) = Q * P + S * remainder. M,S are units on priorD*(6h+g)!=0.'}
    dest=HERE/'runs'/'graph_stage11.json';text=json.dumps(out,separators=(',',':'))+'\n'
    if len(text.encode())>1900000:
        dest=Path(str(dest)+'.gz')
        with gzip.open(dest,'wt') as f:f.write(text)
    else:dest.write_text(text)
    print('DONE',dest.name,'bytes',dest.stat().st_size,'sha256',hashlib.sha256(dest.read_bytes()).hexdigest(),
          'seconds',round(time.time()-start,3),flush=True)
    assert dest.stat().st_size<2000000
if __name__=='__main__':main()
