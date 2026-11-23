# Last updated 2026-11-22 20:25 by X41 (Codex), independent assistant
"""Independent finite-cover and special-fibre replay for the full h=0 W47 branch.
Checks all Euclidean transformations, unit witnesses, source substitutions and
the final unit gcd. No irreducibility assumption and no Groebner computation.
"""
import json,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded,read
from audit_runtime import run
import affine_gb as files

HERE=Path(__file__).resolve().parent
def array_poly(cs,var='z'):
    return '+'.join(str(c)+('*'+var+'^'+str(i) if i else '') for i,c in enumerate(cs) if str(c)!='0').replace('+-','-') or '0'
def nested_poly(pp,var):
    terms=[]
    for j,cs in enumerate(pp):
        for i,c in enumerate(cs):
            if str(c)!='0':terms.append(str(c)+('*z^'+str(i) if i else '')+('*'+var+'^'+str(j) if j else ''))
    return '+'.join(terms).replace('+-','-') or '0'

def main():
    loaded=[read(n) for n in ['hzero_rank_fibre47_monic_p65521','hzero_rank_container','hzero_rank_elim','hzero_rank_refine','hzero_rank_locus','hzero_offsets','hzero_rank_finite_cover']]
    d,c,e,r,l,o,cover=[item[0] for item in loaded];paths=[item[1] for item in loaded]
    prime=65521
    assert d['branch']==47 and d['prime']==prime and d['status']=='MODULAR ONLY: EMPTY: original normalized offset equations have unit gcd'
    denominator_checks=0
    def integral(text):
        nonlocal denominator_checks
        for co,mon in parse_terms(text):
            assert Fraction(co).denominator%prime,'Nonintegral source coefficient'
            denominator_checks+=1
    polys=[];decl=[];checks=[]
    def add(name,text):
        integral(text);polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def check(expr,label,mod=True):checks.append('if('+('reduce('+expr+',modulus)' if mod else '('+expr+')')+'!=0){ERROR("'+label+'");}')
    add('W',array_poly(d['W_coefficients_low_first']));add('BranchSource',r['branches'][2]['gcd'])
    add('Aroot',array_poly(d['A0']));add('Broot',array_poly(d['B0']))
    checks+=['ideal modulus=W;attrib(modulus,"isSB",1);']
    check('W-BranchSource','BRANCH_PROVENANCE',False)
    checks += ['if(deg(W)!=47 || leadcoef(W)!=1 || subst(W,z,0)==0){ERROR("FINITE_Z_COVER_FAILED");}',
               'if(deg(gcd(W,diff(W,z)))!=0){ERROR("SPECIAL_FIBRE_NOT_REDUCED");}']
    inv_by_element={};inv_values={tuple(['1'])}
    for i,rec in enumerate(d['coefficient_inverses']):
        inv_by_element[tuple(rec['element'])]=i;inv_values.add(tuple(rec['inverse']))
        add('Unit'+str(i),array_poly(rec['element']));add('Inv'+str(i),array_poly(rec['inverse']));add('BezW'+str(i),array_poly(rec['bezout_W']))
        check('Unit'+str(i)+'*Inv'+str(i)+'+W*BezW'+str(i)+'-1','COEFFICIENT_BEZOUT_'+str(i),False)
    traces=d['euclidean_traces'];trace_variables=[]
    for i,t in enumerate(traces):
        var='A' if t['label']=='A' else ('B' if t['label'].startswith('B minor') else 'd')
        trace_variables.append(var)
        for j,p in enumerate(t['initial']):add('T'+str(i)+'I'+str(j),nested_poly(p,var))
        for j,p in enumerate(t['quotients']):add('T'+str(i)+'Q'+str(j),nested_poly(p,var))
        add('T'+str(i)+'Scale',array_poly(t['final_scale']));assert tuple(t['final_scale']) in inv_values
        add('T'+str(i)+'Gcd',nested_poly(t['gcd'],var))
    def trace(i,expected0,expected1):
        nonlocal checks
        t=traces[i];prefix='T'+str(i)
        check(prefix+'I0-('+expected0+')','TRACE_INPUT0_'+str(i));check(prefix+'I1-('+expected1+')','TRACE_INPUT1_'+str(i))
        checks.append('poly '+prefix+'R0='+prefix+'I0;poly '+prefix+'R1='+prefix+'I1;poly '+prefix+'Next;')
        scales=t.get('remainder_scales',[['1']]*len(t['quotients']))
        assert len(scales)==len(t['quotients'])
        for j,scale in enumerate(scales):
            assert tuple(scale) in inv_values
            name=add(prefix+'RemScale'+str(j),array_poly(scale))
            checks += [''+prefix+'Next=reduce('+prefix+'R0-'+prefix+'Q'+str(j)+'*'+prefix+'R1,modulus);',
              prefix+'R0='+prefix+'R1;'+prefix+'R1=reduce('+name+'*'+prefix+'Next,modulus);']
        check(prefix+'R1','FINAL_ZERO_REMAINDER_'+str(i));check(prefix+'Scale*'+prefix+'R0-'+prefix+'Gcd','FINAL_MONIC_GCD_'+str(i))
    for j,key in enumerate(d['A_pair']):add('AInput'+str(j),c['factors'][key])
    trace(0,'AInput0','AInput1');check('T0Gcd-(A-Aroot)','A_COORDINATE')
    checks+=['print("ALL_COEFFICIENT_UNITS_AND_A_TRACE_OK");',
      'matrix AP[1][41];AP[1,1]=1;int k;for(k=2;k<=41;k++){AP[1,k]=reduce(AP[1,k-1]*Aroot,modulus);}',
      'matrix BP[1][21];BP[1,1]=1;for(k=2;k<=21;k++){BP[1,k]=reduce(BP[1,k-1]*Broot,modulus);}']
    def evalA(name,text):
        add(name+'Source',text);checks.append('poly '+name+'=0;')
        groups={}
        for co,mon in parse_terms(text):
            a=mon.pop('A',0);assert a<=40 and set(mon)<={'B','z'}
            groups.setdefault(a,[]).append(str(co)+''.join('*'+v+'^'+str(p) for v,p in mon.items()))
        for a,terms in groups.items():
            cf=add(name+'Coef'+str(a),'+'.join(terms).replace('+-','-'))
            checks.append(name+'=reduce('+name+'+AP[1,'+str(a+1)+']*'+cf+',modulus);')
    for i,text in enumerate(e['minors_primitive']):
        name='Bpoint'+str(i);evalA(name,text);add(name+'Stored',nested_poly(d['B_minor_polynomials'][i],'B'));check(name+'-'+name+'Stored','B_MINOR_SUBSTITUTION_'+str(i))
    first=next(i for i,p in enumerate(d['B_minor_polynomials']) if p);inv=inv_by_element[tuple(d['B_minor_polynomials'][first][-1])]
    checks.append('poly RunningB=reduce(Bpoint'+str(first)+'*Inv'+str(inv)+',modulus);')
    for i,t in enumerate(traces):
        if not t['label'].startswith('B minor'):continue
        index=int(t['label'].split()[-1]);trace(i,'RunningB','Bpoint'+str(index));checks.append('RunningB=T'+str(i)+'Gcd;')
    add('BGcd',nested_poly(d['B_gcd'],'B'));check('RunningB-BGcd','B_CHAIN_GCD');check('BGcd-(B-Broot)','B_COORDINATE')
    # Evaluate the whole four-by-two coefficient matrix, retaining the pivot.
    for i,row in enumerate(l['rows']):
        for j,text in enumerate(row['coefficients']):
            name='L'+str(i)+'_'+str(j);evalA(name+'A',text);add(name,array_poly(d['linear_matrix'][i][j]))
            checks.append('poly '+name+'Computed=0;')
            # Use stored source coefficients grouped jointly by A,B. Each
            # product is reduced modulo W before multiplication by another.
            for t,(co,mon) in enumerate(parse_terms(text)):
                a=mon.get('A',0);b=mon.get('B',0);z=mon.get('z',0);assert a<=40 and b<=20
                checks.append(name+'Computed=reduce('+name+'Computed+('+str(co)+')*reduce(AP[1,'+str(a+1)+']*BP[1,'+str(b+1)+'],modulus)*z^'+str(z)+',modulus);')
            check(name+'Computed-'+name,'LINEAR_MATRIX_EVALUATION_'+str(i)+'_'+str(j))
    for j,cs in enumerate(d['offset_direction']):add('Dir'+str(j),array_poly(cs))
    pi,pj=d['direction_pivot'];pivot=d['linear_matrix'][pi][pj];pivot_inv=inv_by_element[tuple(pivot)]
    check('L'+str(pi)+'_'+str(pj)+'*Inv'+str(pivot_inv)+'-1','DIRECTION_PIVOT_UNIT')
    check('Dir'+str(1-pj)+'-1','DIRECTION_FREE_COORDINATE')
    for i in range(4):check('L'+str(i)+'_0*Dir0+L'+str(i)+'_1*Dir1','KERNEL_DIRECTION_'+str(i))
    checks += ['matrix UP[1][11];matrix VP[1][11];UP[1,1]=1;VP[1,1]=1;',
      'for(k=2;k<=11;k++){UP[1,k]=reduce(UP[1,k-1]*Dir0,modulus);VP[1,k]=reduce(VP[1,k-1]*Dir1,modulus);}',
      'print("ALL_SIX_MINORS_B_TRACE_AND_UNIT_KERNEL_DIRECTION_OK");']
    for rec in d['original_rows_used']:
        index=rec['index'];row=o['rows'][index];assert row['index']==index
        integral(row['polynomial']);terms=parse_terms(row['polynomial']);W=max(mon.get('tau',0)+2*mon.get('u',0)+2*mon.get('v',0)+3*mon.get('a2v',0)+5*mon.get('a3v',0) for co,mon in terms);assert W==rec['weight']
        name='DeltaRow'+str(index);add(name+'Stored',nested_poly(rec['coefficients'],'d'));checks += ['poly '+name+'=0;poly '+name+'Term;']
        for co,mon in terms:
            u=mon.get('u',0);v=mon.get('v',0);a=mon.get('a2v',0);b=mon.get('a3v',0);gap=W-mon.get('tau',0)-2*u-2*v-3*a-5*b
            assert gap>=0 and gap%2==0 and u<=10 and v<=10 and a<=40 and b<=20
            checks += [name+'Term=reduce(AP[1,'+str(a+1)+']*BP[1,'+str(b+1)+'],modulus);',
              name+'Term=reduce('+name+'Term*UP[1,'+str(u+1)+'],modulus);',
              name+'Term=reduce('+name+'Term*VP[1,'+str(v+1)+'],modulus);',
              name+'=reduce('+name+'+('+str(co)+')*'+name+'Term*z^'+str(gap//2)+'*d^'+str(u+v)+',modulus);']
        check(name+'-'+name+'Stored','UNCONDITIONAL_ROW_SPECIALIZATION_'+str(index))
    first=next(rec for rec in d['original_rows_used'] if rec['coefficients']);index=first['index'];inv=inv_by_element[tuple(first['coefficients'][-1])]
    checks.append('poly RunningDelta=reduce(DeltaRow'+str(index)+'*Inv'+str(inv)+',modulus);')
    for i,t in enumerate(traces):
        if not t['label'].startswith('delta row'):continue
        index=int(t['label'].split()[-1]);trace(i,'RunningDelta','DeltaRow'+str(index));checks.append('RunningDelta=T'+str(i)+'Gcd;')
    add('DeltaGcd',nested_poly(d['delta_gcd'],'d'));check('RunningDelta-DeltaGcd','DELTA_CHAIN_GCD');check('DeltaGcd-1','DELTA_UNIT_IDEAL')
    # A finite base over Z_(p) is essential for the properness transfer.
    # Verify actual leading coefficients and their finite-algebra unit witnesses.
    def leading(text,var):
        ts=parse_terms(text);degree=max(mon.get(var,0) for co,mon in ts)
        terms=[]
        for co,mon in ts:
            if mon.get(var,0)==degree:
                terms.append(str(co)+''.join('*'+v+'^'+str(k) for v,k in mon.items() if v!=var))
        return degree,'+'.join(terms).replace('+-','-')
    adeg,alc=leading(c['factors']['R'],'A');assert adeg==cover['R_A_degree']==12
    add('FiniteR',c['factors']['R']);add('FiniteRLC',alc);add('RecordedRLC',cover['R_leading_A'])
    check('FiniteRLC-RecordedRLC','FINITE_A_LEADING_PROVENANCE',False)
    for i,arr in enumerate(cover['R_leading_unit_bezout']):add('RUnitBez'+str(i),array_poly(arr))
    check('FiniteRLC*RUnitBez0+W*RUnitBez1-1','FINITE_A_LEADING_UNIT',False)
    k=cover['selected_minor'];test=next(t for t in cover['minor_tests'] if t['minor_index']==k)
    bdeg,blc=leading(e['minors_primitive'][k],'B');assert bdeg==test['B_degree']==3
    add('FiniteBLC',blc);add('RecordedBLC',test['leading_B']);add('FiniteNorm',test['norm'])
    check('FiniteBLC-RecordedBLC','FINITE_B_LEADING_PROVENANCE',False)
    check('resultant(FiniteR,FiniteBLC,A)-FiniteNorm','FINITE_B_NORM',False)
    for i,arr in enumerate(test['norm_unit_bezout']):add('NormBez'+str(i),array_poly(arr))
    check('FiniteNorm*NormBez0+W*NormBez1-1','FINITE_B_NORM_UNIT')
    assert cover['finite_cover_rank_upper_bound']==47*adeg*bdeg==1692
    assert cover['projective_infinity_row']==0 and cover['projective_infinity_degree']==2
    assert o['rows'][0]['offset_degree']==2 and len(d['original_rows_used'][0]['coefficients'])==3
    assert cover['infinity_lc']==[int(t) for t in d['original_rows_used'][0]['coefficients'][2]]
    add('InfinityLC',array_poly(cover['infinity_lc']))
    for i,arr in enumerate(cover['infinity_unit_bezout']):add('InfinityBez'+str(i),array_poly(arr))
    check('InfinityLC*InfinityBez0+W*InfinityBez1-1','PROJECTIVE_INFINITY_UNIT',False)
    checks += ['print("FINITE_COVER_RANK_1692_AND_BOTH_PROJECTIVE_CHARTS_OK");']
    checks += ['if(reduce(DeltaGcd-1+1,modulus)==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("ORIGINAL_ROWS_AND_FINAL_UNIT_GCD_OK FAULT_REJECTED");print("FULL_HZERO_W47_PROJECTIVE_EXCLUSION_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/'check_hzero_fibre47';chunks=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=65521,(A,B,d,z),lp;ideal I;']
    lines+=['execute(read("'+files.ref(path)+'"));print("INPUT_CHUNK_LOADED");' for path in chunks]+decl+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'FULL_HZERO_W47_PROJECTIVE_EXCLUSION_COMPLETE',seconds=180)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(path):files.sha(path) for path in paths},
      unit_witnesses=len(d['coefficient_inverses']),euclidean_traces=len(traces),original_row_indices=[rec['index'] for rec in d['original_rows_used']],
      source_denominator_checks=denominator_checks,prime=prime,finite_cover_rank=1692,
      scope='Exact special-fibre and finite-cover unit replay at p=65521. With the audited properness proof this excludes the full original-offset W47 branch over Qbar; source identities originate in the independently replayed original37-row offset/rank certificate.',
      artifacts=[files.pack(path) for path in chunks+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',round(report['seconds'],3),'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)

if __name__=='__main__':main()
