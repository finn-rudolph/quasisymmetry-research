# Last updated 2026-11-22 16:33 by X41 (Codex), moving-family assistant
"""Light exact resultant of the two conditional quadratics in a3.
Does not assert necessity of the low-normal candidates or discard exceptional loci.
"""
import hashlib,itertools,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive
HERE=Path(__file__).resolve().parent

def main():
    start=time.time();path=HERE/'runs'/'candidate_presentation.json';d=json.loads(path.read_text())
    names=['h0','g0','a2v','a3v'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    zero,one=ctx.constant(0),ctx.constant(1);h,g,x,y=ctx.gens()
    parse=lambda s:parse_generic(s,ctx,names)
    texts9={r['poly'] for r in d['residual'] if r['stage']<=9 and r['poly']!='0'}
    texts10={r['poly'] for r in d['residual'] if r['stage']<=10 and r['poly']!='0'}
    assert len(texts9)==1 and len(texts10)==2
    F=parse(next(iter(texts9)));G=parse(next(iter(texts10-texts9)))
    def coeffs(f,j):
        result={}
        for m,c in f.to_dict().items():
            k=int(m[j]);m=list(m);m[j]=0
            result.setdefault(k,{})[tuple(m)]=c
        return {k:ctx.from_dict(v) for k,v in result.items()}
    A=coeffs(F,3);B=coeffs(G,3);assert max(A)==max(B)==2
    a,b,c=[A.get(i,zero) for i in (2,1,0)]
    e,f,l=[B.get(i,zero) for i in (2,1,0)]
    U=a*f-e*b;V=a*l-e*c
    assert a*G-e*F==U*y+V
    R=a*V*V-b*V*U+c*U*U
    resultant=R/a
    assert a*resultant==R
    assert e*V*V-f*V*U+l*U*U==e*resultant
    # Independent four-by-four determinant formula, evaluated without division.
    M=[[a,b,c,zero],[zero,a,b,c],[e,f,l,zero],[zero,e,f,l]]
    determinant=zero
    for p in itertools.permutations(range(4)):
        sign=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
        term=ctx.constant(sign)
        for i in range(4):term*=M[i][p[i]]
        determinant+=term
    assert determinant==resultant
    C=coeffs(resultant,2);content=next(iter(C.values()))
    for co in C.values():content=content.gcd(co)
    P=primitive(resultant/content)
    multiplier=resultant/P
    assert not any(multiplier.degrees()[2:])
    degree=int(P.degrees()[2]);pc=coeffs(P,2);lead=pc[degree]
    common=U.gcd(V);un=U/common;vn=V/common
    print('RESULTANT checked two independent formulas; seconds',round(time.time()-start,3),flush=True)
    print('P degree_a2',degree,'terms',len(P),'total_degree',P.total_degree(),flush=True)
    print('U degree_a2',U.degrees()[2],'terms',len(U),'V degree_a2',V.degrees()[2],'terms',len(V),flush=True)
    print('U,V common',common,'reduced Udegree',un.degrees()[2],flush=True)
    print('PARAMETER content',multiplier,flush=True)
    print('P leading coefficient',lead,flush=True)
    factors={}
    for label,poly in [('resultant_parameter_content',multiplier),('P_leading',lead),('U_V_common',common)]:
        if any(poly.degrees()[2:]):
            factors[label]={'unfactored':str(poly),'reason':'contains background coordinate; retained, not discarded'}
            continue
        co,fs=poly.factor()
        factors[label]={'rational_content':str(co),'factors':[[str(q),int(k)] for q,k in fs]}
        print('FACTORS',label,factors[label],flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
         'names':names,'F':str(F),'G':str(G),'F_y_coefficients':{str(i):str(p) for i,p in A.items()},
         'G_y_coefficients':{str(i):str(p) for i,p in B.items()},'U':str(U),'V':str(V),
         'UV_common':str(common),'U_reduced':str(un),'V_reduced':str(vn),
         'resultant':str(resultant),'resultant_parameter_content':str(multiplier),'P':str(P),'P_degree':degree,
         'P_leading':str(lead),'parameter_factorizations':factors,
         'identities_checked':['a*G-e*F=U*y+V','a*V^2-b*V*U+c*U^2=a*resultant',
                               'e*V^2-f*V*U+l*U^2=e*resultant','det4Sylvester=resultant'],
         'scope':'Exact CONDITIONAL elimination. Resultant content, U=0, leading-coefficient=0 loci are retained; low-normal necessity not proved.',
         'finite_flat_candidate_guard':'PriorD * resultant_parameter_content * P_leading * Res_a2(P,U_reduced), with U,V common also nonzero unless separately checked.'}
    dest=HERE/'runs'/'quadratic_elimination.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n')
    print('DONE bytes',dest.stat().st_size,'sha256',hashlib.sha256(dest.read_bytes()).hexdigest(),
          'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'seconds',round(time.time()-start,3),flush=True)
    assert dest.stat().st_size<2000000
if __name__=='__main__':main()
