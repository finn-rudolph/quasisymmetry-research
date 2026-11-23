# Last updated 2026-11-22 22:14 by X41 (Codex), independent assistant
"""Independent exact source, Sylvester-leading and finite-cubic unit checks.
Only polynomial identities, small determinants and univariate Euclid; no GB.
"""
import argparse,json,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--curve',choices=('r3','H'),required=True);args=ap.parse_args();p=65521
    records=[read(n) for n in ['exceptional_rank_curve_'+args.curve,'curve_cover_leading_'+args.curve,'scaled_offset_module_cubic','scaled_offset_short','scaled_offset_T_compact']]
    curve,cover,module,short,compact=[d for d,path in records];qp=HERE/'runs/curve_T_quotient.json';qd=json.loads(qp.read_text());qrec=next(v for v in qd['curves'] if v['curve']==args.curve)
    assert cover['source_sha256']==files.sha(records[0][1]) and cover['shortK_source_sha256']==files.sha(records[3][1]) and qd['source_sha256']==files.sha(records[4][1])
    for name,digest in curve['source_hashes'].items():assert files.sha(HERE/'runs'/name)==digest
    oldcheck=HERE/'runs/check_scaled_offset_module_cubic.json';oldreport=json.loads(oldcheck.read_text());assert oldreport['passed'] and oldreport['sources'][files.ref(records[2][1])]==files.sha(records[2][1])
    t0=cover['closed_parameter'];assert (args.curve,t0) in [('r3',1),('H',6)]
    polys=[];decl=[];checks=[];modchecks=[];coefficient_count=0
    def add(name,text):
        nonlocal coefficient_count
        text=text.replace('+-','-')
        for c,m in parse_terms(text):assert c.denominator%p;coefficient_count+=1
        polys.append(text);decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(expr,label,target=checks):target.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    def univ(cs,v):return '+'.join(str(c)+'*'+v+'^'+str(i) for i,c in enumerate(cs)).replace('+-','-') or '0'
    def spec(expr):return 'subst(subst(('+expr+'),r,'+('3' if args.curve=='r3' else 't')+'),z,'+('t' if args.curve=='r3' else '24-7*t')+')'
    def closed(expr):return 'subst(('+expr+'),t,'+str(t0)+')'
    def det(ids):
        a,b,c=['M'+str(i)+'_' for i in ids]
        return a+'0*('+b+'1*'+c+'2-'+b+'2*'+c+'1)-'+a+'1*('+b+'0*'+c+'2-'+b+'2*'+c+'0)+'+a+'2*('+b+'0*'+c+'1-'+b+'1*'+c+'0)'
    for i,row in enumerate(module['linear_consequences']):
        for j,text in enumerate(row['coefficients']):
            add('RawM'+str(i)+'_'+str(j),text);add('M'+str(i)+'_'+str(j),curve['matrix'][i][j]);eq('M'+str(i)+'_'+str(j)+'-'+spec('RawM'+str(i)+'_'+str(j)),'SOURCE_MATRIX_'+str(i)+'_'+str(j))
    add('RawK',short['K']);add('Kpoly',curve['K']);add('Kunit',cover['normalization_units'][-1]['K_normalization_unit']);eq(spec('RawK')+'-Kunit*Kpoly','K_NORMALIZATION')
    checks+=['poly Kminor='+det([0,1,5])+';poly Kfactor=Kminor/Kpoly;',
       'if(Kminor-Kfactor*Kpoly!=0 || Kfactor==0 || subst(Kfactor,A,0)!=Kfactor || subst(Kfactor,B,0)!=Kfactor){ERROR("K_NOT_PARAMETER_MULTIPLE_OF_ACTUAL_MINOR");}',
       'short=0;print("ACTUAL_K_MINOR_RATIO "+string(Kfactor));print("ACTUAL_K_MINOR_CLOSED_UNIT "+string('+closed('Kfactor')+'));']
    for i,rec in enumerate(curve['necessary_polynomials']):
        for key,prefix in [('polynomial','F'),('K_quotient','Kquot'),('removed_unit','Unit')]:add(prefix+str(i),rec[key])
        eq(det(rec['rows'])+'-Kquot'+str(i)+'*Kpoly-Unit'+str(i)+'*F'+str(i),'MINOR_MEMBERSHIP_'+str(i))
        unitrec=cover['normalization_units'][i];assert unitrec['unit']==rec['removed_unit']
        modchecks.append('if('+closed('Unit'+str(i))+'!='+unitrec['closed_value']+' || '+closed('Unit'+str(i))+'==0){ERROR("NORMALIZATION_UNIT_'+str(i)+'");}')
    modchecks.append('if('+closed('Kunit')+'!='+cover['normalization_units'][-1]['closed_value']+' || '+closed('Kunit')+'==0){ERROR("K_NORMALIZATION_NOT_UNIT");}')
    # Build the Sylvester matrix independently from exact source supports.
    coeffs=[];degrees=[]
    for text in (curve['K'],curve['necessary_polynomials'][0]['polynomial']):
        groups={}
        for c,m in parse_terms(text):
            b=m.pop('B',0);a=m.pop('A',0);assert set(m)<={'t'};groups.setdefault(b,{}).setdefault(a,[]).append(str(c)+'*t^'+str(m.get('t',0)))
        degree=max(groups);degrees.append(degree);coeffs.append([groups.get(j,{}) for j in range(degree,-1,-1)])
    m,n=degrees;assert degrees==cover['B_degrees'];matrix=[]
    for i in range(n):matrix.append([{}]*i+coeffs[0]+[{}]*(n-1-i))
    for i in range(m):matrix.append([{}]*i+coeffs[1]+[{}]*(m-1-i))
    u,v=cover['row_weights'],cover['column_weights'];assert len(u)==len(v)==m+n and sum(u)+sum(v)==cover['assignment_bound']==27 and cover['vanishing_reversed_coefficients']==0
    leading=[]
    for i,row in enumerate(matrix):
        for j,entry in enumerate(row):
            assert max(entry,default=-1000000)<=u[i]+v[j]
            leading.append(add('Lead'+str(i)+'_'+str(j),'+'.join(entry.get(u[i]+v[j],[])) or '0'))
    add('ExpectedLeading',univ(cover['resultant_leading_coefficient_in_t'],'t'))
    checks.append('matrix Leading['+str(m+n)+']['+str(m+n)+']='+','.join(leading)+';')
    eq('det(Leading)-ExpectedLeading','EXACT_SYLVESTER_LEADING_DETERMINANT')
    checks.append('print("EXACT_SOURCE_MINORS_AND_A_DEGREE27_LEADING_OK");')
    add('ClosedResultant',univ(cover['closed_resultant'],'A'))
    eq('resultant('+closed('Kpoly')+','+closed('F0')+',B)-ClosedResultant','ACTUAL_CLOSED_RESULTANT',modchecks)
    modchecks+=['if(deg(ClosedResultant)!=27 || '+closed('ExpectedLeading')+'==0){ERROR("MONIC_A_COVER_DEGREE_OR_UNIT");}']
    previous='ClosedResultant'
    for i,rec in enumerate(cover['all_B_leading_unit_trace']):
        source=curve['K'] if rec['source_index']==0 else curve['necessary_polynomials'][rec['source_index']-1]['polynomial'];groups={}
        for c,ex in parse_terms(source):
            b=ex.pop('B',0);groups.setdefault(b,[]).append(str(c)+''.join('*'+v+'^'+str(e) for v,e in ex.items()))
        assert max(groups)==rec['full_B_degree']
        actual=add('TrueLeading'+str(i),'+'.join(groups[max(groups)]));expected=add('StoredLeading'+str(i),univ(rec['leading'],'A'))
        eq(closed(actual)+'-'+expected,'TRUE_FULL_B_LEADING_'+str(i),modchecks)
        for key,prefix in [('previous_gcd','Previous'),('gcd_cofactor','Left'),('leading_cofactor','Right'),('new_gcd','Next')]:add(prefix+str(i),univ(rec[key],'A'))
        eq('Previous'+str(i)+'-'+previous,'LEADING_CHAIN_SOURCE_'+str(i),modchecks);eq('Left'+str(i)+'*Previous'+str(i)+'+Right'+str(i)+'*'+expected+'-Next'+str(i),'LEADING_UNIT_IDENTITY_'+str(i),modchecks);previous='Next'+str(i)
    modchecks.append('if(deg('+previous+')!=0 || '+previous+'==0){ERROR("JOINT_B_LEADINGS_NOT_UNIT");}')
    for key in ('P','q','H','C'):add('Compact'+key,compact[key])
    for i,text in enumerate(compact['direction']):add('Pi'+str(i),text)
    def quotientclosed(expr):return closed(spec(expr))
    add('ClosedCubic',univ(qrec['P'],'b'));eq(quotientclosed('CompactP')+'-ClosedCubic','ACTUAL_CUBIC_SOURCE',modchecks)
    for key in ('q','H','C'):eq(quotientclosed('Compact'+key)+'-'+str(qrec[key]),'CUBIC_PARAMETER_'+key,modchecks)
    modchecks += ['if(deg(ClosedCubic)!=3 || '+str(qrec['q'])+'==0 || '+str(qrec['H'])+'==0){ERROR("CUBIC_MONIC_OR_GRAPH_CHART");}ideal CubicIdeal=ClosedCubic;attrib(CubicIdeal,"isSB",1);']
    for i,text in enumerate(qrec['direction']):add('StoredPi'+str(i),univ(text,'b'));eq('reduce('+quotientclosed('Pi'+str(i))+'-StoredPi'+str(i)+',CubicIdeal)','DIRECTION_SOURCE_'+str(i),modchecks)
    previous='ClosedCubic'
    for i,rec in enumerate(qrec['unit_ideal_trace']):
        for key,prefix in [('previous_gcd','PiPrevious'),('gcd_cofactor','PiLeft'),('direction_cofactor','PiRight'),('new_gcd','PiNext')]:add(prefix+str(i),univ(rec[key],'b'))
        eq('PiPrevious'+str(i)+'-'+previous,'PI_CHAIN_SOURCE_'+str(i),modchecks);eq('PiLeft'+str(i)+'*PiPrevious'+str(i)+'+PiRight'+str(i)+'*StoredPi'+str(rec['direction_index'])+'-PiNext'+str(i),'PI_UNIT_IDENTITY_'+str(i),modchecks);previous='PiNext'+str(i)
    modchecks+=['if(deg('+previous+')!=0 || '+previous+'==0){ERROR("FULL_PI_COORDINATES_NOT_UNIT");}', 'print("FINITE_COVERS_AND_CUBIC_QUOTIENT_UNITS_OK");print("CONTENT_COVER_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_content_cover_'+args.curve);parts=arithmetic_parts(base,polys,stamp)
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(A,B,r,z,t,b),lp;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+checks+['ring S=65521,(A,B,r,z,t,b),lp;ideal I=imap(R,I);']+decl+modchecks)+'\n')
    assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'CONTENT_COVER_CERTIFICATE_COMPLETE',seconds=120)
    if report['passed']:
        line=next(v for v in log.read_text().splitlines() if v.startswith('ACTUAL_K_MINOR_CLOSED_UNIT '));value=Fraction(line.split()[-1]);assert value and value.numerator%p and value.denominator%p;report['actual_minor_K_ratio_closed']=str(value)
        ratio=next(v.split(' ',1)[1] for v in log.read_text().splitlines() if v.startswith('ACTUAL_K_MINOR_RATIO '));assert all(c.denominator%p and set(m)<={'t'} for c,m in parse_terms(ratio));report['actual_minor_K_ratio']=ratio
    report.update(updated=stamp+' by X41 (Codex)',curve=args.curve,all_rational_coefficients_p_integral=coefficient_count,sources={files.ref(path):files.sha(path) for d,path in records}|{files.ref(qp):files.sha(qp),files.ref(oldcheck):files.sha(oldcheck)},artifacts=[files.pack(path) for path in parts+[script,log]],scope='Exact actual source-minor membership, K unit ratio, implicit Sylvester Adegree27/leading coefficient, all rational coefficient integrality, joint B-leading and whole cubic pi unit ideals. No generic GB calculation.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
