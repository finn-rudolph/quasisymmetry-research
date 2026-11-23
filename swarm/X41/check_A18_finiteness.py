# Last updated 2026-11-22 22:38 by X41 (Codex), independent assistant
"""Independent A18 original-row, global-factor and exact-pencil replay."""
import json,math,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from check_guard_on_exact import determinant,univ
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    loaded=[read(n) for n in ['scaled_offset_module_cubic','scaled_offset_A18','scaled_offset_A18_extra','scaled_offset_A18_compact','scaled_offset_T_compact','scaled_offset_T']]
    module,old,extra,data,tmodel,tf=[d for d,path in loaded];previous=HERE/'runs/check_scaled_offset_module_cubic.json';pr=json.loads(previous.read_text());assert pr['passed'] and pr['sources'][files.ref(loaded[0][1])]==files.sha(loaded[0][1])
    for d in (old,extra,data):
        for name,digest in d['source_sha256'].items():assert files.sha(HERE/'runs'/name)==digest
    polys=[];decl=[];checks=[];serial=0
    def add(prefix,text):
        nonlocal serial
        serial+=1;name=prefix+str(serial);polys.append(text.replace('+-','-'));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    D=add('D',data['D']);N=add('N',data['N']);Lambda=add('Lambda',data['Lambda']);F=add('F',data['F']);Flc=add('Flc',data['F_leading']);T=add('Tsource',tf['T']);E=add('Esource',old['A18_leading']+'*A' if False else '0')
    d0=add('SourceD',old['A18_leading']);n0=add('SourceN',old['A18_constant']);eq(D+'-'+d0,'ACTUAL_A18_D');eq(N+'-'+n0,'ACTUAL_A18_N');lam0=add('ActualLambda',tmodel['P_leading_coefficient']);eq(Lambda+'-'+lam0,'ACTUAL_T_CUBIC_LEADING')
    terms={}
    for c,m in parse_terms(tf['T']):a=m.pop('A',0);assert a<=1;terms.setdefault(a,[]).append(str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
    t0=add('Tconstant','+'.join(terms[0]));t1=add('Tlinear','+'.join(terms[1]));eq('-'+t1+'*'+N+'+'+t0+'*'+D+'-('+data['T_on_A18_numerator_Lambda_scalar']+')*'+Lambda,'EXACT_T_ON_A18_LINK')
    checks+=['if(deg(gcd('+N+','+D+'))!=0 || deg(gcd('+Flc+','+Lambda+'))!=0 || deg(gcd('+D+','+Lambda+'))!=0){ERROR("A18_COEFFICIENT_OR_GLOBAL_NORM_COPRIMALITY");}']
    ids={rec['id']:i for i,rec in enumerate(module['linear_consequences'])};restricted=[]
    for i,rec in enumerate(old['restricted_rows']):
        source=module['linear_consequences'][ids[rec['id']]];power=rec['A18_leading_clearing_power'];unit=add('RowUnit',rec['removed_parameter_unit']);checks.append('assertUnit('+unit+','+D+');');out=[]
        for j,(raw,target) in enumerate(zip(source['coefficients'],rec['coefficients'])):
            targetname=add('Restricted',target);out.append(targetname);groups={}
            for c,m in parse_terms(raw):a=m.pop('A',0);assert a<=power;groups.setdefault(a,[]).append(str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
            expr='+'.join(add('SourceCoeff','+'.join(terms))+'*(-'+N+')^'+str(a)+'*'+D+'^'+str(power-a) for a,terms in groups.items());eq('('+expr+')-'+unit+'*'+targetname,'ACTUAL_RESTRICTED_ORIGINAL_ROW_'+str(i)+'_'+str(j))
        restricted.append(out)
    assert len(restricted)==14 and extra['restricted_rows']==old['restricted_rows']
    sourcecofactors={};sourceexpressions={}
    for group in data['records']:
        model=group['model'];src=old if model=='A18' else extra;G=add('MinorCommon',src['gcd']);checks.append('assertUnit('+G+','+D+');');sourcecofactors[model]=[];sourceexpressions[model]=[]
        for rec in group['records']:
            idx=rec['index'];minor=src['anchored_minors'][idx];stored=add('ActualMinor',minor['determinant']);eq(stored+'-('+determinant([restricted[i] for i in minor['row_indices']])+')','ACTUAL_SELECTED_MINOR_'+model+'_'+str(idx));cofactor=add('Cofactor',rec['source_cofactor']);eq(G+'*'+cofactor+'-'+stored,'ONLY_CHART_UNIT_MINOR_DIVISION_'+model+'_'+str(idx));sourcecofactors[model].append(cofactor);sourceexpressions[model].append(rec['source_cofactor'])
            compact=add('Compact',rec['compact']);eq(cofactor+'-subst('+compact+',B,'+D+'^2*B)','GLOBAL_D_COMPACTIFICATION_'+model+'_'+str(idx));q=add('PseudoQ',rec['P_quotient']);rem=add('LambdaRem',rec['remainder_over_Lambda']);eq(Flc+'^'+str(rec['pseudo_leading_power'])+'*'+compact+'-'+q+'*'+F+'-'+Lambda+'*'+rem,'GLOBAL_LAMBDA_NORM_DIVISOR_'+model+'_'+str(idx))
            if idx==0:eq(F+'-'+compact,'COMMON_COMPACT_QUADRATIC_'+model)
    fterms={}
    for co,m in parse_terms(data['F']):b=m.pop('B',0);fterms.setdefault(b,[]).append(str(co)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
    assert max(fterms)==2;lc=add('ActualFlc','+'.join(fterms[2]));eq(Flc+'-'+lc,'TRUE_COMPACT_QUADRATIC_LEADING');checks.append('print("ALL14_ORIGINAL_RESTRICTIONS_AND_GLOBAL_FACTORS_OK");')
    attained={};pencilcount=0
    for case in data['pencil_quotients']:
        fixed=case['fixed'];value=case['value'];free='z' if fixed=='r' else 'r';current=None;attained[fixed]=False
        for rec in case['quotient_pencils']:
            model=rec['model'];pd,pp=read('scaled_offset_resultant_'+model+'_'+fixed+str(value));loaded.append((pd,pp));assert pd['source_sha256'][('scaled_offset_A18' if model=='A18' else 'scaled_offset_A18_extra')+'.json.gz']==files.sha(loaded[1 if model=='A18' else 2][1]);p=next(v for v in pd['pencils'] if v['pair']==rec['pair']);i,j=p['pair'];aa,bb=[sourceexpressions[model][k] for k in (i,j)];coeffs=[]
            for text in (aa,bb):
                groups={}
                for co,m in parse_terms(text):b=m.pop('B',0);groups.setdefault(b,[]).append((co,m))
                coeffs.append([groups.get(k,[]) for k in range(max(groups)+1)])
            m,n=len(coeffs[0])-1,len(coeffs[1])-1;assert p['source_degrees']==[m,n];matrix=[]
            for k in range(n):matrix.append([[]]*k+coeffs[0]+[[]]*(n-k-1))
            for k in range(m):matrix.append([[]]*k+coeffs[1]+[[]]*(m-k-1))
            u,v=p['row_dual'],p['column_dual'];assert sum(u)+sum(v)==p['global_degree_upper_bound']
            for ri,row in enumerate(matrix):
                for ci,terms0 in enumerate(row):assert all(ex.get(free,0)<=u[ri]+v[ci] for co,ex in terms0)
            determinant0=add('StoredDet',univ(p['coefficients_ascending'],free));scale=math.prod(map(int,p['row_integer_denominators']));assert scale
            eq(str(scale)+'*resultant(subst('+sourcecofactors[model][i]+','+fixed+','+str(value)+'),subst('+sourcecofactors[model][j]+','+fixed+','+str(value)+'),B)-'+determinant0,'INDEPENDENT_EXACT_SOURCE_PENCIL_'+model+'_'+fixed+'_'+str(j))
            quotient=add('QuotientPencil',univ(rec['quotient_coefficients'],free));assert rec['D_power']==2*m*n and rec['Lambda_power']==2
            eq(determinant0+'-subst('+D+','+fixed+','+str(value)+')^'+str(rec['D_power'])+'*subst('+Lambda+','+fixed+','+str(value)+')^2*'+quotient,'EXACT_GLOBAL_FACTOR_PENCIL_DIVISION_'+model+'_'+fixed+'_'+str(j))
            degD=max(ex.get(free,0) for co,ex in parse_terms(data['D']));degL=max(ex.get(free,0) for co,ex in parse_terms(data['Lambda']));upper=p['global_degree_upper_bound']-2*m*n*degD-2*degL;assert upper==rec['global_quotient_degree_bound'];actual=len(rec['quotient_coefficients'])-1;assert actual==rec['quotient_degree'];attained[fixed]|=actual==upper
            if current is None:current='Gcd'+fixed;checks.append('poly '+current+'='+quotient+';')
            else:checks.append(current+'=gcd('+current+','+quotient+');')
            pencilcount+=1
        assert attained[fixed];checks.append('if(deg('+current+')!=0 || '+current+'==0){ERROR("A18_PENCIL_COMMON_FACTOR_'+fixed+'");}print("A18_FOUR_PENCILS_AND_DEGREE_ATTAINMENT_OK '+fixed+'");')
    assert pencilcount==8
    checks+=['print("A18_FINITE_PROJECTION_CERTIFICATE_COMPLETE");quit;']
    unitproc='proc assertUnit(poly f,poly D){if(f==0){ERROR("ZERO_LOCALIZATION_UNIT");}list factors=r,z,r+8,r+16,r-2,r-8,D;int k;ideal divs;for(k=1;k<=size(factors);k++){divs=factors[k];attrib(divs,"isSB",1);while(deg(f)>0 && reduce(f,divs)==0){f=f/factors[k];}}if(deg(f)!=0 || f==0){ERROR("UNLISTED_A18_LOCALIZATION_FACTOR");}return(1);}'
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_A18_finiteness';parts=arithmetic_parts(base,polys,stamp)
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R=0,(A,B,r,z),lp;short=0;ideal I;',unitproc]+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+checks)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'A18_FINITE_PROJECTION_CERTIFICATE_COMPLETE',seconds=10500)
    report.update(updated=stamp+' by X41 (Codex)',pencils=pencilcount,sources={files.ref(path):files.sha(path) for d,path in loaded}|{files.ref(previous):files.sha(previous)},artifacts=[files.pack(path) for path in parts+[script,log]],scope='Independent original-row restriction, only allowed units, actual minors, global D and Lambda resultant divisibility identities, all8 exact source pencils, degree bounds/attainment and both gcd1. Together with the written global-factor argument proves finite off-T rank-drop projection on A18=0, retaining finite D=N=0.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
