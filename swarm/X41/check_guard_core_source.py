# Last updated 2026-11-22 22:22 by X41 (Codex), independent assistant
"""Independent original-source construction of the full on-support z bound.
Exact polynomial identities and small Sylvester resultants only; no GB.
"""
import argparse,json,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read,expanded
from check_guard_on_exact import determinant,univ
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=('g_m16','g_m8','g_2','g_8'),required=True);args=ap.parse_args();line=args.line;degree=37 if line=='g_2' else 38
    loaded=[read(n) for n in ['guard_explicit_'+line+'_core','guard_on_factor_'+line,'guard_on_finite_'+line+'_p65521_sans'+str(degree),'guard_module_'+line+'_d3_rank'+('_subset' if line=='g_2' else ''),'guard_offsets_'+line,'guard_rank_elim_'+line,'guard_function_cover_'+line]]
    core,factors,on,module,source,el,fc=[d for d,path in loaded];n=len(source['normal_names']);names=source['names']+['delta'];polys=[];decl=[];checks=[]
    previous=HERE/'runs'/('check_guard_sources_'+line+'.json');prior=json.loads(previous.read_text());assert prior['passed']
    for d,path in loaded[3:6]:assert prior['sources'][files.ref(path)]==files.sha(path)
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    def cleartext(text,power,prefix,offsets=None):
        groups={}
        for c,m in parse_terms(text):
            a=m.pop('A',0);assert a<=power;d=sum(m.pop('e'+str(j),0) for j in range(n)) if offsets is None else 0
            if offsets is None:assert d==0
            groups.setdefault(a,[]).append(str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
        return '+'.join(add(prefix+'C'+str(a),'+'.join(terms))+'*(-AConst)^'+str(a)+'*ADen^'+str(power-a) for a,terms in groups.items()) or '0'
    def sourceimage(text,power,directions,prefix):
        groups={}
        for c,m in parse_terms(text):
            a=m.pop('A',0);ds=tuple(m.pop('e'+str(j),0) for j in range(n));assert a<=power and set(m)<={'B','z'}
            groups.setdefault((a,ds),[]).append(str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
        return '+'.join(add(prefix+'C'+str(i),'+'.join(terms))+'*(-AConst)^'+str(a)+'*ADen^'+str(power-a)+''.join('*'+v+'^'+str(e) for v,e in zip(directions,ds) if e)+'*delta^'+str(sum(ds)) for i,((a,ds),terms) in enumerate(groups.items())) or '0'
    for key,name in [('A_support','Support'),('A_denominator','ADen'),('A_constant','AConst')]:add(name,core[key])
    add('PriorSupport',fc['A_support']);eq('Support-PriorSupport','ACTUAL_PREVIOUS_LINEAR_SUPPORT');eq('Support-ADen*A-AConst','EXACT_LINEAR_SUPPORT_COEFFICIENTS')
    dz=on['D_zero_exclusion']
    for key,name in [('D','BezD'),('C','BezC'),('s','BezS'),('t','BezT'),('removed_W_factor','RemovedD')]:add(name,dz[key])
    eq('BezD-ADen','D_SOURCE');eq('BezC-AConst','C_SOURCE');eq('BezS*ADen+BezT*AConst-1','NO_AFFINE_SUPPORT_AT_D_ZERO')
    for i,rec in enumerate(el['necessary_polynomials']):add('Necessary'+str(i),rec['polynomial'])
    for i,rec in enumerate(on['necessary_backgrounds']):
        idx=rec['source_index'];assert idx==i;power=rec['A_clearing_power'];add('NecessaryCleared'+str(i),rec['polynomial']);eq('NecessaryCleared'+str(i)+'-('+cleartext(el['necessary_polynomials'][idx]['polynomial'],power,'NC'+str(i))+')','ACTUAL_NECESSARY_A_CLEARING_'+str(i))
    cover=core['B_cover'];idx=cover['source_index'];power=cover['A_clearing_power'];add('Praw',cover['raw']);add('Punit',cover['normalizing_factor']);add('Ppoly',cover['polynomial']);add('Plead',cover['leading']);eq('Praw-('+cleartext(el['necessary_polynomials'][idx]['polynomial'],power,'BP')+')','ACTUAL_CORE_B_COVER_SOURCE');eq('Praw-Punit*Ppoly','B_COVER_PARAMETER_NORMALIZATION')
    coeff={}
    for c,m in parse_terms(cover['polynomial']):coeff.setdefault(m.pop('B',0),[]).append(str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
    assert max(coeff)==3;add('ActualPlead','+'.join(coeff[3]));eq('Plead-ActualPlead','TRUE_CUBIC_LEADING')
    cleared=[]
    for i,rec in enumerate(core['kernel']['selected_rows']):
        row=module['linear_rows'][rec['row_index']]['coefficients'];out=[]
        for j,text in enumerate(rec['coefficients']):
            name=add('ClearM'+str(i)+'_'+str(j),text);out.append(name);eq(name+'-('+cleartext(row[j],rec['A_clearing_power'],'CM'+str(i)+'_'+str(j))+')','ACTUAL_SELECTED_MATRIX_CLEARING_'+str(i)+'_'+str(j))
        cleared.append(out)
    assert len(cleared)==n-1
    for j,text in enumerate(core['kernel']['raw_cofactors']):add('RawW'+str(j),text);eq('RawW'+str(j)+'-('+str((-1)**j)+'*('+determinant([[row[k] for k in range(n) if k!=j] for row in cleared])+'))','ACTUAL_RAW_COFACTOR_'+str(j))
    required=[('A leading coefficient','ADen'),('B-cover parameter content','Punit'),('B-cover leading coefficient','Plead')]
    def reduction(rec,raws,prefix,label):
        add(prefix+'Unit',rec['normalizing_factor']);required.append((label,prefix+'Unit'));out=[]
        assert len(raws)==len(rec['remainders'])==len(rec['quotients'])
        for j,(text,q) in enumerate(zip(rec['remainders'],rec['quotients'])):
            rem=add(prefix+'Rem'+str(j),text);quo=add(prefix+'Quot'+str(j),q);out.append(rem);eq('Plead^'+str(rec['common_leading_power'])+'*('+raws[j]+')-'+prefix+'Unit*'+rem+'-Ppoly*'+quo,'ALIGNED_PSEUDO_REDUCTION_'+prefix+'_'+str(j))
        return out
    reduced=reduction(core['kernel']['reduction'],['RawW'+str(j) for j in range(n)],'Kernel','kernel vector parameter content')
    add('PivotNorm',core['kernel']['pivot_norm']);eq('resultant(Ppoly,'+reduced[core['kernel']['free_offset']]+',B)-PivotNorm','EXACT_KERNEL_PIVOT_NORM');required.append(('kernel pivot norm','PivotNorm'))
    quad=[]
    for j,rec in enumerate(core['scalar_rows']):
        idx=rec['source_index'];text=source['rows'][idx]['polynomial'];assert all(sum(ex.get('e'+str(k),0) for k in range(n)) in (1,2) for co,ex in parse_terms(text))
        for k,t in enumerate(rec['raw_delta_linear_quadratic']):add('RawQuad'+str(j)+'_'+str(k),t)
        eq('RawQuad'+str(j)+'_0*delta+RawQuad'+str(j)+'_1*delta^2-('+sourceimage(text,rec['A_clearing_power'],reduced,'SQ'+str(j))+')','ACTUAL_ORIGINAL_REDUCED_KERNEL_QUADRATIC_'+str(j))
        quad.append(reduction(rec['reduction'],['RawQuad'+str(j)+'_'+str(k) for k in range(2)],'Quad'+str(j),'original row '+str(idx)+' parameter content'))
    add('RawCompat',core['compatibility']['raw']);eq('RawCompat-('+quad[0][0]+'*'+quad[1][1]+'-'+quad[1][0]+'*'+quad[0][1]+')','SCALAR_DELTA_COMPATIBILITY')
    compat=reduction(core['compatibility']['reduction'],['RawCompat'],'Compat','nonzero-offset compatibility parameter content')[0]
    add('CompatNorm',core['compatibility']['norm']);eq('resultant(Ppoly,'+compat+',B)-CompatNorm','EXACT_SCALAR_COMPATIBILITY_NORM');required.append(('nonzero-offset compatibility norm','CompatNorm'))
    rawquads=[]
    for j,rec in enumerate(on['raw_cofactor_quadratics']):
        idx=rec['source_index'];text=source['rows'][idx]['polynomial'];pair=[]
        for k,t in enumerate(rec['linear_quadratic']):pair.append(add('UniversalQuad'+str(j)+'_'+str(k),t))
        rawquads.append(pair);eq(pair[0]+'*delta+'+pair[1]+'*delta^2-('+sourceimage(text,rec['A_clearing_power'],['RawW'+str(k) for k in range(n)],'UQ'+str(j))+')','UNIVERSAL_ORIGINAL_RAW_COFACTOR_QUADRATIC_'+str(j))
    add('UniversalCompat',on['universal_compatibility']);eq('UniversalCompat-('+rawquads[0][0]+'*'+rawquads[1][1]+'-'+rawquads[1][0]+'*'+rawquads[0][1]+')','UNIVERSAL_NO_PIVOT_COMPATIBILITY')
    assert [r['label'] for r in core['parameter_factors']]==[r[0] for r in required]
    bound=[]
    for i,(rec,(label,name)) in enumerate(zip(core['parameter_factors'],required)):
        value=add('Bound'+str(i),rec['polynomial']);eq(name+'-leadcoef('+name+')*'+value,'ALL_PARAMETER_DIVISORS_RETAINED_'+str(i));bound.append(value)
    checks+=['poly BoundProduct='+ '*'.join(bound)+';while(subst(BoundProduct,z,0)==0){BoundProduct=BoundProduct/z;}BoundProduct=BoundProduct/gcd(BoundProduct,diff(BoundProduct,z));BoundProduct=BoundProduct/leadcoef(BoundProduct);']
    product=[]
    for i,rec in enumerate(factors['factors']):name=add('Factor'+str(i),univ(rec['coefficients']));product.append(name+'^'+str(rec['exponent']))
    eq('BoundProduct-('+factors['scalar']+'*'+'*'.join(product)+')','FULL_RATIONAL_PARAMETER_FACTOR_PRODUCT')
    omit=on['explicit_rational_factor_excluded'];assert omit['degree']==degree;add('Omitted',univ(omit['coefficients']));add('Complement',univ(on['branches'][0]['W_rational']));eq('BoundProduct-RemovedD*Omitted*Complement','ALL_PARAMETER_COMPONENTS_ACCOUNTED')
    checks.append('poly Dgcd=gcd(BoundProduct,ADen);');eq('Dgcd-leadcoef(Dgcd)*RemovedD','EXACT_IMPOSSIBLE_D_FACTOR');checks+=['print("ALL_SOURCE_COFACTORS_PSEUDO_REDUCTIONS_AND_NORMS_OK");print("UNIVERSAL_COMPATIBILITY_AND_EXHAUSTIVE_FACTOR_BOOKKEEPING_OK");print("GUARD_CORE_SOURCE_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_guard_core_source_'+line);parts=arithmetic_parts(base,polys,stamp)
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R=0,('+','.join(names)+'),lp;short=0;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+checks)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'GUARD_CORE_SOURCE_CERTIFICATE_COMPLETE',seconds=180)
    report.update(updated=stamp+' by X41 (Codex)',line=line,sources={files.ref(path):files.sha(path) for d,path in loaded}|{files.ref(previous):files.sha(previous)},artifacts=[files.pack(path) for path in parts+[script,log]],scope='Exact source support, all background/row substitutions, raw cofactor universal compatibility, aligned reductions, small norms, all parameter factors and complement accounting. Off-support bounds and finite arithmetic tree replay are separate.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('LINE',line,'PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
