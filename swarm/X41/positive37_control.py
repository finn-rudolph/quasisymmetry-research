# Last updated 2026-11-22 17:07 by X41 (Codex), moving-family assistant
"""Targeted exact mod37 control: no Groebner calculation or broad census.

Reconstruct the conditional point, audit denominator reduction, compare against
the original J (independent scalar modular Gaussian elimination), and compute
the four-equation Jacobian. This script makes no unconditional Q claim.
"""
import gzip, hashlib, importlib.util, json, resource, subprocess, time
from fractions import Fraction
from pathlib import Path
from flint import fmpq_mpoly_ctx, nmod_poly, Ordering
from schur import parse_generic

HERE=Path(__file__).resolve().parent
P=37

def rref(rows, p=P):
    out=[list(map(lambda x:int(x)%p,row)) for row in rows]
    if not out:return out,[]
    pivots=[];at=0
    for j in range(len(out[0])):
        k=next((k for k in range(at,len(out)) if out[k][j]),None)
        if k is None:continue
        out[at],out[k]=out[k],out[at]
        inv=pow(out[at][j],-1,p)
        out[at]=[x*inv%p for x in out[at]]
        for k in range(len(out)):
            if k!=at and out[k][j]:
                c=out[k][j]
                out[k]=[(x-c*y)%p for x,y in zip(out[k],out[at])]
        pivots.append(j);at+=1
        if at==len(out):break
    return out,pivots

def determinant(rows,p=P):
    out=[row[:] for row in rows];ans=1
    for j in range(len(out)):
        k=next((k for k in range(j,len(out)) if out[k][j]%p),None)
        if k is None:return 0
        if j!=k:out[k],out[j]=out[j],out[k];ans=-ans
        c=out[j][j]%p;ans=ans*c%p;inv=pow(c,-1,p)
        for k in range(j+1,len(out)):
            t=out[k][j]*inv%p
            out[k]=[(x-t*y)%p for x,y in zip(out[k],out[j])]
    return ans%p

def ev_dict(poly,point):
    ans=0
    for m,co in poly.items():
        c=Fraction(str(co))
        if c.denominator%P==0:raise ValueError('nonintegral coefficient at37')
        v=c.numerator*pow(c.denominator,-1,P)%P
        for e,x in zip(m,point):v=v*pow(int(x),int(e),P)%P
        ans=(ans+v)%P
    return ans

def audit_poly(f):
    bad=sum(int(c.q)%P==0 for c in f.coeffs())
    return bad

