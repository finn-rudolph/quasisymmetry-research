# Last updated 2026-11-22 21:33 by X41 (Codex), independent assistant
"""Independent exact finite-cover and modular arithmetic replay; no GB.

Checks the rational parameter resultant and its squarefree normalization,
prime-integrality, all modular units and Euclidean chains, the full-degree
finite A/B covers, and the final original-row unit combination. The previously
checked original-zero-offset/source-resultant chain is tied by exact hashes.
"""
import argparse,json,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent

def univariate(coeff,var='z'):
    return '+'.join(str(c)+'*'+var+'^'+str(i) for i,c in enumerate(coeff) if str(c)!='0').replace('+-','-') or '0'

def outer(coeff,var):
    return '+'.join('('+univariate(c)+')*'+var+'^'+str(i) for i,c in enumerate(coeff) if c) or '0'

def one_line(line):
    p=65521
    data,dp=read('guard_zero_finite_'+line+'_p65521')
    bound,bp=read('guard_explicit_'+line+'_zero')
    source,sp=read('guard_zero_offsets_'+line)
    original,op=read('guard_offsets_'+line)
    paths=[dp,bp,sp,op]
    previous=HERE/'runs/check_guard_zero_offsets.json';prev=json.loads(previous.read_text());assert prev['passed']
    for path in (sp,op):assert prev['sources'][files.ref(path)]==files.sha(path),'upstream source changed'
    assert data['prime']==p and data['line']==bound['line']==source['line']==line
    assert data['status']=='MODULAR EMPTY: all original zero-offset rows have unit B gcd'
    assert data['surviving_parameter_polynomial']==[1]
    assert source['names']==['A','B','z'] and bound['names']==['B','z']
    checks=[];decl=[];polys=[];denominator_checks=0
    def audit(text):
        nonlocal denominator_checks
        for co,mon in parse_terms(text):
            assert Fraction(co).denominator%p and set(mon)<={'A','B','z'};denominator_checks+=1
    def addq(name,text):
        audit(text);polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    for i,row in enumerate(source['source_polynomials']):addq('QS'+str(i),row['polynomial'])
    for i,row in enumerate(source['B_resultants']):addq('QP'+str(i),row['polynomial'])
    zp=bound['zero_offset_plane'];assert zp['source_first']==0 and isinstance(zp['combination_base'],int)
    addq('QCombo',zp['second']);addq('QResultant',zp['resultant'])
    assert len(bound['parameter_factors'])==1
    addq('QBound',bound['parameter_factors'][0]['polynomial']);addq('QW',univariate(data['W_rational_low_first']))
    combination='+'.join(str(zp['combination_base']**i)+'*QP'+str(i+1) for i in range(len(source['B_resultants'])-1)) or '0'
    qchecks=['if(QCombo-('+combination+')!=0){ERROR("ACTUAL_ZERO_OFFSET_PLANE_COMBINATION_FAILED");}',
      'if(resultant(QP0,QCombo,A)-QResultant!=0 || QResultant==0){ERROR("EXACT_PARAMETER_RESULTANT_FAILED");}',
      'if(QResultant-leadcoef(QResultant)*QBound!=0){ERROR("BOUND_NORMALIZATION_FAILED");}',
      'poly QSquarefree=QResultant;while(subst(QSquarefree,z,0)==0){QSquarefree=QSquarefree/z;}',
      'QSquarefree=QSquarefree/gcd(QSquarefree,diff(QSquarefree,z));QSquarefree=QSquarefree/leadcoef(QSquarefree);',
      'if(QSquarefree-QW!=0 || leadcoef(QW)!=1){ERROR("EXACT_SQUAREFREE_PARAMETER_COVER_FAILED");}',
      'print("RATIONAL_ORIGINAL_PARAMETER_RESULTANT_AND_SQUAREFREE_COVER_OK");']
    mdecl=[]
    def add(name,text):mdecl.append('poly '+name+'='+text+';');return name
    def check(expr,label,mod=True):checks.append('if('+('reduce('+expr+',ModW)' if mod else '('+expr+')')+'!=0){ERROR("'+label+'");}')
    add('W',univariate(data['W_modular_low_first']))
    checks+=['ideal ModW=W;attrib(ModW,"isSB",1);']
    check('W-imap(Q,QW)','ACTUAL_MODULAR_PARAMETER_COVER',False)
    assert data['W_modular_low_first'][-1]==1 and data['W_rational_low_first'][-1]=='1'
    invmap={};unit_scales={(1,)}
    for i,u in enumerate(data['units']):
        for suffix,key in (('E','element'),('I','inverse'),('Q','bezout_W')):add('U'+str(i)+suffix,univariate(u[key]))
        check('U'+str(i)+'E*U'+str(i)+'I+W*U'+str(i)+'Q-1','EXACT_COEFFICIENT_BEZOUT_'+str(i),False)
        invmap[tuple(u['element'])]=i;unit_scales.add(tuple(u['inverse']))
    assert (0,1) in invmap and data['z_unit_on_parameter_cover']
    for i,values in enumerate(data['A_planes']):
        add('Plane'+str(i),outer(values,'A'));check('Plane'+str(i)+'-imap(Q,QP'+str(i)+')','ACTUAL_A_PLANE_'+str(i))
    assert len(data['A_planes'])==len(source['B_resultants'])
    ci=data['A_cover_source_index'];assert ci==0
    ac=data['A_planes'][ci];degree=max(mon.get('A',0) for co,mon in parse_terms(source['B_resultants'][ci]['polynomial']))
    assert degree==data['A_cover_degree']==len(ac)-1 and tuple(ac[-1]) in invmap
    aci=invmap[tuple(ac[-1])]
    checks+=['poly RunningA=reduce(Plane'+str(ci)+'*U'+str(aci)+'I,ModW);']
    traces=data['euclidean_traces']
    for i,t in enumerate(traces):
        var='A' if t['label'].startswith('A ') else 'B'
        for j,poly in enumerate(t['initial']):add('T'+str(i)+'I'+str(j),outer(poly,var))
        for j,poly in enumerate(t['quotients']):add('T'+str(i)+'Q'+str(j),outer(poly,var))
        for j,scale in enumerate(t['remainder_scales']):
            assert tuple(scale) in unit_scales;add('T'+str(i)+'S'+str(j),univariate(scale))
        assert tuple(t['final_scale']) in unit_scales;add('T'+str(i)+'Final',univariate(t['final_scale']))
        add('T'+str(i)+'Gcd',outer(t['gcd'],var))
    def replay(i,left,right):
        t=traces[i];prefix='T'+str(i);check(prefix+'I0-('+left+')','TRACE_ACTUAL_LEFT_'+str(i));check(prefix+'I1-('+right+')','TRACE_ACTUAL_RIGHT_'+str(i))
        assert len(t['quotients'])==len(t['remainder_scales'])
        checks.append('poly '+prefix+'R0='+prefix+'I0;poly '+prefix+'R1='+prefix+'I1;poly '+prefix+'Next;')
        for j in range(len(t['quotients'])):
            checks.append(prefix+'Next=reduce('+prefix+'R0-'+prefix+'Q'+str(j)+'*'+prefix+'R1,ModW);'+prefix+'R0='+prefix+'R1;'+prefix+'R1=reduce('+prefix+'S'+str(j)+'*'+prefix+'Next,ModW);')
        check(prefix+'R1','TRACE_TERMINATES_AT_ZERO_'+str(i));check(prefix+'Final*'+prefix+'R0-'+prefix+'Gcd','TRACE_FINAL_NORMALIZATION_'+str(i))
    a_trace_indices=[i for i,t in enumerate(traces) if t['label'].startswith('A ')]
    assert [int(traces[i]['label'].split()[1]) for i in a_trace_indices]==list(range(1,len(data['A_planes'])))
    for i in a_trace_indices:
        index=int(traces[i]['label'].split()[1]);replay(i,'RunningA','Plane'+str(index));checks.append('RunningA=T'+str(i)+'Gcd;')
    add('AGcd',outer(data['A_gcd'],'A'));add('Aroot',univariate(data['A0']))
    check('RunningA-AGcd','FINAL_A_GCD');check('AGcd-A+Aroot','LINEAR_A_COORDINATE')
    assert len(data['A_gcd'])==2 and data['A_gcd'][-1]==[1]
    checks.append('print("ALL_UNITS_AND_FINITE_A_COVER_AND_A_COORDINATE_OK");')
    for i,rec in enumerate(data['original_B_rows']):
        index=rec['source_index'];assert index==i
        add('BRow'+str(index),outer(rec['polynomial'],'B'))
        degree=max(mon.get('B',0) for co,mon in parse_terms(source['source_polynomials'][index]['polynomial']))
        assert degree==rec['original_B_degree']
        check('BRow'+str(index)+'-subst(imap(Q,QS'+str(index)+'),A,Aroot)','ACTUAL_ORIGINAL_B_ROW_'+str(index))
    bi=data['B_cover_source_index'];first=next(rec for rec in data['original_B_rows'] if rec['source_index']==bi)
    assert len(first['polynomial'])-1==first['original_B_degree'] and first['original_B_degree']>0
    assert tuple(first['polynomial'][-1]) in invmap;binv=invmap[tuple(first['polynomial'][-1])]
    checks.append('poly RunningB=reduce(BRow'+str(bi)+'*U'+str(binv)+'I,ModW);')
    b_traces=[i for i,t in enumerate(traces) if t['label'].startswith('B original ')]
    assert [int(traces[i]['label'].split()[-1]) for i in b_traces]==list(range(bi+1,len(data['original_B_rows'])))
    for i in b_traces:
        index=int(traces[i]['label'].split()[-1]);replay(i,'RunningB','BRow'+str(index));checks.append('RunningB=T'+str(i)+'Gcd;')
    add('BGcd',outer(data['B_gcd'],'B'));add('Broot',univariate(data['B0']))
    check('RunningB-BGcd','FINAL_B_GCD');check('BGcd-B+Broot','LINEAR_B_COORDINATE')
    assert len(data['B_gcd'])==2 and data['B_gcd'][-1]==[1]
    checks.append('print("ORIGINAL_FULL_DEGREE_FINITE_B_COVER_AND_B_COORDINATE_OK");poly Previous=W;')
    used=[]
    for i,t in enumerate(data['parameter_intersection_trace']):
        index=t['source_index'];used.append(index)
        for suffix,key in (('Residual','residual'),('Previous','previous_modulus'),('S','bezout_previous'),('T','bezout_residual'),('Next','new_modulus')):
            add('X'+str(i)+suffix,univariate(t[key]))
        check('X'+str(i)+'Residual-subst(subst(imap(Q,QS'+str(index)+'),A,Aroot),B,Broot)','ACTUAL_FINAL_SOURCE_RESIDUE_'+str(i))
        check('X'+str(i)+'Previous-Previous','PARAMETER_INTERSECTION_PREVIOUS_'+str(i),False)
        check('X'+str(i)+'S*Previous+X'+str(i)+'T*X'+str(i)+'Residual-X'+str(i)+'Next','UNREDUCED_PARAMETER_BEZOUT_'+str(i),False)
        checks.append('Previous=X'+str(i)+'Next;')
    assert used==list(range(len(used))) and used
    check('Previous-1','ORIGINAL_SOURCE_UNIT_IDEAL',False)
    checks+=['if(Previous-1+1==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("ALL_ORIGINAL_SOURCE_RESIDUES_AND_UNIT_COMBINATION_OK FAULT_REJECTED");print("GUARD_ZERO_FINITE_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_guard_zero_finite_'+line)
    qparts=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring Q=0,(A,B,z),lp;ideal I;']
    lines+=['execute(read("'+files.ref(path)+'"));' for path in qparts]+decl+qchecks
    lines+=['ring R=65521,(A,B,z),lp;']+mdecl+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'GUARD_ZERO_FINITE_CERTIFICATE_COMPLETE',seconds=180)
    report.update(updated=stamp+' by X41 (Codex)',line=line,prime=p,parameter_cover_degree=len(data['W_modular_low_first'])-1,
      A_cover_degree=data['A_cover_degree'],B_cover_degree=first['original_B_degree'],unit_witnesses=len(data['units']),euclidean_traces=len(traces),
      rational_coefficient_denominator_checks=denominator_checks,final_original_rows=used,
      sources={files.ref(path):files.sha(path) for path in paths+[previous]},
      scope='Independent exact rational parameter-resultant and squarefree-cover replay, p-integrality, all modular units/Euclidean chains, original finite A/B covers, and final source unit identity. Together with the finite-model Nakayama proof excludes every original zero-offset solution on this line; nonzero offsets are separate.',
      artifacts=[files.pack(path) for path in qparts+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n')
    print('LINE',line,'PASSED',report['passed'],'SECONDS',report['seconds'],'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=('all','g_m16','g_m8','g_2','g_8'),default='all');a=ap.parse_args()
    for line in (('g_m16','g_m8','g_2','g_8') if a.line=='all' else (a.line,)):one_line(line)
if __name__=='__main__':main()
