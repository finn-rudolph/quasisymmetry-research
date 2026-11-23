# Last updated 2026-11-22 22:17 by X41 (Codex), independent assistant
"""Independent Singular replay of exact guard degree-drop cancellation.
No GB, rational roots, modular inference, or irreducibility assumptions.
"""
import argparse,itertools,json,subprocess,sys
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from audit_runtime import run
import affine_gb as files
sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent
def univ(cs,v='z'):return '+'.join(str(c)+'*'+v+'^'+str(i) for i,c in enumerate(cs) if str(c)!='0').replace('+-','-') or '0'
def outer(cs,v='B'):
    return '+'.join(str(c)+'*z^'+str(j)+'*'+v+'^'+str(i) for i,cc in enumerate(cs) for j,c in enumerate(cc) if str(c)!='0').replace('+-','-') or '0'
def determinant(rows):
    return '+'.join(str((-1)**sum(pp[i]>pp[j] for i in range(len(pp)) for j in range(i+1,len(pp))))+'*'+'*'.join(rows[i][j] for i,j in enumerate(pp)) for pp in itertools.permutations(range(len(rows)))).replace('+-','-')
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=('g_m16','g_m8','g_2','g_8'),required=True);ap.add_argument('--seconds',type=int,default=240);args=ap.parse_args();line=args.line;degree=37 if line=='g_2' else 38
    loaded=[read(n) for n in ['guard_on_exact_'+line+'_d'+str(degree),'guard_explicit_'+line+'_core','guard_on_factor_'+line,'guard_on_finite_'+line+'_p65521_sans'+str(degree),'guard_module_'+line+'_d3_rank'+('_subset' if line=='g_2' else ''),'guard_offsets_'+line]]
    data,core,factors,compat,module,source=[d for d,path in loaded];n=len(source['normal_names']);assert n in (3,4)
    names=source['names']+['delta'];assert names[:n]==['e'+str(i) for i in range(n)] and names[n:]==['A','B','z','delta']
    assert data['status'].startswith('EXACT EMPTY') and data['degree']==degree and data['line']==line
    polys=[];decl=[];checks=[]
    def add(name,text):polys.append(text.replace('+-','-'));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(expr,label,mod=True):checks.append('if('+('reduce(('+expr+'),ModW)' if mod else '('+expr+')')+'!=0){ERROR("'+label+'");}')
    add('BaseW',univ(data['W']));factor=next(r for r in factors['factors'] if r['degree']==degree);assert factor['exponent']==1
    add('FactorW',univ(factor['coefficients']));checks+=['ideal ModW=BaseW;attrib(ModW,"isSB",1);']
    eq('BaseW-FactorW/leadcoef(FactorW)','ACTUAL_RATIONAL_FACTOR',False)
    checks+=['if(deg(BaseW)!='+str(degree)+' || deg(gcd(BaseW,diff(BaseW,z)))!=0 || leadcoef(BaseW)!=1){ERROR("FINITE_SQUAREFREE_Q_ALGEBRA");}']
    inverse_values={('1',)}
    for i,rec in enumerate(data['units']):
        for key,suffix in [('element','E'),('inverse','I'),('bezout_W','Q')]:add('Unit'+str(i)+suffix,univ(rec[key]))
        eq('Unit'+str(i)+'E*Unit'+str(i)+'I+BaseW*Unit'+str(i)+'Q-1','EXACT_COEFFICIENT_UNIT_'+str(i),False);inverse_values.add(tuple(rec['inverse']))
    for key,name in [('polynomial','Psource'),('normalizing_factor','Punit')]:add(name,core['B_cover'][key])
    add('Compatibility',compat['universal_compatibility']);add('ADen',core['A_denominator']);add('AConst',core['A_constant']);add('Aroot',univ(data['A0']));add('Broot',univ(data['B0']))
    checks+=['if(deg(gcd(Punit,BaseW))!=0 || deg(gcd(ADen,BaseW))!=0){ERROR("B_CONTENT_OR_A_DENOMINATOR_NOT_UNIT");}']
    eq('ADen*Aroot+AConst','EXACT_A_GRAPH')
    assert len(data['euclidean_traces'])==1;trace=data['euclidean_traces'][0];assert trace['label']=='B'
    for i,values in enumerate(trace['initial']):add('Initial'+str(i),outer(values))
    eq('Initial0-Psource','ACTUAL_B_COVER_INPUT');eq('Initial1-Compatibility','ACTUAL_UNIVERSAL_COMPATIBILITY_INPUT')
    checks+=['poly Left=Initial0;poly Right=Initial1;poly Remainder;']
    for i,(q,scale) in enumerate(zip(trace['quotients'],trace['remainder_scales'])):
        assert tuple(scale) in inverse_values;add('Quot'+str(i),outer(q));add('Scale'+str(i),univ(scale))
        checks+=['Remainder=reduce(Left-Quot'+str(i)+'*Right,ModW);Left=Right;Right=reduce(Scale'+str(i)+'*Remainder,ModW);']
    assert len(trace['quotients'])==len(trace['remainder_scales']) and tuple(trace['final_scale']) in inverse_values
    add('FinalScale',univ(trace['final_scale']));add('BGcd',outer(data['B_gcd']));add('TraceGcd',outer(trace['gcd']))
    eq('Right','EUCLIDEAN_TERMINAL_ZERO');eq('FinalScale*Left-TraceGcd','EUCLIDEAN_FINAL_SCALE');eq('TraceGcd-BGcd','FINAL_B_GCD_MATCH');eq('BGcd-B+Broot','EXACT_LINEAR_B_GRAPH')
    checks.append('print("ALL_EXACT_UNITS_AND_Q_BACKGROUND_GRAPH_OK");')
    maxpowers=[0]*len(names)
    source_polys=[s for row in module['linear_rows'] for s in row['coefficients']]+[source['rows'][r['index']]['polynomial'] for r in data['original_checks']]
    for text in source_polys:
        for c,ex in parse_terms(text):
            for key,e in ex.items():assert key in names;maxpowers[names.index(key)]=max(maxpowers[names.index(key)],e)
    for i,text in enumerate(data['kernel']['direction']):add('Direction'+str(i),univ(text))
    checks+=['matrix Powers['+str(len(names)-1)+']['+str(max(maxpowers)+1)+'];int ii;int jj;list Images='+','.join(['Direction'+str(i) for i in range(n)]+['Aroot','Broot','z'])+';',
      'for(ii=1;ii<=size(Images);ii++){Powers[ii,1]=1;}']
    for i,maxpower in enumerate(maxpowers[:-1]):
        for j in range(1,maxpower+1):checks.append('Powers['+str(i+1)+','+str(j+1)+']=reduce(Powers['+str(i+1)+','+str(j)+']*Images['+str(i+1)+'],ModW);')
    checks.append('''proc actualValue(poly f)
{poly answer=0;poly term;intvec ex;int j;int d;
 while(f!=0){ex=leadexp(f);term=leadcoef(f);d=0;
 for(j=1;j<='''+str(len(names)-1)+''';j++){term=reduce(term*Powers[j,ex[j]+1],ModW);if(j<='''+str(n)+'''){d=d+ex[j];}}
 answer=answer+term*delta^d;f=f-lead(f);}
 return(reduce(answer,ModW));}
''')
    evaluated=[]
    for i,row in enumerate(module['linear_rows']):
        out=[]
        for j,text in enumerate(row['coefficients']):
            name=add('SourceM'+str(i)+'_'+str(j),text);ev='ValueM'+str(i)+'_'+str(j);checks.append('poly '+ev+'=actualValue('+name+');');out.append(ev)
        evaluated.append(out);eq('+'.join(ev+'*Direction'+str(j) for j,ev in enumerate(out)),'ALL_ORIGINAL_MODULE_KERNEL_'+str(i))
    ids=data['kernel']['rows'];free=data['kernel']['free'];assert len(ids)==n-1
    for j,values in enumerate(data['kernel']['cofactors']):
        cof=add('Cofactor'+str(j),univ(values));eq(cof+'-('+str((-1)**j)+'*('+determinant([[evaluated[i][k] for k in range(n) if k!=j] for i in ids])+'))','ACTUAL_KERNEL_COFACTOR_'+str(j))
        eq(cof+'-Cofactor'+str(free)+'*Direction'+str(j),'EXACT_NORMALIZED_KERNEL_'+str(j))
    checks+=['if(deg(gcd(Cofactor'+str(free)+',BaseW))!=0){ERROR("ACTUAL_N_MINUS_ONE_MINOR_NOT_UNIT");}', 'print("ACTUAL_Q_MODULE_KERNEL_LINE_OK");']
    forcing=None
    for rec in data['original_checks']:
        i=rec['index'];source_text=source['rows'][i]['polynomial'];actualdegree=max(sum(ex.get('e'+str(j),0) for j in range(n)) for c,ex in parse_terms(source_text));assert actualdegree==rec['original_degree']
        add('Original'+str(i),source_text);add('StoredOriginal'+str(i),outer(rec['polynomial'],'delta'));eq('actualValue(Original'+str(i)+')-StoredOriginal'+str(i),'ACTUAL_Q_SOURCE_SUBSTITUTION_'+str(i))
        if i==data['forcing_row']:
            assert len(rec['polynomial'])==2 and not rec['polynomial'][0];forcing=add('ForcingCoefficient',univ(rec['polynomial'][1]));eq('StoredOriginal'+str(i)+'-ForcingCoefficient*delta','EXACT_DEGREE_DROP_UNIT_LINEAR_ROW')
    assert forcing and data['forcing_row']==(1 if line=='g_2' else 0)
    checks += ['if(deg(gcd(ForcingCoefficient,BaseW))!=0){ERROR("FORCING_LINEAR_COEFFICIENT_NOT_UNIT");}',
      'print("ORIGINAL_ROW_EXACTLY_UNIT_TIMES_DELTA_OK");print("GUARD_ON_EXACT_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_guard_on_exact_'+line);parts=arithmetic_parts(base,polys,stamp)
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R=0,('+','.join(names)+'),lp;short=0;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+checks)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'GUARD_ON_EXACT_CERTIFICATE_COMPLETE',seconds=args.seconds)
    report.update(updated=stamp+' by X41 (Codex)',line=line,degree=degree,unit_witnesses=len(data['units']),kernel_rows=ids,forcing_row=data['forcing_row'],sources={files.ref(path):files.sha(path) for d,path in loaded},artifacts=[files.pack(path) for path in parts+[script,log]],scope='Exact Q finite-algebra units/Euclid, necessary B graph, actual original module cofactors/kernel, and exact original row unit-times-delta cancellation. Source compatibility and parameter-bound construction are separate upstream gates.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('LINE',line,'PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