def main():
    t0=time.time();cp=HERE/'runs/candidate_presentation.json'
    c=json.loads(cp.read_text());q=json.loads((HERE/'runs/quadratic_elimination.json').read_text())
    reduced=json.loads(gzip.decompress((HERE/'runs/reduced_L11.json.gz').read_bytes()))
    names=c['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    parse=lambda s:parse_generic(s,ctx,names)
    coords={'h0':1,'g0':19,'a2v':13,'a3v':33,**{f'a{k}v':0 for k in range(4,9)}}
    at=lambda f:ev_dict(f.to_dict(),[coords[n] for n in names])
    audit={};bad_reduced=[]
    for kind,entries in [('candidate_residual',[(r['label'],r['poly']) for r in c['residual']]),
                         ('candidate_pivot',[(r['variable']+part,r[part]) for r in c['pivots'] for part in ['numerator','denominator']]),
                         ('low_maps',list(c['low_numerators'].items())+ [('den',c['low_denominator'])]),
                         ('reduced_pivot',[(n+':'+k,s) for n,r in reduced['pivots'] for k,s in r['r'].items()]),
                         ('reduced_residual',[(r['lab']+':'+k,s) for r in reduced['residual'] for k,s in r['r'].items()])]:
        bad=[(lab,audit_poly(parse(s))) for lab,s in entries if audit_poly(parse(s))]
        audit[kind]={'entries':len(entries),'bad_denominator37':bad}
    print('DENOMINATOR AUDIT',audit,flush=True)
    denominator_values={}
    for pv in c['pivots']:
        den=at(parse(pv['denominator']));assert den
        denominator_values[pv['variable']]=den
        coords[pv['variable']]=at(parse(pv['numerator']))*pow(den,-1,P)%P
    lowden=at(parse(c['low_denominator']));assert lowden
    normal={n:at(parse(s))*pow(lowden,-1,P)%P for n,s in c['low_numerators'].items()}
    for name,row in reversed(reduced['pivots']):
        coeff={n:at(parse(s)) for n,s in row['r'].items()}
        assert coeff[name];denominator_values['normal:'+name]=coeff[name]
        normal[name]=-sum(v*normal[n] for n,v in coeff.items() if n!=name)*pow(coeff[name],-1,P)%P
    assert set(normal)==set(reduced['cols'])
    residual_values=[{'stage':r['stage'],'label':r['label'],'value':at(parse(r['poly']))} for r in c['residual']]
    assert not any(x['value'] for x in residual_values)
    print('POINT',coords,'NORMAL',normal,'all candidate residuals zero',flush=True)
    # Direct original coefficient evaluator. No reduced row is used in this test.
    source=HERE/'prior/runs/J_L11.json.gz';original=json.loads(gzip.decompress(source.read_bytes()))
    fullnames=original['names'];ocols=original['cols'];ix=[fullnames.index(n) for n in names]
    allrows=[];original_denbad=[];original_values=[];count=0
    for stage,label,row in original['rows']:
        result=[]
        for name in ocols:
            terms={}
            for mon,text in row.get(name,{}).items():
                m=tuple(map(int,mon.split(',')));coef=Fraction(text);count+=1
                if coef.denominator%P==0:original_denbad.append((stage,label,name,text))
                assert all(not e or j in ix for j,e in enumerate(m))
                terms[tuple(m[j] for j in ix)]=coef
            result.append(ev_dict(terms,[coords[n] for n in names]))
        allrows.append(result)
        original_values.append({'stage':stage,'label':label,'value':sum(v*normal[n] for v,n in zip(result,ocols))%P})
    assert not original_denbad
    ranks=[]
    for stage in [10,11]:
        rr=[v for v,source in zip(allrows,original['rows']) if source[0]<=stage]
        used=[j for j in range(len(ocols)) if any(row[j] for row in rr)]
        rk=len(rref(rr)[1]);without=[[x for n,x in zip(ocols,row) if n!='s0'] for row in rr]
        ranks.append({'stage':stage,'rows':len(rr),'columns':len(ocols),'rank':rk,'rank_without_s0':len(rref(without)[1]),'nonzero_columns_at_point':[ocols[j] for j in used]})
    failed=[r for r in original_values if r['value']]
    print('ORIGINAL J',ranks,'failed_rows',failed,'coefficient_count',count,flush=True)
    assert not failed
    F,G=[parse(q[k]) for k in ['F','G']]
    Hs=[parse(next(r['poly'] for r in c['residual'] if r['label']==lab)) for lab in ['D[0,0,7]','D[6,0,1]']]
    order=['a2v','a3v','h0','g0'];J=[[at(f.derivative(names.index(n))) for n in order] for f in [F,G]+Hs]
    unique=list(dict.fromkeys(r['poly'] for r in c['residual'] if r['poly']!='0'))
    J13=[[at(parse(s).derivative(names.index(n))) for n in order] for s in unique]
    det=determinant(J)
    print('JACOBIAN',J,'det',det,'rank4',len(rref(J)[1]),'rank13',len(rref(J13)[1]),flush=True)
    guards={s:at(parse(s)) for s in ['h0','g0','g0+8*h0','g0+16*h0','g0-2*h0','g0-8*h0','g0+6*h0','2*h0-g0']}
    guards['D']=1
    for s in ['h0','g0','g0+8*h0','g0+16*h0','g0-2*h0','g0-8*h0']:guards['D']=guards['D']*guards[s]%P
    guards['U']=at(parse(q['U']));guards['V']=at(parse(q['V']))
    graph=json.loads((HERE/'runs/graph_stage11.json').read_text())
    e41=next(s for s,e in graph['graph_resultant_factorization']['factors'] if parse(s).total_degree()==41)
    guards['E41']=at(parse(e41));guards['Res(P,U)']=at(parse(graph['graph_resultant']))
    necessity={}
    for tag,filename in [('E','offset_linear_certificate.json.gz'),('K','offset11_linear_certificate.json.gz')]:
        cert=json.loads(gzip.decompress((HERE/'runs'/filename).read_bytes()))
        factors=[(parse(s),e) for s,e in cert['determinant_factors']]
        largest=max(factors,key=lambda z:len(z[0]))[0]
        necessity[tag]=at(largest)
        necessity[tag+'_denominator37']=audit_poly(largest)
        necessity[tag+'_factor_values']=[{'terms':len(f),'value':at(f),'exponent':e} for f,e in factors]
    C=parse('416*h0^5 - 2024*h0^4*g0 + 1684*h0^3*g0^2 + 208*h0^3 - 413*h0^2*g0^3 - 392*h0^2*g0 + 288*h0^2*a2v + 116*h0*g0^2 - 192*h0*g0*a2v - 28*h0 + 9*g0 - 16*a2v')
    necessity['C']=at(C)
    print('NECESSITY GUARDS',necessity,flush=True)
    nonic=parse(q['P']);coeffs=[0]*10
    for mon,co in nonic.to_dict().items():
        mm=list(mon);degree=mm[names.index('a2v')];mm[names.index('a2v')]=0
        coeffs[degree]=(coeffs[degree]+ev_dict({tuple(mm):co},[coords[n] for n in names]))%P
    pn=nmod_poly(coeffs,P);co,factors=pn.factor();fac=[{'coefficients':[int(v) for v in f.coeffs()],'degree':f.degree(),'power':int(e),'text':str(f)} for f,e in factors]
    print('GUARDS',guards,'NONIC FACTORS',fac,flush=True)
    # Rational points are tiny (37^2) and provide an independent solver check.
    fgterms=[f.to_dict() for f in [F,G]];p19=[coords[n] for n in names];solutions=[]
    for x in range(P):
        for y in range(P):
            p19[2]=x;p19[3]=y
            if all(ev_dict(f,p19)==0 for f in fgterms):solutions.append([x,y])
    assert [13,33] in solutions
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','p':P,'point':coords,'normal':normal,'candidate_source_sha256':hashlib.sha256(cp.read_bytes()).hexdigest(),
         'original_source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'denominator_audit':audit,'original_coefficients':count,
         'original_denominator37':original_denbad,'candidate_pivot_values':denominator_values,'candidate_residual_values':residual_values,
         'original_ranks':ranks,'original_residual_values':original_values,'jacobian_order':order,'jacobian4':J,'jacobian4_determinant':det,
         'jacobian13_rank':len(rref(J13)[1]),'guards':guards,'necessity_guards':necessity,'nonic_coefficients':coeffs,'nonic_factors':fac,'stage10_rational_points':solutions,
         'elapsed_seconds':time.time()-t0,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
         'scope':'Exact single-prime arithmetic control. Hensel and Qbar conclusions require the separately written rational ideal identities and reconstruction proof.'}
    target=HERE/'runs/positive37_control.json';target.write_text(json.dumps(out,indent=2)+'\n')
    print('DONE',target.name,'seconds',round(time.time()-t0,3),'rss_kb',out['rss_kb'],flush=True)

if __name__=='__main__':main()
