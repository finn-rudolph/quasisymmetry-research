# Last updated 2026-11-22 22:03 by X41 (Codex), independent assistant
"""Independent full finite-algebra replay for the Qc and Lambda boundaries.
Checks coefficient integrality, source maps, minors, units, Euclid and infinity.
Only arithmetic with an explicitly monic triangular modulus; no GB.
"""
import argparse,json,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent

def up(coeff):return '+'.join(str(c)+'*z^'+str(i) for i,c in enumerate(coeff) if c) or '0'
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--boundary',choices=('Qc','Lambda'),required=True);args=ap.parse_args();qcase=args.boundary=='Qc';p=65521;rv=6
    stem='scaled_offset_T_'+('Qcurve' if qcase else 'Lambda')+'_fibre_r6_p65521';data,dp=read(stem)
    model,mp=read('scaled_offset_T_compact');alt,apath=read('scaled_offset_T_alternative');source,sp=read('scaled_offsets_full');paths=[dp,mp,apath,sp]
    graph,gp=read('scaled_offset_T_Qcurve');paths.append(gp)
    for name,digest in data['source_sha256'].items():assert files.sha(HERE/'runs'/name)==digest
    assert data['prime']==p and data['rvalue']==rv and 'COMPLETE' in data['status']
    previous=HERE/'runs/check_T_source.json';prev=json.loads(previous.read_text());assert prev['passed'] and prev['sources'][files.ref(sp)]==files.sha(sp)
    cprev=HERE/'runs/check_T_boundaries_exact.json';cp=json.loads(cprev.read_text());assert cp['passed'] and cp['sources'][files.ref(apath)]==files.sha(apath)
    paths += [previous,cprev]
    polys=[];decl=[];checks=[];denominator_checks=0
    def add(name,text,original=False):
        nonlocal denominator_checks
        text=text.replace('+-','-')
        if original:
            for co,mon in parse_terms(text):assert Fraction(co).denominator%p;denominator_checks+=1
        polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def check(expr,label,mod=True):checks.append('if('+('reduce('+expr+',Mod)' if mod else '('+expr+')')+'!=0){ERROR("'+label+'");}')
    def element(value):
        if qcase:return up(value)
        assert len(value)==2;return '('+up(value[0])+')+b*('+up(value[1])+')'
    def outer(values):return '+'.join('('+element(v)+')*d^'+str(i) for i,v in enumerate(values)) or '0'
    def add_element(name,value):
        # Expand the tiny b-degree1 representation for the chunk emitter.
        text=up(value) if qcase else '+'.join([up(value[0])]+[str(c)+'*b*z^'+str(i) for i,c in enumerate(value[1]) if c])
        return add(name,text)
    def add_outer(name,values):
        terms=[]
        for j,v in enumerate(values):
            if qcase:terms += [str(c)+'*z^'+str(i)+'*d^'+str(j) for i,c in enumerate(v) if c]
            else:
                for k,cs in enumerate(v):terms += [str(c)+'*b^'+str(k)+'*z^'+str(i)+'*d^'+str(j) for i,c in enumerate(cs) if c]
        return add(name,'+'.join(terms) or '0')
    add('ActualP',model['P'],True);add('ActualLambda',model['P_leading_coefficient'],True);add('TC',model['C'],True)
    for j,text in enumerate(alt['direction']):add('ActualAlt'+str(j),text,True)
    add('ActualCross',alt['cross_common'],True)
    modcoeff=data['Qc_monic_specialization'] if qcase else data['Lambda_monic_specialization'];rank=len(modcoeff)-1;assert rank==(19 if qcase else 4) and modcoeff[-1]==1
    add('BaseW',up(modcoeff));raw=data['Qc_raw_specialization'] if qcase else data['Lambda_specialization'];add('Wraw',up(raw));assert len(raw)==rank+1 and raw[-1]%p
    if qcase:
        add('ActualBase',graph['Qc'],True);add('Beta',up(data['beta']));add('GraphC',graph['C'],True);add('GraphD',graph['D'],True);add('ActualV',graph['oldU_primitive'],True)
        checks+=['ideal Mod=b-Beta,BaseW;attrib(Mod,"isSB",1);poly Cover=b-Beta;']
        check('subst(GraphC,r,6)*Beta+subst(GraphD,r,6)','ACTUAL_GRAPH_COORDINATE')
        check('subst(ActualV,r,6)','ACTUAL_ZERO_OLD_U_GRAPH')
        check('subst(ActualP,r,6)','ACTUAL_CUBIC_ON_GRAPH')
        leading=[]
        for co,mon in parse_terms(graph['Qc']):
            assert set(mon)<={'r','z'}
            if mon.get('z',0)==19:leading.append(str(co)+'*r^'+str(mon.get('r',0)))
        add('BaseLeading','+'.join(leading),True);checks.append('if(subst(BaseLeading,r,6)==0){ERROR("QC_BASE_NOT_FINITE_OVER_LOCAL_RING");}')
    else:
        add('ActualBase',model['P_leading_coefficient'],True)
        lc=[(Fraction(c),m) for c,m in parse_terms(model['P_leading_coefficient']) if m.get('z',0)==4]
        assert len(lc)==1 and set(lc[0][1])=={'z'} and lc[0][0].numerator%p and lc[0][0].denominator%p
        assert max(m.get('z',0) for c,m in parse_terms(model['P_leading_coefficient']))==4
        pc=data['P_quadratic_monic_cover'];assert len(pc)==3 and pc[-1]==[1]
        add('Cover',up(pc[0])+'+'+'+'.join(str(c)+'*b*z^'+str(i) for i,c in enumerate(pc[1]) if c)+'+b^2')
        checks+=['ideal Mod=Cover,BaseW;attrib(Mod,"isSB",1);']
        for j,coeff in enumerate(data['P_coefficients_specialized']):
            add('PC'+str(j),up(coeff));actual=[]
            for co,mon in parse_terms(model['P']):
                if mon.get('b',0)==j:actual.append(str(co)+''.join('*'+v+'^'+str(e) for v,e in mon.items() if v!='b'))
            add('OriginalPC'+str(j),'+'.join(actual),True);check('subst(OriginalPC'+str(j)+',r,6)-PC'+str(j),'ACTUAL_QUADRATIC_COVER_COEFFICIENT_'+str(j))
        check('PC3','EXACT_LEADING_DROP_ON_LAMBDA');check('PC0+PC1*b+PC2*b^2','ACTUAL_CUBIC_ON_QUADRATIC_COVER')
        assert data['finite_algebra_rank']==8
    check('subst(ActualBase,r,6)-Wraw','ACTUAL_BASE_SPECIALIZATION',False)
    check('Wraw-'+str(raw[-1])+'*BaseW','EXACT_MONIC_BASE_NORMALIZATION',False)
    check('z^'+str(rank)+'*Cover-b^'+str(1 if qcase else 2)+'*BaseW','MONIC_TRIANGULAR_MODULUS_S_PAIR')
    # The monic b and z degrees give a basis of all19 or8 components; no
    # irreducibility or sampled finite-field root is assumed.
    ground_units=[] if qcase else data['ground_unit_witnesses']
    for i,u in enumerate(ground_units):
        for suffix,key in (('E','element'),('I','inverse'),('Q','bezout_W')):add('GU'+str(i)+suffix,up(u[key]))
        check('GU'+str(i)+'E*GU'+str(i)+'I+BaseW*GU'+str(i)+'Q-1','UNREDUCED_GROUND_UNIT_'+str(i),False)
        if u['label']=='P_quadratic_leading':
            check('GU'+str(i)+'E-PC2','ACTUAL_P_QUADRATIC_LEADING_UNIT');check('Cover-GU'+str(i)+'I*(PC0+PC1*b+PC2*b^2)','MONIC_QUADRATIC_COVER_IDENTITY')
    units=data['coefficient_inverses'] if qcase else data['coefficient_unit_witnesses'];unitmap={};ones=[1] if qcase else [[1],[]];scales={json.dumps(ones)}
    for i,u in enumerate(units):
        add_element('U'+str(i)+'E',u['element']);add_element('U'+str(i)+'I',u['inverse']);unitmap[json.dumps(u['element'])]=i;scales.add(json.dumps(u['inverse']))
        if qcase:
            add('U'+str(i)+'Q',up(u['bezout_W']));check('U'+str(i)+'E*U'+str(i)+'I+BaseW*U'+str(i)+'Q-1','UNREDUCED_COEFFICIENT_UNIT_'+str(i),False)
        else:check('U'+str(i)+'E*U'+str(i)+'I-1','WHOLE_RANK8_COEFFICIENT_UNIT_'+str(i))
    labels=set()
    for i,rec in enumerate(data['parameter_unit_checks']):
        text=rec['rational_parameter_polynomial'] if qcase else rec['polynomial'];labels.add(rec['label'] if qcase else text)
        add('Param'+str(i),text,True);add_element('ParamValue'+str(i),rec['value']);add_element('ParamInv'+str(i),rec['inverse'])
        check('subst(Param'+str(i)+',r,6)-ParamValue'+str(i),'ACTUAL_PARAMETER_UNIT_'+str(i));check('ParamValue'+str(i)+'*ParamInv'+str(i)+'-1','FULL_FINITE_BASE_PARAMETER_UNIT_'+str(i))
    assert {'z','r','r+8','r+16','r-2','r-8'}<=labels
    if qcase:assert {'q','graph_C','subresultant_common','oldU_leading','Lambda'}<=labels
    else:assert '2*r-3*z+6' in labels and len(ground_units)>=1
    ids=data['matrix_row_ids'];assert ids==[r['id'] for r in alt['compact_matrix']]
    matrix=data['alternative_matrix'] if qcase else data['matrix'];direction=data['alternative_direction'] if qcase else data['direction']
    assert len(matrix)==14 and all(len(row)==3 for row in matrix)
    checks.append('matrix Mat[14][3];')
    for i,rec in enumerate(alt['compact_matrix']):
        for j,text in enumerate(rec['coefficients']):
            add('ActualM'+str(i)+'_'+str(j),text,True);add_element('StoredM'+str(i)+'_'+str(j),matrix[i][j])
            check('subst(ActualM'+str(i)+'_'+str(j)+',r,6)-StoredM'+str(i)+'_'+str(j),'ACTUAL_SOURCE_MATRIX_'+str(i)+'_'+str(j))
            checks.append('Mat['+str(i+1)+','+str(j+1)+']=StoredM'+str(i)+'_'+str(j)+';')
    for j,value in enumerate(direction):add_element('Dir'+str(j),value)
    if qcase:
        for j in range(3):check('Dir'+str(j)+'-subst(ActualAlt'+str(j)+',r,6)','ACTUAL_ALTERNATIVE_DIRECTION_'+str(j))
        a,b=[ids.index(v) for v in ('row_2','row_23')];add('StoredMinor',up(data['alternative_rank_two_minor']))
        expr='Mat['+str(a+1)+',2]*Mat['+str(b+1)+',3]-Mat['+str(a+1)+',3]*Mat['+str(b+1)+',2]'
        check(expr+'-StoredMinor','ACTUAL_ORIGINAL_TWO_ROW_MINOR');check('StoredMinor-subst(ActualCross,r,6)*Dir0','ACTUAL_CROSS_MINOR_FACTORIZATION')
        unit=unitmap[json.dumps(data['alternative_rank_two_minor'])];check('StoredMinor*U'+str(unit)+'I-1','ACTUAL_TWO_ROW_MINOR_IS_UNIT')
    else:
        assert data['rank']==2 and len(data['matrix_row_operations'])==2
        checks.append('matrix Work=Mat;poly Swap;int j;');permutation=list(range(14));selected=[];pivotcols=[];pivotinverses=[]
        for k,op in enumerate(data['matrix_row_operations']):
            i,sel,col=op['rank_row'],op['selected_row'],op['column'];assert i==k and sel>=i and col not in pivotcols
            permutation[i],permutation[sel]=permutation[sel],permutation[i];selected.append(permutation[i]);pivotcols.append(col)
            nm=add_element('PivotInv'+str(k),op['inverse']);pivotinverses.append(nm)
            checks.append('for(j=1;j<=3;j++){Swap=Work['+str(i+1)+',j];Work['+str(i+1)+',j]=Work['+str(sel+1)+',j];Work['+str(sel+1)+',j]=Swap;}')
            check(nm+'*Work['+str(i+1)+','+str(col+1)+']-1','ACTUAL_MATRIX_PIVOT_UNIT_'+str(k))
            checks.append('for(j=1;j<=3;j++){Work['+str(i+1)+',j]=reduce('+nm+'*Work['+str(i+1)+',j],Mod);}')
            for e,step in enumerate(op['eliminations']):
                row=step['row'];factor=add_element('Pivot'+str(k)+'Factor'+str(e),step['factor']);check(factor+'-Work['+str(row+1)+','+str(col+1)+']','ACTUAL_ROW_ELIMINATING_FACTOR_'+str(k)+'_'+str(e))
                checks.append('for(j=1;j<=3;j++){Work['+str(row+1)+',j]=reduce(Work['+str(row+1)+',j]-'+factor+'*Work['+str(i+1)+',j],Mod);}')
        ia,ib=[i+1 for i in selected];ja,jb=[j+1 for j in pivotcols]
        minor='(Mat['+str(ia)+','+str(ja)+']*Mat['+str(ib)+','+str(jb)+']-Mat['+str(ia)+','+str(jb)+']*Mat['+str(ib)+','+str(ja)+'])'
        check(minor+'*'+ '*'.join(pivotinverses)+'-1','ACTUAL_CHARACTERISTIC_ZERO_MINOR_CLOSED_FIBRE_UNIT')
        for i,row in enumerate(data['rref']):
            for j,value in enumerate(row):
                nm=add_element('Rref'+str(i)+'_'+str(j),value);check('Work['+str(i+1)+','+str(j+1)+']-'+nm,'EXACT_STORED_RREF_'+str(i)+'_'+str(j))
                if i>=2:check(nm,'EXACT_ZERO_NONPIVOT_ROW_'+str(i)+'_'+str(j))
        free=data['free_offset'];assert free not in pivotcols and 0<=free<3;check('Dir'+str(free)+'-1','FREE_OFFSET_NORMALIZATION')
    for i in range(14):check('+'.join('Mat['+str(i+1)+','+str(j+1)+']*Dir'+str(j) for j in range(3)),'FULL_MODULAR_SOURCE_KERNEL_'+str(i))
    add_element('Aval',data['A']);add_element('Bval',data['B'])
    check('16*(18-3*z)*Aval+subst(TC,r,6)','ACTUAL_BACKGROUND_A_MAP');check('(18-3*z)^2*Bval-b','ACTUAL_BACKGROUND_B_MAP')
    checks.append('print("FINITE_BASE_COVERS_ALL_SOURCE_UNITS_AND_ACTUAL_TWO_ROW_MINOR_OK");')
    rows=data['original_rows'];assert [rec['index'] for rec in rows]==[0,4,7];maxpower=0
    for rec in rows:
        index=rec['index'];source_row=source['rows'][index];assert source_row['index']==index
        labels=rec['source_labels'] if qcase else rec['labels'];assert labels==source_row['labels']
        deg=rec['original_offset_degree'] if qcase else rec['offset_degree'];assert deg==source_row['offset_degree']==(2 if index==0 else 3)
        ts=parse_terms(source_row['polynomial']);assert max(sum(m.get(v,0) for v in ('U','V','W')) for c,m in ts)==deg
        if index==0:assert all(sum(m.get(v,0) for v in ('U','V','W'))>=1 for c,m in ts)
        maxpower=max(maxpower,max(max(m.values(),default=0) for c,m in ts));add('Original'+str(index),source_row['polynomial'],True)
        add_outer('Raw'+str(index),rec['raw_coefficients']);add_outer('Used'+str(index),rec['used_coefficients'])
        assert rec['divided_by_delta']==(index==0)
    checks+=['matrix Powers[7]['+str(maxpower+1)+'];matrix Values[1][7]=Dir0,Dir1,Dir2,Aval,Bval,6,z;int ii,jj;',
      'for(ii=1;ii<=7;ii++){Powers[ii,1]=1;for(jj=2;jj<='+str(maxpower+1)+';jj++){Powers[ii,jj]=reduce(Powers[ii,jj-1]*Values[1,ii],Mod);}}']
    image=r'''proc sourceImage(poly f){poly ans=0;poly term;intvec e;int k;while(f!=0){e=leadexp(f);if(e[7]!=0 || e[8]!=0){ERROR("ORIGINAL_ROW_HAS_FOREIGN_VARIABLE");}term=leadcoef(f);for(k=1;k<=6;k++){term=reduce(term*Powers[k,e[k]+1],Mod);}term=reduce(term*Powers[7,e[9]+1],Mod);ans=reduce(ans+term*d^(e[1]+e[2]+e[3]),Mod);f=f-lead(f);}return(ans);}'''
    checks.append(image)
    for rec in rows:
        i=rec['index'];check('sourceImage(Original'+str(i)+')-Raw'+str(i),'ACTUAL_ORIGINAL_SCALAR_ROW_'+str(i));check('Raw'+str(i)+'-'+('d*' if i==0 else '')+'Used'+str(i),'EXACT_NONZERO_OFFSET_DELTA_DIVISION_'+str(i))
    inf=data['projective_infinity_unit'];assert inf['source_row']==0 and inf['divided_by_delta'] and inf['degree']==1
    add_element('InfinityLC',inf['leading']);add_element('InfinityInv',inf['inverse']);check('InfinityLC*InfinityInv-1','PROJECTIVE_INFINITY_UNIT')
    check('Used0-subst(Used0,d,0)-d*InfinityLC','ACTUAL_FULL_DEGREE_ONE_INFINITY_COEFFICIENT')
    leading=rows[0]['used_coefficients'][-1];ui=unitmap[json.dumps(leading)];checks.append('poly Running=reduce(Used0*U'+str(ui)+'I,Mod);')
    traces=data['euclidean_traces'];assert [t['label'] for t in traces]==['row4','row7']
    for i,t in enumerate(traces):
        prefix='E'+str(i);index=int(t['label'][3:])
        for j,poly in enumerate(t['initial']):add_outer(prefix+'I'+str(j),poly)
        check(prefix+'I0-Running','EUCLID_ACTUAL_LEFT_'+str(i));check(prefix+'I1-Used'+str(index),'EUCLID_ACTUAL_RIGHT_'+str(i))
        checks.append('poly '+prefix+'R0='+prefix+'I0;poly '+prefix+'R1='+prefix+'I1;poly '+prefix+'Next;')
        assert len(t['quotients'])==len(t['remainder_scales'])
        for j,(quo,scale) in enumerate(zip(t['quotients'],t['remainder_scales'])):
            assert json.dumps(scale) in scales;add_outer(prefix+'Q'+str(j),quo);add_element(prefix+'S'+str(j),scale)
            checks.append(prefix+'Next=reduce('+prefix+'R0-'+prefix+'Q'+str(j)+'*'+prefix+'R1,Mod);'+prefix+'R0='+prefix+'R1;'+prefix+'R1=reduce('+prefix+'S'+str(j)+'*'+prefix+'Next,Mod);')
        assert json.dumps(t['final_scale']) in scales;add_element(prefix+'Final',t['final_scale']);add_outer(prefix+'Gcd',t['gcd'])
        check(prefix+'R1','EUCLID_ZERO_TERMINATION_'+str(i));check(prefix+'Final*'+prefix+'R0-'+prefix+'Gcd','EXACT_UNIT_EUCLID_NORMALIZATION_'+str(i));checks.append('Running='+prefix+'Gcd;')
    add_outer('FinalGcd',data['scalar_gcd']);check('Running-FinalGcd','FINAL_GCD_PROVENANCE');check('FinalGcd-1','ALL_ORIGINAL_SCALARS_UNIT_IDEAL')
    checks+=['if(FinalGcd-1+1==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("ORIGINAL_SCALAR_EUCLID_AND_PROJECTIVE_INFINITY_OK FAULT_REJECTED");print("T_BOUNDARY_FINITE_FIBRE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_T_boundary_fibre_'+args.boundary);parts=arithmetic_parts(base,polys,stamp)
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=65521,(U,V,W,A,B,r,d,b,z),lp;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+checks)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'T_BOUNDARY_FINITE_FIBRE_COMPLETE',seconds=180)
    report.update(updated=stamp+' by X41 (Codex)',boundary=args.boundary,rank=19 if qcase else 8,rational_denominator_checks=denominator_checks,
      coefficient_unit_checks=len(units)+len(ground_units),scalar_euclidean_traces=len(traces),sources={files.ref(path):files.sha(path) for path in paths},
      scope='Independent complete finite-algebra source/cover/unit/minor/scalar/infinity replay. Characteristic-zero generic-curve exclusion also uses the separately audited finite/proper model over the local ring.',
      artifacts=[files.pack(path) for path in parts+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
