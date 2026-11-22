# Last updated 2026-11-22 17:09 by X41 (Codex), moving-family assistant
"""Exact targeted Hensel control through37^8; no rational reconstruction.

All polynomial evaluation uses fractions with explicitly unit denominators.
The reduced residual containing a37 denominator is never specialized.
"""
import gzip,hashlib,json,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic

HERE=Path(__file__).resolve().parent;P=37

def valuation(n):
    n=int(n)
    if n==0:return None
    k=0
    while n%P==0:k+=1;n//=P
    return k

def ev(terms,point,modulus):
    result=0
    for mon,co in terms:
        assert co.denominator%P
        term=co.numerator*pow(co.denominator,-1,modulus)%modulus
        for x,e in zip(point,mon):
            if e:term=term*pow(x,e,modulus)%modulus
        result=(result+term)%modulus
    return result

def solve(A,b,modulus):
    M=[a[:]+[c] for a,c in zip(A,b)];n=len(M)
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j]%P)
        M[i],M[j]=M[j],M[i];inv=pow(M[j][j],-1,modulus)
        M[j]=[x*inv%modulus for x in M[j]]
        for i in range(n):
            if i==j:continue
            t=M[i][j]
            M[i]=[(x-t*y)%modulus for x,y in zip(M[i],M[j])]
    assert all(M[i][j]==int(i==j) for i in range(n) for j in range(n))
    return [row[-1] for row in M]

