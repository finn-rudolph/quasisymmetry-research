# Last updated 2026-11-22 23:57 by X41 (Codex), independent assistant
"""Fresh Singular finite-curve/source/pivot/projective arithmetic, no GB."""
import json,itertools,subprocess
from pathlib import Path
from fractions import Fraction
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from check_guard_on_exact import univ,determinant
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def outer(cs,v):return '+'.join(str(c)+'*z^'+str(j)+'*'+v+'^'+str(i) for i,row in enumerate(cs) for j,c in enumerate(row) if c) or '0'
def groups(text,var):
    out={}
    for c,m in parse_terms(text):
        k=m.pop(var,0);out.setdefault(k,[]).append(str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
    return {k:'+'.join(ss).replace('+-','-') for k,ss in out.items()}
def main():
    tags=['stage10_T_parameter','stage10_T_curve_models','stage10_T_Hline','scaled_offsets_full10','scaled_offset_module_stage10_cubic','scaled_offset_scalar','scaled_offset_scalar09']
    loaded=[read(t) for t in tags];param,models,hline,source,module,sc,sc9=[d for d,p in loaded];paths=[p for d,p in loaded]
    previous=HERE/'runs/check_stage10_sources.json';pr=json.loads(previous.read_text());assert pr['passed'];paths.append(previous)
    for i in [3,4,5,6]:assert pr['sources'][files.ref(loaded[i][1])]==files.sha(loaded[i][1])
    polys=[];decl=[];qc=[];mc=[];serial=0;coefficients=0;unit_count=0
    def add(prefix,text):
        nonlocal serial,coefficients
        serial+=1;name=prefix+str(serial);text=text.replace('+-','-')
        for c,m in parse_terms(text):assert c.denominator%65521;coefficients+=1
        polys.append(text);decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def qeq(ex,label):qc.append('if(('+ex+')!=0){ERROR("'+label+'");}')
    def meq(ex,label,reduce=True):mc.append('if('+('reduce(('+ex+'),ModW)' if reduce else '('+ex+')')+'!=0){ERROR("'+label+'");}')
    def at(s):return 'subst('+s+',r,6)'
    ta=add('TLeading',param['T_A_leading']);tc=add('TConstant',param['T_constant'])
    backs={k:add('Background'+k,v['primitive']) for k,v in param['substitutions'].items()}
    for data,label in [(sc,'L1'),(sc9,'L9')]:
        f=data['equations'][1]['primitive_linear'];dd=groups(f,'A');degree=max(dd)
        expr='+'.join(add('SourceACoefficient',c)+'*(-'+tc+')^'+str(a)+'*'+ta+'^'+str(degree-a) for a,c in dd.items())
        name='AdditionalBackground'+label;qc.append('poly '+name+'='+expr+';');mc.append('poly '+name+'=imap(QQ0,'+name+');');backs[label]=name
    original=[add('Original',r['polynomial']) for r in source['rows']]
    matrix=[[add('LinearEntry',s) for s in row['coefficients']] for row in module['linear_consequences']]
    # A true nonzero affine resultant on H excludes a dominating H-line component.
    hnames={}
    for k in ['R','S']:
        rec=hline['restrictions'][k];h=add('HRestriction',rec['polynomial']);hnames[k]=h
        qeq(h+'-subst('+backs[k]+',z,24-7*r)','TRUE_HLINE_SOURCE_'+k)
        assert max(groups(rec['polynomial'],'B'))==rec['B_degree']=={'R':5,'S':4}[k]
    hv=Fraction(hline['true_affine_resultant']['value_at_r6']);assert hv
    qc.append('if(resultant('+at(hnames['R'])+','+at(hnames['S'])+',B)!=('+str(hv)+')){ERROR("TRUE_HLINE_RESULTANT_NONZERO");}')
    reports=[]
    for model in models['models']:
        label=model['case']+str(model['curve_terms']);fibre,fp=read(model['fibre_manifest'].removesuffix('.json.gz'));paths.append(fp);assert files.sha(fp)==model['fibre_sha256'];node=fibre['tree'];assert 'children' not in node
        assert fibre['prime']==65521 and fibre['rvalue']==6
        sums=[];rawtext=[]
        for filename in model['curve_shards']:
            d,p=read(filename.removesuffix('.json.gz'));paths.append(p);sums.append(add('WShard',d['polynomial']));rawtext.append(d['polynomial'])
        wq='Curve'+label;qc.append('poly '+wq+'='+ '+'.join(sums)+';');mc.append('poly '+wq+'=imap(QQ0,'+wq+');')
        combined='+'.join(rawtext).replace('+-','-');wc=groups(combined,'z');degree=max(wc);assert degree==model['z_degree'];leading=add('TrueLeading',wc[degree]);recorded=add('RecordedLeading',univ(model['z_leading_coefficients_ascending_r'],'r'));qeq(leading+'-'+recorded,'ACTUAL_W_Z_LEADING_'+label);qeq(at(leading)+'-('+model['z_leading_at_r6']+')','RECORDED_W_LEADING_VALUE_'+label);mc.append('if('+at(leading)+'==0){ERROR("W_Z_LEADING_NOT_LOCAL_UNIT");}')
        # Fresh coefficient gcd and a preserved-degree coefficient prevent vertical factors.
        preserved=False;vertical='Vertical'+label;mc.append('poly '+vertical+'=0;')
        for rec in model['no_vertical_factor_bezout']:
            true=add('TrueWCoefficient',wc[rec['z_degree']]);keep=add('StoredWCoefficient',univ(rec['rational_coefficient'],'r'));qeq(true+'-'+keep,'NO_VERTICAL_COEFFICIENT_PROVENANCE_'+label)
            coeff=[Fraction(s) for s in rec['rational_coefficient']];assert all(c.denominator%65521 for c in coeff);preserved=preserved or bool(coeff and coeff[-1].numerator%65521)
            mc.append(vertical+'=gcd('+vertical+','+true+');')
        assert preserved;mc.append('if(deg('+vertical+')!=0){ERROR("POSSIBLE_VERTICAL_COMPONENT_'+label+'");}')
        wr=add('WRaw',univ(fibre['W_raw'],'z'));wm=add('WMonic',univ(fibre['W_monic'],'z'));w=add('WReduced',univ(node['W'],'z'));wret=add('WStoredReduced',univ(fibre['W_radical'],'z'))
        meq(wr+'-'+at(wq),'ACTUAL_FULL_CLOSED_CURVE_'+label,False);meq(wm+'-'+wr+'/leadcoef('+wr+')','WHOLE_MONIC_W_'+label,False);mc.append('poly Radical'+label+'='+wm+'/gcd('+wm+',diff('+wm+',z));')
        meq(w+'-Radical'+label+'/leadcoef(Radical'+label+')','WHOLE_REDUCED_W_'+label,False);meq(w+'-'+wret,'MATCH_TREE_MODULUS_'+label,False);mc.append('ModW[1]='+w+';attrib(ModW,"isSB",1);')
        for rec in node['units']:
            a,b,c=[add('StoredUnit',univ(rec[k],'z')) for k in ['element','inverse','bezout_W']];meq(a+'*'+b+'+'+w+'*'+c+'-1','UNREDUCED_UNIT_WITNESS_'+label,False);unit_count+=1
        # Explicitly establish q and z on the entire closed W support.
        mc.append('if(deg(gcd('+at(ta)+','+w+'))!=0 || deg(gcd(z,'+w+'))!=0){ERROR("Q_OR_Z_NOT_UNIT_'+label+'");}')
        a0=add('ActualAGraph',univ(node['A0'],'z'));meq(at(ta)+'*'+a0+'+'+at(tc),'ACTUAL_T_GRAPH_'+label)
        keys=['R','S'] if model['case']=='RS' else ['J','L','L1','L9']
        bg='WholeB'+label;mc.append('poly '+bg+'=0;')
        for key in keys:mc.append(bg+'=outerGcd('+bg+',reduce('+at(backs[key])+',ModW),5);')
        stored=add('RetainedBackgroundGcd',outer(node['B_gcd'],'B'));meq(bg+'-'+stored,'WHOLE_ACTUAL_BACKGROUND_GCD_'+label)
        assert node['finite_B_cover_options']
        for rec in node['finite_B_cover_options']:
            name=backs[rec['source']];lead=add('BLeading',univ(rec['leading'],'z'));iv=add('BLeadingInverse',univ(rec['inverse'],'z'));generic=rec['generic_B_degree']
            # The actual Q degree check includes added L1/L9 cleared expressions.
            qc.append('if(outerDegree('+name+',5)!='+str(generic)+'){ERROR("TRUE_GENERIC_B_DEGREE_'+label+'");}')
            meq('outerCoefficient('+at(name)+',5,'+str(generic)+')-'+lead,'ACTUAL_GENERIC_B_LEADING_'+label);meq(lead+'*'+iv+'-1','B_LEADING_UNIT_WHOLE_W_'+label)
        if node['status']=='EMPTY BACKGROUND':
            meq(bg+'-1','WHOLE_BACKGROUND_EMPTY_'+label);reports.append([label,degree,'EMPTY BACKGROUND']);continue
        assert node['status']=='SCALAR_EMPTY_AND_INFINITY' and len(node['B_gcd'])==2
        b0=add('BGraph',univ(node['B0'],'z'));meq(bg+'-B+'+b0,'TRUE_LINEAR_BACKGROUND_GRAPH_'+label)
        values=[]
        def ab(s):return 'subst(subst('+at(s)+',A,'+a0+'),B,'+b0+')'
        for i,row in enumerate(node['matrix']):
            rr=[]
            for j,cs in enumerate(row):v=add('MatrixValue',univ(cs,'z'));rr.append(v);meq(v+'-'+ab(matrix[i][j]),'ACTUAL_SOURCE_MATRIX_'+label)
            values.append(rr)
        for ids in itertools.combinations(range(len(values)),3):meq(determinant([values[i] for i in ids]),'ALL_MAXIMAL_MINORS_'+label)
        kernel=node['kernel'];a,b=[values[i] for i in kernel['rows']];cross=[a[1]+'*'+b[2]+'-'+a[2]+'*'+b[1],a[2]+'*'+b[0]+'-'+a[0]+'*'+b[2],a[0]+'*'+b[1]+'-'+a[1]+'*'+b[0]];pivot='('+cross[kernel['free']]+')';dirs=[add('KernelDirection',univ(cs,'z')) for cs in kernel['direction']]
        mc.append('if(deg(gcd(reduce('+pivot+',ModW),'+w+'))!=0){ERROR("WHOLE_KERNEL_PIVOT_NOT_UNIT_'+label+'");}')
        for c,d in zip(cross,dirs):meq(c+'-'+pivot+'*'+d,'EXACT_PIVOT_KERNEL_'+label)
        for row in values:meq('+'.join(v+'*'+d for v,d in zip(row,dirs)),'ALL_LINEAR_SOURCE_KERNEL_'+label)
        sg='ScalarGcd'+label;ig='InfinityGcd'+label;mc.append('poly '+sg+'=0;poly '+ig+'='+w+';');assert len(node['source_rows'])==len(source['rows'])==17
        for i,rec in enumerate(node['source_rows']):
            assert rec['index']==i;degrees=[sum(m.get(v,0) for v in ['U','V','W']) for c,m in parse_terms(source['rows'][i]['polynomial'])];divide=all(degrees);degree=max(degrees)-int(divide);assert rec['divided_by_delta']==divide and rec['original_used_degree']==degree
            ss=add('ScalarOriginal',outer(rec['polynomial'],'delta'));ex='reduce('+ab(original[i])+',ModW)'
            for v,d in zip(['U','V','W'],dirs):ex='reduce(subst('+ex+','+v+',delta*'+d+'),ModW)'
            meq(ex+'-'+ss+('*delta' if divide else ''),'ACTUAL_ORIGINAL_SCALAR_'+label+'_'+str(i));mc.append(sg+'=outerGcd('+sg+','+ss+',4);'+ig+'=gcd('+ig+',outerCoefficient('+ss+',4,'+str(degree)+'));')
        meq(sg+'-1','WHOLE_SCALAR_EMPTY_'+label);mc.append('if(deg('+ig+')!=0){ERROR("ORIGINAL_DEGREE_INFINITY_'+label+'");}print("CURVE_'+label+'_WHOLE_FINITE_PROPER_MODEL_PASS");');reports.append([label,degree,'SCALAR EMPTY AND INFINITY'])
    # Reuse our previously audited independent Singular coefficient-Euclid implementation.
    helper=(HERE/'check_stage10_models.py').read_text();procs=helper.split("    procs='''",1)[1].split("'''",1)[0]
    mc+=['if(reduce(ModW[1]+1,ModW)==0){ERROR("FAULT_NOT_REJECTED");}','print("STAGE10_T_ALL_CURVE_MODELS_COMPLETE FAULT_REJECTED");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_stage10_T_models';parts=arithmetic_parts(base,polys,stamp);script=Path(str(base)+'.sing');ringvars='(U,V,W,delta,B,A,r,z)'
    script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring QQ0=0,'+ringvars+',lp;short=0;ideal I;ideal ModW=z;',procs]+['execute(read("'+files.ref(p)+'"));' for p in parts]+decl+qc+['print("EXACT_CURVE_LEADING_SOURCE_AND_HLINE_PASS");ring PP=65521,'+ringvars+',lp;short=0;ideal I=imap(QQ0,I);ideal ModW=z;attrib(ModW,"isSB",1);',procs]+decl+mc)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'STAGE10_T_ALL_CURVE_MODELS_COMPLETE',seconds=10500);report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(p):files.sha(p) for p in paths},p_integral_coefficients=coefficients,unit_witnesses=unit_count,curve_models=reports,artifacts=[files.pack(p) for p in parts+[script,log]],scope='Exact curve leading/source/Hline checks; fresh whole closed-algebra gcds, original six-row kernel and all seventeen source scalar/infinity rows. Global T divisibility supplied by refreshed independent source audit.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
