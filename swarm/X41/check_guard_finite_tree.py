# Last updated 2026-11-22 22:32 by X41 (Codex), independent assistant
"""Independent finite-O cover and complete modular branch replay.
Each branch is covered, no sampled roots, no new Groebner basis. Partial
parent Euclid attempts are not used; their exhaustive children are replayed.
"""
import argparse,itertools,json,re,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from check_guard_on_exact import determinant,univ,outer
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=('g_m16','g_m8','g_2','g_8'),required=True);ap.add_argument('--side',choices=('off','on'),required=True);args=ap.parse_args();line=args.line;side=args.side;degree=37 if line=='g_2' else 38
    tags=['guard_'+side+'_finite_'+line+'_p65521'+('_sans'+str(degree) if side=='on' else ''),'guard_rank_elim_'+line,'guard_module_'+line+'_d3_rank'+('_subset' if line=='g_2' else ''),'guard_offsets_'+line]
    if side=='off':tags+=['guard_refine_norm_'+line,'guard_plane_factors_'+line,'guard_refine_plane_'+line]
    else:tags+=['guard_explicit_'+line+'_core']
    loaded=[read(n) for n in tags];data,el,module,original=[d for d,path in loaded[:4]];p=65521;n=len(original['normal_names']);names=original['names']+['delta'];vindex={v:i+1 for i,v in enumerate(names)}
    assert data['prime']==p and data['line']==line and data['status'].startswith('COMPLETE')
    previous=HERE/'runs'/('check_guard_sources_'+line+'.json');pr=json.loads(previous.read_text());assert pr['passed']
    for d,path in loaded[1:4]:assert pr['sources'][files.ref(path)]==files.sha(path)
    if side=='on':
        previous=HERE/'runs'/('check_guard_core_source_'+line+'.json');pr=json.loads(previous.read_text());assert pr['passed'] and pr['sources'][files.ref(loaded[0][1])]==files.sha(loaded[0][1])
    polys=[];decl=[];qchecks=[];checks=[];serial=0;unit_count=0;trace_count=0;coefficient_count=0;leaves=[];nodecount=0
    def add(prefix,text):
        nonlocal serial,coefficient_count
        serial+=1;name=prefix+str(serial);text=text.replace('+-','-')
        for co,mon in parse_terms(text):assert co.denominator%p;coefficient_count+=1
        polys.append(text);decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(expr,label,mod=True,target=None):
        if target is None:target=checks
        target.append('if('+('reduce(('+expr+'),ModW)' if mod else '('+expr+')')+'!=0){ERROR("'+label+'");}')
    def qeq(expr,label):eq(expr,label,False,qchecks)
    sourceB=[add('SourceB',rec['polynomial']) for rec in el['necessary_polynomials']]
    sourceMatrix=[[add('SourceM',s) for s in row['coefficients']] for row in module['linear_rows']]
    sourceRows=[add('Original',rec['polynomial']) for rec in original['rows']]
    def actual_ab(name,a,b):return 'reduce(subst(reduce(subst('+name+',A,'+a+'),ModW),B,'+b+'),ModW)'
    def modulus(values,label):
        assert values and int(values[-1])%p
        w=add('W',univ(values));checks.append('ModW[1]='+w+';attrib(ModW,"isSB",1);');checks.append('if(leadcoef('+w+')==0 || deg(gcd('+w+',diff('+w+',z)))!=0){ERROR("BAD_CLOSED_MODULUS_'+label+'");}');return w
    def verify_units(node,w):
        nonlocal unit_count
        values={(1,)}
        for rec in node.get('units',[]):
            a,b,c=[add('Unit',univ(rec[key])) for key in ('element','inverse','bezout_W')];eq(a+'*'+b+'+'+w+'*'+c+'-1','COEFFICIENT_BEZOUT',False);values.add(tuple(rec['inverse']));unit_count+=1
        return values
    def leading(cert,actual,w,label):
        assert cert['gcd']==[1] and len(actual)==len(cert['coefficients'])==len(cert['weights'])
        terms=[]
        for i,(a,c,s) in enumerate(zip(actual,cert['coefficients'],cert['weights'])):
            cc=add('Leading',univ(c));ss=add('LeadingWeight',univ(s));eq(cc+'-('+a+')','TRUE_FULL_LEADING_'+label+'_'+str(i));terms.append(ss+'*'+cc)
        ww=add('LeadingW',univ(cert['weight_W']));eq('+'.join(terms+[ww+'*'+w])+'-1','UNREDUCED_LEADING_UNIT_IDEAL_'+label,False)
    def leading_text(text,var):
        groups={}
        for c,m in parse_terms(text):
            k=m.pop(var,0);groups.setdefault(k,[]).append(str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
        if not groups:return -1,'0'
        degree=max(groups);return degree,'+'.join(groups[degree])
    def replay_gcd(node,actual,var,labelprefix,unit_values,expected,tag):
        nonlocal trace_count
        traces={int(rec['label'].split()[-1]):rec for rec in node.get('traces',[]) if rec['label'].startswith(labelprefix)}
        runname='Running'+str(serial);checks.append('poly '+runname+'=0;')
        for i,source in enumerate(actual):
            checks.append('if('+runname+'!=1 && reduce('+source+',ModW)!=0){if('+runname+'==0){'+runname+'=normalizeOuter(reduce('+source+',ModW),'+str(vindex[var])+');}else{')
            if i not in traces:checks.append('ERROR("MISSING_ACTUAL_SOURCE_GCD_TRACE_'+tag+'_'+str(i)+'");')
            else:
                rec=traces[i];assert len(rec['quotients'])==len(rec['remainder_scales']);left,right=[add('Initial',outer(v,var)) for v in rec['initial']];eq(left+'-'+runname,'ACTUAL_TRACE_LEFT_'+tag);eq(right+'-'+source,'ACTUAL_TRACE_RIGHT_'+tag)
                ll='Left'+str(serial);rr='Right'+str(serial);temp='Rem'+str(serial);checks.append('poly '+ll+'='+left+';poly '+rr+'='+right+';poly '+temp+';')
                for q,s in zip(rec['quotients'],rec['remainder_scales']):
                    assert tuple(s) in unit_values;qq=add('Quot',outer(q,var));ss=add('Scale',univ(s));checks.append(temp+'=reduce('+ll+'-'+qq+'*'+rr+',ModW);'+ll+'='+rr+';'+rr+'=reduce('+ss+'*'+temp+',ModW);')
                assert tuple(rec['final_scale']) in unit_values;ss=add('Scale',univ(rec['final_scale']));gg=add('TraceGcd',outer(rec['gcd'],var));eq(rr,'TRACE_TERMINATES_'+tag);eq(ss+'*'+ll+'-'+gg,'TRACE_FINAL_NORMALIZATION_'+tag);checks.append(runname+'='+gg+';');trace_count+=1
            checks.append('}}')
        if expected is not None:eq(runname+'-('+expected+')','FINAL_GCD_'+tag)
        return runname
    def children_cover(node,w,callback):
        assert len(node['children'])==2
        childnames=[add('ChildW',univ(c['W'])) for c in node['children']]
        eq(childnames[0]+'*'+childnames[1]+'-'+w,'EXHAUSTIVE_MODULAR_SPLIT',False)
        checks.append('if(deg(gcd('+childnames[0]+','+childnames[1]+'))!=0 || deg('+childnames[0]+')<=0 || deg('+childnames[1]+')<=0){ERROR("NONCOPRIME_OR_EMPTY_SPLIT");}')
        for child in node['children']:callback(child)
    def offset(node,a,b):
        nonlocal nodecount
        nodecount+=1;tag='offset'+str(nodecount);w=modulus(node['W'],tag);status=node['status']
        if status.startswith('SPLIT'):
            children_cover(node,w,lambda child:offset(child,a,b));return
        units=verify_units(node,w);matrix=[]
        for i,row in enumerate(node['matrix']):
            values=[]
            for j,coeff in enumerate(row):value=add('ActualM',univ(coeff));values.append(value);eq(value+'-'+actual_ab(sourceMatrix[i][j],a,b),'ACTUAL_ORIGINAL_MATRIX_'+tag+'_'+str(i)+'_'+str(j))
            matrix.append(values)
        previous=w;combinations=[]
        for rec in node['minor_intersections']:
            ids=rec['rows'];combinations.append(tuple(ids));dd=add('ActualMinor',univ(rec['determinant']));prev,ss,tt,gg=[add('Minor',univ(rec[k])) for k in ('previous','s','t','gcd')]
            eq(dd+'-('+determinant([matrix[i] for i in ids])+')','ACTUAL_FULL_MODULE_MINOR_'+tag);eq(prev+'-'+previous,'MINOR_GCD_SOURCE_'+tag,False);eq(ss+'*'+prev+'+'+tt+'*'+dd+'-'+gg,'UNREDUCED_MINOR_BEZOUT_'+tag,False);previous=gg
        if status=='EMPTY rank-drop base':eq(previous+'-1','ACTUAL_MINOR_IDEAL_UNIT_'+tag,False);leaves.append(status);return
        assert combinations==list(itertools.combinations(range(len(matrix)),n))
        if status=='CLOSED rank-drop quotient':
            child=node['child'];cw=add('ClosedW',univ(child['W']));eq(cw+'-'+previous,'EXACT_RANK_DROP_QUOTIENT',False);offset(child,a,b);return
        assert status=='EMPTY scalar and infinity';eq(previous+'-'+w,'WHOLE_RANK_DROP_BASE_'+tag,False)
        kernel=node['kernel'];ids=kernel['rows'];free=kernel['free_index'];directions=[add('Direction',univ(v)) for v in kernel['direction']];cofactors=[]
        assert len(ids)==n-1
        for j,cc in enumerate(kernel['cofactors']):
            co=add('Cofactor',univ(cc));cofactors.append(co);eq(co+'-('+str((-1)**j)+'*('+determinant([[matrix[i][k] for k in range(n) if k!=j] for i in ids])+'))','ACTUAL_COFACTOR_'+tag+'_'+str(j))
        checks.append('if(deg(gcd('+cofactors[free]+','+w+'))!=0){ERROR("ACTUAL_KERNEL_PIVOT_NOT_UNIT");}')
        for j,d in enumerate(directions):eq(cofactors[j]+'-'+cofactors[free]+'*'+d,'NORMALIZED_ACTUAL_KERNEL_'+tag)
        for i,row in enumerate(matrix):eq('+'.join(v+'*'+d for v,d in zip(row,directions)),'ALL_ACTUAL_KERNEL_ROWS_'+tag+'_'+str(i))
        actuals=[];leadvalues=[]
        for rec in node['source_rows']:
            idx=rec['index'];assert idx==len(actuals);degree0=max(sum(m.get('e'+str(i),0) for i in range(n)) for c,m in parse_terms(original['rows'][idx]['polynomial']));assert degree0==rec['original_offset_degree']
            stored=add('ScalarSource',outer(rec['polynomial'],'delta'));ev=actual_ab(sourceRows[idx],a,b)
            for j,d in enumerate(directions):ev='reduce(subst('+ev+',e'+str(j)+',delta*'+d+'),ModW)'
            eq(stored+'-'+ev,'ACTUAL_ORIGINAL_SCALAR_'+tag+'_'+str(idx));actuals.append(stored);leadvalues.append('outerCoefficient('+stored+','+str(vindex['delta'])+','+str(degree0)+')')
        assert len(actuals)==len(original['rows']);leading(node['infinity_leading_cover'],leadvalues,w,tag+'infinity')
        assert node['delta_gcd']==[[1]];replay_gcd(node,actuals,'delta','delta original ',units,'1',tag+'delta');leaves.append(status)
    def closed(node,AP,APtexts):
        nonlocal nodecount
        nodecount+=1;tag='closed'+str(nodecount);w=modulus(node['W'],tag);status=node['status']
        if status=='SPLIT':children_cover(node,w,lambda child:closed(child,AP,APtexts));return
        units=verify_units(node,w)
        if side=='off':
            expected='1' if status=='EMPTY A' else add('AGcd',outer(node['A_gcd'],'A'));running=replay_gcd(node,AP,'A','A source ',units,expected,tag+'A')
            if status=='EMPTY A':leaves.append(status);return
            a=add('Aroot',univ(node['A0']));eq(running+'-A+'+a,'LINEAR_A_GRAPH_'+tag)
            degreeleads=[]
            for text in (r['polynomial'] for r in el['necessary_polynomials']):d,l=leading_text(text,'B');lc=add('BLeading',l);degreeleads.append('subst('+lc+',A,'+a+')')
            leading(node['B_leading_cover'],degreeleads,w,tag+'B')
            bsources=['reduce(subst('+v+',A,'+a+'),ModW)' for v in sourceB];bvar='B'
        else:bsources=AP;bvar='A';a=add('Aroot',univ(node['A0'])) if 'A0'in node else None
        expected='1' if status=='EMPTY B' else add('BGcd',outer(node['B_gcd'],bvar));running=replay_gcd(node,bsources,bvar,'B necessary ',units,expected,tag+'B')
        if status=='EMPTY B':leaves.append(status);return
        assert status=='FINITE AB';b=add('Broot',univ(node['B0']));eq(running+'-'+bvar+'+'+b,'LINEAR_B_GRAPH_'+tag)
        if side=='on':eq(ADen+'*'+a+'+'+AConst,'EXACT_SUPPORT_A_GRAPH_'+tag)
        offset(node['offsets'],a,b)
    def rational(node,AP,APtexts):
        nonlocal nodecount
        nodecount+=1;tag='rational'+str(nodecount);lc=Fraction(node['W_rational'][-1]);assert lc.numerator%p and lc.denominator%p
        w=add('QW',univ(node['W_rational']));qchecks.append('if(leadcoef('+w+')==0 || subst('+w+',z,0)==0 || deg(gcd('+w+',diff('+w+',z)))!=0){ERROR("BAD_RATIONAL_PARAMETER_COVER");}')
        reduced=[];texts=node['A_reduced_sources'];leads=[];assert len(AP)==len(texts)==len(node['A_reduction_quotients'])
        for i,(text,q,old) in enumerate(zip(texts,node['A_reduction_quotients'],AP)):
            rr=add('ReducedSource',text);qq=add('ReductionQuotient',q);reduced.append(rr);qeq(old+'-'+w+'*'+qq+'-'+rr,'EXACT_RATIONAL_SOURCE_REDUCTION_'+tag+'_'+str(i));d,l=leading_text(text,'A');assert d==node['A_source_degrees'][i];leads.append(add('TrueALeading',l))
        if node['status']=='RATIONAL COVER SPLIT':
            children=node['children'];assert len(children)==2;ww=[add('Qchild',univ(c['W_rational'])) for c in children];qeq(ww[0]+'*'+ww[1]+'-'+w,'EXHAUSTIVE_RATIONAL_PARAMETER_SPLIT');qchecks.append('if(deg(gcd('+ww[0]+','+ww[1]+'))!=0){ERROR("NONCOPRIME_RATIONAL_SPLIT");}')
            for child in children:rational(child,reduced,texts)
            return w
        assert node['status']=='FINITE A COVER';checks.append('ModW[1]='+w+';attrib(ModW,"isSB",1);');leading(node['A_leading_cover'],leads,w,tag+'A')
        cw=add('RootClosed',univ(node['tree']['W']));eq(cw+'-'+w,'ACTUAL_INTEGRAL_COVER_REDUCTION',False);closed(node['tree'],reduced,texts);return w
    if side=='on':
        core=loaded[4][0];ADen=add('ADen',core['A_denominator']);AConst=add('AConst',core['A_constant']);texts=[re.sub(r'\bB\b','A',rec['polynomial']) for rec in data['necessary_backgrounds']]+[re.sub(r'\bB\b','A',data['universal_compatibility'])];AP=[add('OriginalCover',s) for s in texts];assert len(data['branches'])==1;rational(data['branches'][0],AP,texts)
    else:
        bounds,fac,extra=[d for d,path in loaded[4:]];texts=[rec['quotient'] for rec in fac['quotient_factorizations']+extra['extra_resultants']]
        assert len(data['branches'])==len(bounds['branches'])
        for node,rec in zip(data['branches'],bounds['branches']):
            assert node['index']==rec['first_factor_index'];alltexts=[rec['first_factor']]+texts;AP=[add('OriginalPlane',s) for s in alltexts];root=rational(node,AP,alltexts);bound=add('ActualIntersection',rec['intersection'])
            temp='Squarefree'+str(serial);qchecks.append('poly '+temp+'='+bound+';while(subst('+temp+',z,0)==0){'+temp+'='+temp+'/z;}'+temp+'='+temp+'/gcd('+temp+',diff('+temp+',z));'+temp+'='+temp+'/leadcoef('+temp+');');qeq(temp+'-'+root,'EXACT_REFINED_BOUND_SQUAREFREE_MODEL')
    procs='''proc outerCoefficient(poly f,int variable,int power)
{poly answer=0;intvec ex;while(f!=0){ex=leadexp(f);if(ex[variable]==power){answer=answer+lead(f)/var(variable)^power;}f=f-lead(f);}return(answer);}
proc normalizeOuter(poly f,int variable)
{poly q=f;int outerDegree=-1;intvec ex;while(q!=0){ex=leadexp(q);if(ex[variable]>outerDegree){outerDegree=ex[variable];}q=q-lead(q);}poly lc=outerCoefficient(f,variable,outerDegree);list eg=extgcd(lc,ModW[1]);if(deg(eg[1])!=0 || eg[1]==0){ERROR("INITIAL_SOURCE_LEADING_NOT_UNIT");}poly iv=eg[2]/eg[1];if(reduce(lc*iv-1,ModW)!=0){ERROR("INITIAL_SOURCE_INVERSE_FAILED");}return(reduce(f*iv,ModW));}
'''
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_guard_finite_tree_'+side+'_'+line);parts=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','ring Q=0,('+','.join(names)+'),lp;short=0;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+qchecks+['print("ALL_RATIONAL_FINITE_COVERS_AND_EXHAUSTIVE_SPLITS_OK");ring R=65521,('+','.join(names)+'),lp;short=0;ideal I=imap(Q,I);ideal ModW=z;attrib(ModW,"isSB",1);',procs]+decl+checks+['print("ALL_COMPLETE_MODULAR_SOURCE_BRANCHES_EXCLUDED");print("GUARD_FINITE_TREE_CERTIFICATE_COMPLETE");quit;']
    chunks=[];pending=[];size=0;balance=0
    for linecode in lines:
        if size+len(linecode)>1600000 and not balance and pending:
            path=Path(str(base)+'.code'+str(len(chunks)).zfill(3)+'.sing');path.write_text('// Last updated '+stamp+' by X41 (Codex)\n'+'\n'.join(pending)+'\n');assert path.stat().st_size<1800000;chunks.append(path);pending=[];size=0
        pending.append(linecode);size+=len(linecode)+1;balance+=linecode.count('{')-linecode.count('}');assert balance>=0
    assert not balance
    if pending:
        path=Path(str(base)+'.code'+str(len(chunks)).zfill(3)+'.sing');path.write_text('// Last updated '+stamp+' by X41 (Codex)\n'+'\n'.join(pending)+'\n');assert path.stat().st_size<1800000;chunks.append(path)
    script=Path(str(base)+'.sing');script.write_text('// Last updated '+stamp+' by X41 (Codex)\n'+'\n'.join('execute(read("'+files.ref(path)+'"));' for path in chunks)+'\n');parts+=chunks
    log=Path(str(base)+'.solver.txt');report=run(script,log,'GUARD_FINITE_TREE_CERTIFICATE_COMPLETE',seconds=10500)
    report.update(updated=stamp+' by X41 (Codex)',line=line,side=side,finite_leaves=leaves,full_coefficient_integrality_checks=coefficient_count,used_unit_witnesses=unit_count,used_euclidean_traces=trace_count,nodes=nodecount,sources={files.ref(path):files.sha(path) for d,path in loaded}|{files.ref(previous):files.sha(previous)},artifacts=[files.pack(path) for path in parts+[script,log]],scope='Independent rational cover/split identities and full leading coefficients; exact modular units/source Euclid, actual matrix minors/kernel and all original scalar/infinity sources. All leaves replayed; no generic GB or root selection. Large off-support resultant provenance is a separate gate.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('LINE',line,'SIDE',side,'PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