def main():
    t0=time.time();cp=HERE/'runs/candidate_presentation.json'
    candidate=json.loads(cp.read_text());names=candidate['names']
    quad=json.loads((HERE/'runs/quadratic_elimination.json').read_text())
    reduced=json.loads(gzip.decompress((HERE/'runs/reduced_L11.json.gz').read_bytes()))
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    parse=lambda s:parse_generic(s,ctx,names)
    terms=lambda f:[(tuple(map(int,m)),Fraction(str(c))) for m,c in f.to_dict().items()]
    polys=[parse(quad[k]) for k in ['F','G']]+[parse(next(r['poly'] for r in candidate['residual'] if r['label']==lab)) for lab in ['D[0,0,7]','D[6,0,1]']]
    indices=[names.index(n) for n in ['a2v','a3v','h0','g0']]
    fterms=[terms(f) for f in polys];jterms=[[terms(f.derivative(j)) for j in indices] for f in polys]
    unique=list(dict.fromkeys(r['poly'] for r in candidate['residual'] if r['poly']!='0'))
    all13=[terms(parse(s)) for s in unique]
    background_maps=[(r['variable'],terms(parse(r['numerator'])),terms(parse(r['denominator']))) for r in candidate['pivots']]
    low_maps={n:terms(parse(s)) for n,s in candidate['low_numerators'].items()}
    low_den=terms(parse(candidate['low_denominator']))
    normal_maps=[(n,{k:terms(parse(s)) for k,s in r['r'].items()}) for n,r in reversed(reduced['pivots'])]
    op=HERE/'prior/runs/J_L11.json.gz';original=json.loads(gzip.decompress(op.read_bytes()))
    fullnames=original['names'];ix=[fullnames.index(n) for n in names]
    original_rows=[];coefficient_count=0
    for stage,label,row in original['rows']:
        entries={}
        for n,f in row.items():
            ts=[]
            for mon,text in f.items():
                m=tuple(map(int,mon.split(',')));co=Fraction(text);assert co.denominator%P;coefficient_count+=1
                ts.append((tuple(m[j] for j in ix),co))
            entries[n]=ts
        original_rows.append((stage,label,entries))
    del original
    guard_polys={s:terms(parse(s)) for s in ['h0','g0','g0+8*h0','g0+16*h0','g0-2*h0','g0-8*h0','g0+6*h0','2*h0-g0']}
    guard_polys['U']=terms(parse(quad['U']))
    graph=json.loads((HERE/'runs/graph_stage11.json').read_text())
    e41=next(s for s,e in graph['graph_resultant_factorization']['factors'] if parse(s).total_degree()==41)
    guard_polys['E41']=terms(parse(e41))
    for tag,filename in [('E','offset_linear_certificate.json.gz'),('K','offset11_linear_certificate.json.gz')]:
        cert=json.loads(gzip.decompress((HERE/'runs'/filename).read_bytes()))
        factors=[parse(s) for s,e in cert['determinant_factors']]
        guard_polys[tag]=terms(max(factors,key=len))
        guard_polys['C']=terms(next(f for f in factors if len(f)==12))
    # Explicit37 valuations of pseudo-reduction scalar coefficients. Their
    # values at lifts have valuation equal to the minimum coefficient valuation
    # only if no cancellation occurs; below evaluate the rationals exactly.
    scalar_certificates=[]
    for row in graph['residuals']:
        if row['remainder']=='0':
            for key in ['M','S']:
                f=parse(row[key]);cs=[Fraction(str(c)) for c in f.coeffs()]
                if cs:scalar_certificates.append({'labels':row['labels'],'key':key,'coefficient_min_v37':min(valuation(c.numerator)-valuation(c.denominator) for c in cs)})
    point=[1,19,13,33,0,0,0,0,0];exponent=1;records=[]
    for target_exponent in [2,4,8]:
        modulus=P**target_exponent;old_modulus=P**exponent
        before=[ev(f,point,modulus) for f in fterms]
        assert all(v%old_modulus==0 for v in before)
        J=[[ev(f,point,modulus) for f in row] for row in jterms]
        delta=solve(J,before,modulus)
        assert all(d%old_modulus==0 for d in delta)
        old=point[:]
        for j,d in zip(indices,delta):point[j]=(point[j]-d)%modulus
        assert all((point[j]-old[j])%old_modulus==0 for j in indices)
        after=[ev(f,point,modulus) for f in fterms];assert not any(after)
        allvalues=[ev(f,point,modulus) for f in all13]
        assert not any(allvalues),('other conditional row precision loss',target_exponent,allvalues)
        denominators={}
        for name,num,den in background_maps:
            dv=ev(den,point,modulus);assert dv%P;denominators[name]=dv
            point[names.index(name)]=ev(num,point,modulus)*pow(dv,-1,modulus)%modulus
        d=ev(low_den,point,modulus);assert d%P;denominators['low']=d
        normal={n:ev(f,point,modulus)*pow(d,-1,modulus)%modulus for n,f in low_maps.items()}
        for name,row in normal_maps:
            values={n:ev(f,point,modulus) for n,f in row.items()};den=values[name];assert den%P
            denominators['normal:'+name]=den
            normal[name]=-sum(v*normal[n] for n,v in values.items() if n!=name)*pow(den,-1,modulus)%modulus
        original_values=[{'stage':st,'label':lab,'residual':sum(ev(f,point,modulus)*normal[n] for n,f in row.items())%modulus} for st,lab,row in original_rows]
        failures=[r for r in original_values if r['residual']]
        assert not failures,('original J precision loss',target_exponent,failures)
        guards={n:ev(f,point,modulus) for n,f in guard_polys.items()};assert all(v%P for v in guards.values())
        record={'exponent':target_exponent,'modulus':modulus,'point':dict(zip(names,point)),'normal':normal,
                'four_residuals':after,'all13_residuals':allvalues,'original_nonzero_rows':failures,
                'original_rows_checked':len(original_values),'original_residual_valuation_lower_bound':target_exponent,
                'reconstruction_denominator_v37':{n:0 for n in denominators},'guards':guards,
                'newton_correction':dict(zip(['a2v','a3v','h0','g0'],delta))}
        records.append(record);exponent=target_exponent
        print('LIFT37^'+str(exponent),'point',record['point'],'all13 zero; original87 rows zero; all guards37-units',flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','original_source_sha256':hashlib.sha256(op.read_bytes()).hexdigest(),
         'candidate_source_sha256':hashlib.sha256(cp.read_bytes()).hexdigest(),'original_coefficient_count':coefficient_count,
         'records':records,'zero_graph_residual_scalar_valuations':scalar_certificates,
         'valuation_policy':'Every evaluated polynomial coefficient denominator and reconstruction denominator is explicitly checked to be a37-unit. The reduced T333 row is not evaluated. All87 original residuals are checked modulo the full37^n, with no precision loss.',
         'scope':'Finite exact congruences; no rational reconstruction. Existence of exact characteristic-zero lift follows separately from multivariate Hensel and rational ideal identities.',
         'elapsed_seconds':time.time()-t0,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    dest=HERE/'runs/hensel37_control.json';dest.write_text(json.dumps(out,indent=2)+'\n')
    print('DONE seconds',round(time.time()-t0,3),'rss_kb',out['rss_kb'],'bytes',dest.stat().st_size,flush=True)

if __name__=='__main__':main()
