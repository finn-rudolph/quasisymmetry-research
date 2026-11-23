# Last updated 2026-11-22 23:10 by X41 (Codex), independent assistant
"""Independent finite covers and entire residue algebras for generic stage10.
Uses exact Singular resultant/gcd/coefficient algebra, no Groebner solve.
"""
import json,itertools,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from check_guard_on_exact import univ,determinant
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def outer(cs,v):return '+'.join(str(c)+'*A^'+str(j)+'*'+v+'^'+str(i) for i,row in enumerate(cs) for j,c in enumerate(row) if c) or '0'
def main():
    tags=['stage10_background_probe','stage10_leading_corank','stage10_tbranch_probe','stage10_jbranch_probe','stage10_jbranch_fibre','stage10_ers_fibre','stage10_candidate_rank','scaled_offsets_full10','scaled_offset_module_stage10_cubic','scaled_offset_scalar','scaled_offset_scalar09']
    loaded=[read(t) for t in tags];bg,corank,tp,jp,jf,ef,cf,source,module,scalar,scalar09=[q[0] for q in loaded]
    previous=HERE/'runs/check_stage10_sources.json';pr=json.loads(previous.read_text());assert pr['passed']
    for i in [0,7,8,9,10]:assert pr['sources'][files.ref(loaded[i][1])]==files.sha(loaded[i][1])
    polys=[];decl=[];qc=[];mc=[];serial=0;coefficient_count=0;unit_count=0
    def add(prefix,text):
        nonlocal serial,coefficient_count
        serial+=1;name=prefix+str(serial);text=text.replace('+-','-')
        for co,m in parse_terms(text):assert co.denominator%65521;coefficient_count+=1
        polys.append(text);decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def qeq(expr,label):qc.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    def meq(expr,label,mod=True):mc.append('if('+('reduce(('+expr+'),ModW)' if mod else '('+expr+')')+'!=0){ERROR("'+label+'");}')
    def at(name):return 'subst(subst('+name+',r,6),z,1)'
    def groups(text,var):
        out={}
        for co,m in parse_terms(text):k=m.pop(var,0);out.setdefault(k,[]).append(str(co)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
        return {k:'+'.join(v).replace('+-','-') for k,v in out.items()}
    def degrees(text,var):return max((m.get(var,0) for co,m in parse_terms(text)),default=-1)
    bp={k:add('Background'+k,s) for k,s in bg['polynomials'].items()};originals=[add('Original',r['polynomial']) for r in source['rows']];matrix=[[add('MatrixEntry',s) for s in row['coefficients']] for row in module['linear_consequences']]
    for k,text in bg['polynomials'].items():
        terms=parse_terms(text);w=max(m.get('A',0)+2*m.get('B',0) for co,m in terms);assert w==corank['weights'][k]
        top=[]
        for co,m in terms:
            if m.get('A',0)+2*m.get('B',0)!=w:continue
            m.pop('A',None);top.append(str(co)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
        qeq(add('TrueTop','+'.join(top))+'-'+add('RetainedTop',corank['top_forms'][k]),'WEIGHTED_TOP_FORM_'+k)
    model=json.loads((HERE/'runs/stage10_remaining_models.json').read_text());jpmodel=json.loads((HERE/'runs/stage10_jbranch_model.json').read_text())
    cw=model['leading_corank_witness'];common=add('InfinityCommon',cw['common']);qeq(add('ETop',corank['top_forms']['E'])+'-'+common+'*'+add('EQuot',cw['E_quotient']),'GENERIC_SYLVESTER_CORANK_E');qeq(add('STop',corank['top_forms']['S'])+'-'+common+'*'+add('SQuot',cw['S_quotient']),'GENERIC_SYLVESTER_CORANK_S');assert degrees(cw['common'],'B')>=1
    assert corank['weights']['E']*degrees(bg['polynomials']['S'],'B')+corank['weights']['S']*degrees(bg['polynomials']['E'],'B')-2*degrees(bg['polynomials']['E'],'B')*degrees(bg['polynomials']['S'],'B')==44
    resultants={}
    for rec in bg['pairs']:
        a,b=rec['pair'];texts=[bg['polynomials'][k] for k in (a,b)];coeff=[]
        for text in texts:
            dd=groups(text,'B');coeff.append([degrees(dd.get(i,'0'),'A') if i in dd else -1000000 for i in range(max(dd),-1,-1)])
        m,n=len(coeff[0])-1,len(coeff[1])-1;N=m+n;mat=[]
        for i in range(n):mat.append([-1000000]*i+coeff[0]+[-1000000]*(n-1-i))
        for i in range(m):mat.append([-1000000]*i+coeff[1]+[-1000000]*(m-1-i))
        assert mat==rec['degree_matrix'];dp={0:0}
        for row in mat:
            nd={}
            for mask,v in dp.items():
                for j,d in enumerate(row):
                    if mask>>j&1 or d<0:continue
                    key=mask|(1<<j);nd[key]=max(nd.get(key,-1000000),v+d)
            dp=nd
        assert dp[(1<<N)-1]==rec['generic_A_bound'];res=add('FibreResultant',rec['special_resultant']);resultants[(a,b)]=res
        qeq('resultant('+at(bp[a])+','+at(bp[b])+',B)-'+res,'EXACT_FIBRE_RESULTANT_'+a+b)
        assert degrees(rec['special_resultant'],'A')==rec['special_degree']
    assert next(r for r in bg['pairs'] if r['pair']==['E','J'])['generic_A_bound']==24
    assert next(r for r in bg['pairs'] if r['pair']==['E','S'])['special_degree']==43
    for pair,degree in [(('E','J'),24),(('E','S'),43)]:mc.append('if(outerDegree('+resultants[pair]+',6)!='+str(degree)+' || outerCoefficient('+resultants[pair]+',6,'+str(degree)+')==0){ERROR("UNIT_INTEGRAL_RESULTANT_LEADING");}')
    eb=groups(bg['polynomials']['E'],'B');assert max(eb)==4;lead=eb[4];assert all(set(m)<={'r','z'} for co,m in parse_terms(lead));Elc=add('ELeading',lead);qeq(Elc+'-'+add('ClaimedELeading',jpmodel['E_B_leading_polynomial']),'TRUE_E_B_LEADING');mc.append('if('+at(Elc)+'==0){ERROR("E_B_LEADING_NOT_LOCAL_UNIT");}')
    tcoef=groups(bg['polynomials']['T'],'A');assert set(tcoef)=={0,1};assert all(set(m)<={'r','z'} for s in tcoef.values() for co,m in parse_terms(s));ta=add('TLeading',tcoef[1]);tc=add('TConstant',tcoef[0]);mc.append('if('+at(ta)+'==0){ERROR("T_A_LEADING_NOT_LOCAL_UNIT");}');a0=add('TClosedA',tp['A0']);qeq(at(ta)+'*'+a0+'+'+at(tc),'EXACT_T_FIBRE_GRAPH')
    for k in ['J','R','S','L']:
        f=add('TPolynomial',univ(tp['polynomials'][k],'B'));qeq('subst('+at(bp[k])+',A,'+a0+')-'+f,'EXACT_T_BRANCH_SOURCE_'+k)
        if k in ('J','R'):
            degree=degrees(bg['polynomials'][k],'B');assert len(tp['polynomials'][k])-1==degree;mc.append('if(outerDegree('+f+',5)!='+str(degree)+'){ERROR("T_B_DEGREE_DROP");}')
    for rec in model['T_cases']:
        a,b=rec['pair'];v=[add('TBezout',univ(rec[k],'B')) for k in ('first','second','s','t')];meq(v[0]+'-subst('+at(bp[a])+',A,'+a0+')','T_BEZOUT_SOURCE_FIRST',False);meq(v[1]+'-subst('+at(bp[b])+',A,'+a0+')','T_BEZOUT_SOURCE_SECOND',False);meq(v[0]+'*'+v[2]+'+'+v[1]+'*'+v[3]+'-1','T_WHOLE_FINITE_FIBRE_EMPTY',False)
    jl=[];jback=[at(bp['E']),at(bp['J'])]
    for d in [scalar,scalar09]:
        for rec in d['equations']:l=add('LSource',rec['primitive_linear']);jl.append((rec['source_index'],l));jback.append(at(l))
    jprojection=resultants[('E','J')]
    for i,(rec,(idx,l)) in enumerate(zip(jp['necessary_resultants'],jl)):
        assert rec['source_index']==idx;res=add('JProjection',rec['resultant']);qeq('resultant('+at(bp['J'])+','+at(l)+',B)-'+res,'ACTUAL_JL_RESULTANT_'+str(i));name='Jgcd'+str(i);mc.append('poly '+name+'=gcd('+jprojection+','+res+');');jprojection=name
    jw=add('JModulus',univ(jf['tree']['W'],'A'));meq(jprojection+'/leadcoef('+jprojection+')-'+jw,'WHOLE_EJ_PROJECTION',False)
    ew=add('ERSModulus',univ(ef['tree']['W'],'A'));mc.append('poly ERSgcd=gcd('+resultants[('E','R')]+','+resultants[('E','S')]+');poly ERSrad=ERSgcd/gcd(ERSgcd,diff(ERSgcd,A));');meq('ERSrad/leadcoef(ERSrad)-'+ew,'WHOLE_ERS_GEOMETRIC_PROJECTION',False)
    def replay_units(data,w):
        nonlocal unit_count
        for rec in data.get('units',[]):
            a,b,c=[add('RecordedUnit',univ(rec[k],'A')) for k in ('element','inverse','bezout_W')];meq(a+'*'+b+'+'+w+'*'+c+'-1','UNREDUCED_UNIT_BEZOUT',False);unit_count+=1
    def block(data,backs,label):
        assert data['status']=='EMPTY SCALAR AND INFINITY' and 'children' not in data
        w=add('WholeModulus',univ(data['W'],'A'));mc.append('ModW[1]='+w+';attrib(ModW,"isSB",1);if(deg(gcd('+w+',diff('+w+',A)))!=0){ERROR("NONREDUCED_SUPPORT");}');replay_units(data,w)
        runname='BackgroundGcd'+label;mc.append('poly '+runname+'=0;')
        for f in backs:mc.append(runname+'=outerGcd('+runname+',reduce('+f+',ModW),5);')
        b0=add('BGraph',univ(data['B0'],'A'));meq(runname+'-B+'+b0,'ALL_SOURCE_B_GCD_'+label)
        values=[]
        for i,row in enumerate(data['matrix']):
            out=[]
            for j,cc in enumerate(row):name=add('MatrixValue',univ(cc,'A'));out.append(name);meq(name+'-subst('+at(matrix[i][j])+',B,'+b0+')','ACTUAL_MATRIX_VALUE_'+label)
            values.append(out)
        for ids in itertools.combinations(range(len(values)),3):meq(determinant([values[i] for i in ids]),'ALL_MATRIX_MAXIMAL_MINORS_'+label)
        kernel=data['kernel'];a,b=[values[i] for i in kernel['rows']];cross=[a[1]+'*'+b[2]+'-'+a[2]+'*'+b[1],a[2]+'*'+b[0]+'-'+a[0]+'*'+b[2],a[0]+'*'+b[1]+'-'+a[1]+'*'+b[0]];dirs=[add('Direction',univ(v,'A')) for v in kernel['direction']];pivot='('+cross[kernel['free']]+')';mc.append('if(deg(gcd(reduce('+pivot+',ModW),'+w+'))!=0){ERROR("KERNEL_PIVOT_NOT_UNIT");}')
        for c,d in zip(cross,dirs):meq(c+'-'+pivot+'*'+d,'ACTUAL_KERNEL_COFACTOR_'+label)
        for row in values:meq('+'.join(v+'*'+d for v,d in zip(row,dirs)),'ALL_KERNEL_ROWS_'+label)
        scalarname='ScalarGcd'+label;infinity='InfinityGcd'+label;mc.append('poly '+scalarname+'=0;poly '+infinity+'='+w+';')
        assert len(data['source_rows'])==17
        for i,rec in enumerate(data['source_rows']):
            assert rec['index']==i;degree=max(sum(m.get(v,0) for v in ('U','V','W')) for co,m in parse_terms(source['rows'][i]['polynomial']));assert degree==rec['original_degree']
            ss=add('ScalarValue',outer(rec['polynomial'],'delta'));expr='reduce(subst('+at(originals[i])+',B,'+b0+'),ModW)'
            for v,d in zip(('U','V','W'),dirs):expr='reduce(subst('+expr+','+v+',delta*'+d+'),ModW)'
            meq(ss+'-'+expr,'ACTUAL_ALL_ORIGINAL_SCALAR_'+label+'_'+str(i));mc.append(scalarname+'=outerGcd('+scalarname+','+ss+',4);'+infinity+'=gcd('+infinity+',outerCoefficient('+ss+',4,'+str(degree)+'));')
        meq(scalarname+'-1','WHOLE_AFFINE_SCALAR_EMPTY_'+label);mc.append('if(deg('+infinity+')!=0){ERROR("ORIGINAL_DEGREE_INFINITY_NOT_EMPTY_'+label+'");}print("WHOLE_'+label+'_FINITE_AND_PROJECTIVE_FIBRE_EMPTY");')
    block(jf['tree'],jback,'EJ');block(ef['tree'],[at(bp[k]) for k in ['E','R','S']],'ERS')
    constants=[]
    for i,rec in enumerate(source['rows']):
        terms=[]
        for co,m in parse_terms(rec['polynomial']):
            if any(m.get(v,0) for v in ('U','V','W')):continue
            terms.append(str(co)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
        if terms:constants.append((i,add('GenericConstant','+'.join(terms))))
    assert [i for i,f in constants]==[r['index'] for r in cf['constants']]
    for (i,f),rec in zip(constants,cf['constants']):qeq(at(f)+'-'+add('FibreConstant',rec['polynomial']),'ACTUAL_CANDIDATE_CONSTANT_'+str(i))
    cover=cf['generic_finite_cover'];f,g=[dict(constants)[i] for i in cover['indices']];qeq(f+'-'+add('CoverFirst',cover['first']),'CANDIDATE_FINITE_SOURCE_FIRST');qeq(g+'-'+add('CoverSecond',cover['second']),'CANDIDATE_FINITE_SOURCE_SECOND');rr=add('GenericResultant',cover['resultant']);qeq('resultant('+f+','+g+',B)-'+rr,'GENERIC_CANDIDATE_FINITE_RESULTANT')
    assert degrees(cover['resultant'],'A')==9;lc=groups(cover['resultant'],'A')[9];assert all(set(m)<={'r','z'} for co,m in parse_terms(lc));lcn=add('CandidateResultantLeading',lc);qeq(lcn+'-'+add('StoredLeading',cover['resultant_A_leading']),'TRUE_CANDIDATE_A_LEADING');lc=groups(cover['first'],'B');assert max(lc)==2 and all(set(m)<={'r','z'} for co,m in parse_terms(lc[2]));blc=add('CandidateBLeading',lc[2]);qeq(blc+'-'+add('StoredBLeading',cover['first_B_leading']),'TRUE_CANDIDATE_B_LEADING');mc.append('if('+at(lcn)+'==0 || '+at(blc)+'==0){ERROR("CANDIDATE_COVER_LEADING_NOT_UNIT");}')
    ww=add('CandidateModulus',univ(cf['W'],'A'));mc.append('ModW[1]='+ww+';attrib(ModW,"isSB",1);poly CandidateProjection='+at(rr)+';');meq('CandidateProjection/leadcoef(CandidateProjection)-'+ww,'CANDIDATE_WHOLE_A_PROJECTION',False);mc.append('if(deg('+ww+')!=9 || deg(gcd('+ww+',diff('+ww+',A)))!=0){ERROR("CANDIDATE_NOT_NINE_ETALE");}poly CandidateB=0;')
    replay_units(cf,ww)
    for idx,f in constants:mc.append('CandidateB=outerGcd(CandidateB,reduce('+at(f)+',ModW),5);')
    b0=add('CandidateBGraph',univ(cf['B0'],'A'));meq('CandidateB-B+'+b0,'COMPLETE_CANDIDATE_NINE_B_GRAPH')
    for i,f in constants:meq('subst('+at(f)+',B,'+b0+')','ALL_CONSTANT_EQUATIONS_VANISH')
    for k in ['T','E']:
        rec=cf['factors'][k];value=add('CandidateFactor',univ(rec['value'],'A'));iv=add('CandidateFactorInverse',univ(rec['inverse'],'A'));qeq(at(bp[k])+'-'+add('FactorSource',rec['source']),'GENERIC_CANDIDATE_FACTOR_SOURCE_'+k);meq(value+'-subst('+at(bp[k])+',B,'+b0+')','ACTUAL_CANDIDATE_FACTOR_'+k);meq(value+'*'+iv+'-1','WHOLE_CANDIDATE_FACTOR_UNIT_'+k)
    mc+=['if(reduce('+ww+'+1,ModW)==0){ERROR("FAULT_NOT_REJECTED");}','print("STAGE10_ALL_FINITE_COVERS_AND_FIBRES_COMPLETE FAULT_REJECTED");quit;']
    procs='''proc outerCoefficient(poly f,int variable,int power){poly answer=0;intvec ex;while(f!=0){ex=leadexp(f);if(ex[variable]==power){answer=answer+lead(f)/var(variable)^power;}f=f-lead(f);}return(answer);}
proc outerDegree(poly f,int variable){int answer=-1;intvec ex;while(f!=0){ex=leadexp(f);if(ex[variable]>answer){answer=ex[variable];}f=f-lead(f);}return(answer);}
proc inverseCoefficient(poly f){list eg=extgcd(f,ModW[1]);if(eg[1]==0 || deg(eg[1])!=0){ERROR("NONUNIT_COEFFICIENT_REQUIRES_SPLIT");}poly iv=eg[2]/eg[1];if(reduce(f*iv-1,ModW)!=0){ERROR("BAD_COEFFICIENT_INVERSE");}return(iv);}
proc outerMonic(poly f,int variable){if(f==0){return(f);}return(reduce(f*inverseCoefficient(outerCoefficient(f,variable,outerDegree(f,variable))),ModW));}
proc outerGcd(poly f,poly g,int variable){f=reduce(f,ModW);g=reduce(g,ModW);poly rr;poly lc;int df;int dg;int steps=0;while(g!=0){g=outerMonic(g,variable);rr=f;dg=outerDegree(g,variable);while(rr!=0 && outerDegree(rr,variable)>=dg){df=outerDegree(rr,variable);lc=outerCoefficient(rr,variable,df);rr=reduce(rr-lc*var(variable)^(df-dg)*g,ModW);steps++;if(steps>500){ERROR("EUCLID_STEP_BOUND");}}f=g;g=rr;}return(outerMonic(f,variable));}
'''
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_stage10_models';parts=arithmetic_parts(base,polys,stamp)
    ringvars='(U,V,W,delta,B,A,r,z)';script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring QQ0=0,'+ringvars+',lp;short=0;ideal I;']+['execute(read("'+files.ref(p)+'"));' for p in parts]+decl+qc+['print("EXACT_GENERIC_LEADING_AND_SOURCE_RESULTANTS_OK");ring PP=65521,'+ringvars+',lp;short=0;ideal I=imap(QQ0,I);ideal ModW=A;attrib(ModW,"isSB",1);',procs]+decl+mc)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'STAGE10_ALL_FINITE_COVERS_AND_FIBRES_COMPLETE',seconds=10500)
    paths=[p for d,p in loaded]+[previous,HERE/'runs/stage10_remaining_models.json',HERE/'runs/stage10_jbranch_model.json'];report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(p):files.sha(p) for p in paths},p_integral_coefficients=coefficient_count,unreduced_coefficient_unit_witnesses=unit_count,artifacts=[files.pack(p) for p in parts+[script,log]],scope='Exact source resultants/global degree bounds; all finite cover leading units; independent whole residue-algebra GCD/kernel/original scalar/infinity recomputation; complete candidate free-nine closed fibre and TE units. No arbitrary modular-unit lifting.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
