# Last updated 2026-11-22 21:59 by X41 (Codex), independent assistant
"""Exact Qc graph, irreducibility and actual cross-product chart coverage.
Uses independent Singular polynomial arithmetic, no Groebner calculation.
"""
import json,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent

def main():
    names=['scaled_offset_T_Qcurve','scaled_offset_T_chart_cover','scaled_offset_T_alternative','scaled_offset_T_compact','scaled_offset_T_matrix','scaled_offset_T_pencil_cert']
    loaded=[read(n) for n in names];graph,cover,alt,model,old,cert=[d for d,p in loaded]
    for data in (graph,cover,alt):
        for name,digest in data['source_sha256'].items():assert files.sha(HERE/'runs'/name)==digest
    prior=HERE/'runs/check_T_chart.json';previous=json.loads(prior.read_text());assert previous['passed']
    assert previous['sources'][files.ref(loaded[4][1])]==files.sha(loaded[4][1])
    polys=[];decl=[];checks=[]
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def check(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    def unit(name,text):add(name,text);checks.append('assertUnit('+name+');')
    for name,key in [('P','P'),('q','q'),('Lambda','P_leading_coefficient')]:add(name,model[key])
    add('Qc',graph['Qc']);add('GraphC',graph['C']);add('GraphD',graph['D']);add('Vold',graph['oldU_primitive'])
    add('GraphCommon',graph['linear_common']);unit('OldUnit',graph['oldU_removed_parameter_unit'])
    add('Uold',model['direction'][0]);check('Uold-OldUnit*Vold','OLD_U_PARAMETER_UNIT')
    for name,key in [('PCoeff','linear_identity_P_coefficient'),('VCoeff','linear_identity_U_coefficient'),('Vlead','oldU_leading')]:add(name,graph[key])
    check('GraphCommon*(GraphC*b+GraphD)-PCoeff*P-VCoeff*Vold','EXACT_GRAPH_SUBRESULTANT_IDENTITY')
    check('PCoeff-Vlead^2','SUBRESULTANT_LEADING_MULTIPLIER')
    for rec in graph['graph_substitutions']:
        text=model['P'] if rec['label']=='P' else graph['oldU_primitive'];name='Graph'+rec['label'];degree=rec['clearing_C_power'];groups={}
        for c,m in parse_terms(text):
            b=m.pop('b',0);assert b<=degree and set(m)<={'r','z'};groups.setdefault(b,[]).append(str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
        expr=[]
        for b,terms in groups.items():nm=add(name+'C'+str(b),'+'.join(terms));expr.append(nm+'*(-GraphD)^'+str(b)+'*GraphC^'+str(degree-b))
        add(name+'Quot',rec['Qc_quotient']);check('+'.join(expr)+'-Qc*'+name+'Quot','EXACT_GRAPH_SUBSTITUTION_'+rec['label'])
    checks+=['if(deg(gcd(GraphC,Qc))!=0 || deg(gcd(Vlead,Qc))!=0 || deg(gcd(GraphCommon,Qc))!=0){ERROR("GRAPH_DENOMINATOR_CONTAINS_QC_COMPONENT");}']
    groups={}
    for c,m in parse_terms(graph['Qc']):
        assert set(m)<={'r','z'};groups.setdefault(m.get('z',0),[]).append(str(c)+'*r^'+str(m.get('r',0)))
    for k,terms in groups.items():add('QcZ'+str(k),'+'.join(terms))
    checks.append('poly Zcontent=0;')
    for k in groups:checks.append('Zcontent=gcd(Zcontent,QcZ'+str(k)+');')
    degree=max(groups);assert degree==19
    add('QcSlice','+'.join(str(c)+'*z^'+str(i) for i,c in enumerate(graph['Qc_r6_slice'])))
    check('subst(Qc,r,6)-QcSlice','EXACT_FULL_DEGREE_QC_SLICE')
    checks += ['if(deg(Zcontent)!=0 || Zcontent==0 || deg(QcSlice)!=19){ERROR("PRIMITIVE_OR_DEGREE_QC_FAILED");}',
      'list Qfac=factorize(QcSlice);int j;int Nonconstant=0;for(j=1;j<=size(Qfac[1]);j++){if(deg(Qfac[1][j])>0){Nonconstant++;if(deg(Qfac[1][j])!=19 || Qfac[2][j]!=1){ERROR("QC_SLICE_REDUCIBLE");}}}if(Nonconstant!=1){ERROR("QC_SLICE_FACTOR_COUNT");}',
      'print("EXACT_QC_GRAPH_PRIMITIVITY_AND_IRREDUCIBLE_SLICE_OK");']
    oldrows={row['id']:row for row in old['restricted_matrix']};rowids={}
    for i,rec in enumerate(alt['compact_matrix']):
        rowids[rec['id']]=i;unit('CompactUnit'+str(i),rec['removed_parameter_unit']);power=rec['q_clearing_power'];assert power>=0
        for j,(text,oldtext) in enumerate(zip(rec['coefficients'],oldrows[rec['id']]['coefficients'])):
            add('M'+str(i)+'_'+str(j),text);add('OldM'+str(i)+'_'+str(j),oldtext)
            check('subst(M'+str(i)+'_'+str(j)+',b,q^2*B)*CompactUnit'+str(i)+'-q^'+str(power)+'*OldM'+str(i)+'_'+str(j),'ACTUAL_COMPACT_MATRIX_SOURCE_'+str(i)+'_'+str(j))
    for j,text in enumerate(alt['direction']):add('Alt'+str(j),text)
    add('AltCommon',alt['cross_common']);add('AltCommonNorm',graph['alternative_cross_common_norm'])
    check('resultant(P,AltCommon,b)-AltCommonNorm','EXACT_ALT_CROSS_CONTENT_NORM')
    checks += ['if(deg(gcd(AltCommonNorm,Qc))!=0){ERROR("ALT_ACTUAL_CROSS_CONTENT_NOT_GENERIC_UNIT");}']
    for rec in alt['kernel_identities']:
        i=rowids[rec['row']];add('AltQuot'+str(i),rec['P_quotient']);check('+'.join('M'+str(i)+'_'+str(j)+'*Alt'+str(j) for j in range(3))+'-P*AltQuot'+str(i),'EXACT_ALL_ALTERNATIVE_KERNEL_ROWS_'+str(i))
    assert len(alt['kernel_identities'])==len(rowids)==14
    running=0
    for k,rec in enumerate(cover['records']):
        a,b=[rowids[v] for v in rec['pair']];unit('CrossUnit'+str(k),rec['cross_common'])
        for j,ja,jb in ((0,1,2),(1,2,0),(2,0,1)):
            add('Cross'+str(k)+'_'+str(j),rec['actual_cross'][j]);add('Dir'+str(k)+'_'+str(j),rec['primitive_direction'][j])
            check('Cross'+str(k)+'_'+str(j)+'-M'+str(a)+'_'+str(ja)+'*M'+str(b)+'_'+str(jb)+'+M'+str(a)+'_'+str(jb)+'*M'+str(b)+'_'+str(ja),'ACTUAL_ROW_PAIR_CROSS_'+str(k)+'_'+str(j))
            check('Cross'+str(k)+'_'+str(j)+'-CrossUnit'+str(k)+'*Dir'+str(k)+'_'+str(j),'ACTUAL_CROSS_CONTENT_'+str(k)+'_'+str(j))
        # The old source direction and this primitive cross differ only by a
        # rational constant, checked coefficient by coefficient independently.
        targets=model['direction'] if k==0 else alt['direction'];ratios=[]
        for actual,target in zip(rec['primitive_direction'],targets):
            aa={tuple(sorted(m.items())):Fraction(c) for c,m in parse_terms(actual) if c};tt={tuple(sorted(m.items())):Fraction(c) for c,m in parse_terms(target) if c};assert aa.keys()==tt.keys()
            ratio=next(iter(aa.values()))/tt[next(iter(aa))];assert ratio and all(aa[e]==ratio*c for e,c in tt.items());ratios.append(ratio)
        assert len(set(ratios))==1
        for nr in rec['norms']:
            j=nr['component'];add('CrossNorm'+str(running),nr['norm']);unit('NormUnit'+str(running),nr['removed_parameter_unit']);add('PrimitiveNorm'+str(running),nr['primitive_norm'])
            check('resultant(P,Dir'+str(k)+'_'+str(j)+',b)-CrossNorm'+str(running),'ACTUAL_CROSS_COMPONENT_RESULTANT_'+str(running))
            check('CrossNorm'+str(running)+'-NormUnit'+str(running)+'*PrimitiveNorm'+str(running),'ONLY_PARAMETER_NORM_FACTORS_'+str(running))
            checks.append(('poly NormGcd=' if running==0 else 'NormGcd=gcd(NormGcd,')+'PrimitiveNorm'+str(running)+(';' if running==0 else ');'))
            add('StoredGcd'+str(running),cover['gcd_chain'][running]);check('NormGcd*leadcoef(StoredGcd'+str(running)+')-StoredGcd'+str(running)+'*leadcoef(NormGcd)','EXACT_CROSS_GCD_CHAIN_'+str(running))
            if running==2:check('NormGcd*leadcoef(Qc)-Qc*leadcoef(NormGcd)','OLD_CHART_ONLY_QC_CURVE')
            running+=1
    assert running==4
    checks+=['if(deg(NormGcd)!=0 || NormGcd==0){ERROR("ACTUAL_CHART_COVER_HAS_COMMON_CURVE");}',
      'print("ALL14_ALTERNATIVE_KERNEL_IDENTITIES_AND_ACTUAL_CROSS_CHART_COVER_OK");print("T_EXACT_BOUNDARY_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_T_boundaries_exact';parts=arithmetic_parts(base,polys,stamp)
    unitproc='proc assertUnit(poly f){if(f==0){ERROR("ZERO_UNIT");}list factors=r,z,r+8,r+16,r-2,r-8,2*r-3*z+6;int k;ideal d;for(k=1;k<=size(factors);k++){d=factors[k];attrib(d,"isSB",1);while(deg(f)>0 && reduce(f,d)==0){f=f/factors[k];}}if(deg(f)!=0 || f==0){ERROR("NONPARAMETER_CROSS_OR_ROW_UNIT");}return(1);}'
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(b,B,r,z),lp;ideal I;',unitproc]+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+checks)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'T_EXACT_BOUNDARY_CERTIFICATE_COMPLETE',seconds=300)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(path):files.sha(path) for d,path in loaded}|{files.ref(prior):files.sha(prior)},
      scope='Exact graph identities, primitive irreducible Qc, original compact matrix trace, alternative kernel pairings, actual cross contents and four norm gcds. Finite-fibre/properness checks are separate.',
      artifacts=[files.pack(path) for path in parts+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
