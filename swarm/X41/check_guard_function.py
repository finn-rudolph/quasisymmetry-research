# Last updated 2026-11-22 21:06 by X41 (Codex), independent assistant
"""Independent Fp(z) finite-cover/Euclid/kernel/projective audit; no GB."""
import argparse,ast,json,gzip,re,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def outer(values,var):return '+'.join('('+s.replace('**','^')+')*'+var+'^'+str(i) for i,s in enumerate(values) if s!='0') or '0'
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=('g_m16','g_m8','g_2','g_8'),required=True);args=ap.parse_args();line=args.line;p=65521
    loaded=[read(n) for n in ('guard_function_'+line+'_p65521','guard_function_cover_'+line,'guard_rank_elim_'+line,'guard_offsets_'+line,'guard_module_'+line+'_d3_rank'+('_subset' if line=='g_2' else ''))]
    d,cover,el,src,rank=[v[0] for v in loaded];paths=[v[1] for v in loaded]
    assert d['status']=='GENERIC EMPTY: original scalar equations have unit gcd' and d['prime']==cover['prime']==p
    n=len(src['normal_names']);assert d['rank']==n-1 and d['B_rank']==cover['finite_cover_rank']==3
    assert len(d['row_operations'])==n-1
    assert [op['rank_row'] for op in d['row_operations']]==list(range(n-1))
    pivot_columns=[op['column'] for op in d['row_operations']]
    assert len(set(pivot_columns))==n-1 and all(0<=j<n for j in pivot_columns)
    assert d['free_offset'] not in pivot_columns and 0<=d['free_offset']<n and len(d['direction'])==n
    assert len(d['matrix'])==len(d['rref'])==len(rank['linear_rows']) and all(len(row)==n for row in d['matrix']+d['rref'])
    denominator_checks=0
    def audit(text):
        nonlocal denominator_checks
        for co,mon in parse_terms(text):assert Fraction(co).denominator%p;denominator_checks+=1
    def literal(text):
        assert set(re.findall(r'[A-Za-z_][A-Za-z_0-9]*',text))<={'A','B','z','d','e0','e1','e2','e3'}
        def emit(node):
            if isinstance(node,ast.Constant):assert isinstance(node.value,int);return 'number('+str(node.value)+')'
            if isinstance(node,ast.Name):return node.id
            if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):return '(-'+emit(node.operand)+')'
            assert isinstance(node,ast.BinOp)
            if isinstance(node.op,(ast.Add,ast.Sub)):
                terms=[]
                def flatten(part,sign):
                    if isinstance(part,ast.BinOp) and isinstance(part.op,(ast.Add,ast.Sub)):
                        flatten(part.left,sign);flatten(part.right,sign if isinstance(part.op,ast.Add) else -sign)
                    else:terms.append((sign,emit(part)))
                flatten(node,1)
                return '('+''.join(('+' if sign>0 and i else '-' if sign<0 else '')+value for i,(sign,value) in enumerate(terms))+')'
            if isinstance(node.op,ast.Pow):
                exponent=ast.literal_eval(node.right);assert isinstance(exponent,int) and exponent>=0
                return '('+emit(node.left)+'^int('+str(exponent)+'))'
            operator={ast.Add:'+',ast.Sub:'-',ast.Mult:'*',ast.Div:'/'}[type(node.op)]
            return '('+emit(node.left)+operator+emit(node.right)+')'
        return emit(ast.parse(text.replace('^','**').strip(),mode='eval').body)
    decl=[];checks=[]
    def add(name,text,original=False):
        text=text.replace('+-','-')
        if original:audit(text)
        decl.append('poly '+name+'='+literal(text)+';');return name
    def check(expr,label,mod='ModB'):checks.append('if('+('reduce('+expr+','+mod+')' if mod else '('+expr+')')+'!=0){ERROR("'+label+'");}')
    add('Aroot',d['A0']);add('Bmod',d['B_modulus']);add('Support',d['reduced_A_support'],True)
    checks += ['ideal ModA=A-Aroot;attrib(ModA,"isSB",1);ideal ModB=A-Aroot,Bmod;attrib(ModB,"isSB",1);']
    check('Support','ACTUAL_A_SUPPORT','ModA')
    invmap={};unitvalues={'A':{'1'},'B':{'1'}}
    for i,rec in enumerate(d['unit_inverses']):
        phase=rec['extension_phase'];assert phase in ('A','B');invmap[phase,rec['element']]=i;unitvalues[phase].add(rec['inverse'])
        add('U'+str(i),rec['element']);add('UI'+str(i),rec['inverse']);check('U'+str(i)+'*UI'+str(i)+'-1','COEFFICIENT_UNIT_'+str(i),'Mod'+phase)
    for i,rec in enumerate(el['necessary_polynomials']):
        add('Necessary'+str(i),rec['polynomial'],True);add('BPoly'+str(i),outer(d['B_polynomials'][i],'B'))
        check('Necessary'+str(i)+'-BPoly'+str(i),'ACTUAL_B_POLYNOMIAL_'+str(i),'ModA')
    traces=d['euclidean_traces']
    for i,t in enumerate(traces):
        var='B' if t['extension_phase']=='A' else 'd'
        for j,pp in enumerate(t['initial']):add('T'+str(i)+'I'+str(j),outer(pp,var))
        for j,pp in enumerate(t['quotients']):add('T'+str(i)+'Q'+str(j),outer(pp,var))
        add('T'+str(i)+'Gcd',outer(t['gcd'],var));add('T'+str(i)+'Final',t['final_scale']);assert t['final_scale'] in unitvalues[t['extension_phase']]
    def trace(i,left,right):
        t=traces[i];prefix='T'+str(i);mod='Mod'+t['extension_phase'];check(prefix+'I0-('+left+')','TRACE_INPUT0_'+str(i),mod);check(prefix+'I1-('+right+')','TRACE_INPUT1_'+str(i),mod)
        checks.append('poly '+prefix+'R0='+prefix+'I0;poly '+prefix+'R1='+prefix+'I1;poly '+prefix+'Next;')
        assert len(t['quotients'])==len(t['remainder_scales'])
        for j,scale in enumerate(t['remainder_scales']):
            assert scale in unitvalues[t['extension_phase']];name=add(prefix+'S'+str(j),scale)
            checks.append(prefix+'Next=reduce('+prefix+'R0-'+prefix+'Q'+str(j)+'*'+prefix+'R1,'+mod+');'+prefix+'R0='+prefix+'R1;'+prefix+'R1=reduce('+name+'*'+prefix+'Next,'+mod+');')
        check(prefix+'R1','TRACE_ZERO_REMAINDER_'+str(i),mod);check(prefix+'Final*'+prefix+'R0-'+prefix+'Gcd','TRACE_FINAL_GCD_'+str(i),mod)
    first=next(i for i,pp in enumerate(d['B_polynomials']) if pp);ui=invmap['A',d['B_polynomials'][first][-1]]
    checks.append('poly RunningB=reduce(BPoly'+str(first)+'*UI'+str(ui)+',ModA);')
    for i,t in enumerate(traces):
        if t['extension_phase']!='A':continue
        index=int(t['label'][1:]);trace(i,'RunningB','BPoly'+str(index));checks.append('RunningB=T'+str(i)+'Gcd;')
    add('BGcd',outer(d['B_gcd'],'B'));check('RunningB-BGcd','FINAL_B_GCD','ModA');check('BGcd-Bmod','B_MODULUS_PROVENANCE','ModA')
    coverindex=cover['B_cover_source_index'];add('CoverLC',d['B_polynomials'][coverindex][-1]);check('BPoly'+str(coverindex)+'-CoverLC*Bmod','FULL_DEGREE_COVER_EQUALITY','ModA')
    assert len(d['B_gcd'])==4 and d['B_gcd'][-1]=='1'
    add('DvrD',cover['A_leading_unit'],True);add('RawCover',cover['B_cover_polynomial'],True);add('RawLC',cover['B_leading_unit'],True)
    checks += ['if(DvrD==0 || RawLC==0){ERROR("FINITE_COVER_LEADING_UNIT_FAILED");}']
    check('RawCover-RawLC*Bmod','REDUCED_FINITE_COVER','ModA')
    checks += ['print("FINITE_A_B_COVER_AND_ALL_COEFFICIENT_UNITS_AND_B_EUCLID_OK");',
      'matrix OriginalMatrix['+str(len(rank['linear_rows']))+']['+str(n)+'];']
    for i,row in enumerate(rank['linear_rows']):
        for j,text in enumerate(row['coefficients']):
            add('MC'+str(i)+'_'+str(j),text,True);add('StoredM'+str(i)+'_'+str(j),d['matrix'][i][j]);check('MC'+str(i)+'_'+str(j)+'-StoredM'+str(i)+'_'+str(j),'ACTUAL_MATRIX_'+str(i)+'_'+str(j))
            checks.append('OriginalMatrix['+str(i+1)+','+str(j+1)+']=reduce(MC'+str(i)+'_'+str(j)+',ModB);')
    checks += ['matrix Work=OriginalMatrix;poly Swap;int j;']
    for i,op in enumerate(d['row_operations']):
        a,b,col=op['rank_row']+1,op['pivot_row']+1,op['column']+1;scale=add('RowScale'+str(i),op['scale'])
        assert a<=b<=len(rank['linear_rows'])
        checks += ['for(j=1;j<='+str(n)+';j++){Swap=Work['+str(a)+',j];Work['+str(a)+',j]=Work['+str(b)+',j];Work['+str(b)+',j]=Swap;}']
        for previous in pivot_columns[:i]:check('Work['+str(a)+','+str(previous+1)+']','PREVIOUS_PIVOT_COLUMN_ZERO_'+str(i)+'_'+str(previous))
        check(scale+'*Work['+str(a)+','+str(col)+']-1','MATRIX_PIVOT_UNIT_'+str(i))
        checks.append('for(j=1;j<='+str(n)+';j++){Work['+str(a)+',j]=reduce('+scale+'*Work['+str(a)+',j],ModB);}')
        for k,entry in enumerate(op['eliminations']):
            rownum=entry['row']+1;factor=add('RowFactor'+str(i)+'_'+str(k),entry['factor']);check(factor+'-Work['+str(rownum)+','+str(col)+']','MATRIX_ELIMINATING_COEFFICIENT_'+str(i)+'_'+str(k))
            assert 1<=rownum<=len(rank['linear_rows']) and rownum!=a
            checks.append('for(j=1;j<='+str(n)+';j++){Work['+str(rownum)+',j]=reduce(Work['+str(rownum)+',j]-'+factor+'*Work['+str(a)+',j],ModB);}')
    for i,row in enumerate(d['rref']):
        for j,text in enumerate(row):
            name=add('Rref'+str(i)+'_'+str(j),text);check('Work['+str(i+1)+','+str(j+1)+']-'+name,'FINAL_RREF_'+str(i)+'_'+str(j))
            if i>=n-1:check(name,'ZERO_NONPIVOT_ROW_'+str(i)+'_'+str(j))
    for i,text in enumerate(d['direction']):add('Dir'+str(i),text)
    check('Dir'+str(d['free_offset'])+'-1','FREE_OFFSET_NORMALIZATION')
    for i in range(len(rank['linear_rows'])):check('+'.join('OriginalMatrix['+str(i+1)+','+str(j+1)+']*Dir'+str(j) for j in range(n)),'ALL_KERNEL_ROWS_'+str(i))
    checks.append('print("ACTUAL_MATRIX_UNIT_PIVOTS_AND_KERNEL_LINE_OK");')
    for rec in d['original_rows']:
        index=rec['index'];rr=src['rows'][index];assert rr['index']==index;terms=parse_terms(rr['polynomial']);audit(rr['polynomial']);degree=max(sum(mon.get('e'+str(i),0) for i in range(n)) for co,mon in terms)
        assert degree==rec['original_offset_degree'];groups={}
        for co,mon in terms:
            ex=tuple(mon.pop('e'+str(i),0) for i in range(n));assert set(mon)<={'A','B','z'};groups.setdefault(ex,[]).append(str(co)+''.join('*'+v+'^'+str(e) for v,e in mon.items()))
        add('StoredO'+str(index),outer(rec['polynomial'],'d'));checks.append('poly Original'+str(index)+'=0;poly OTerm'+str(index)+';')
        for k,(ex,values) in enumerate(groups.items()):
            cf=add('OC'+str(index)+'_'+str(k),'+'.join(values),True);checks.append('OTerm'+str(index)+'=reduce('+cf+',ModB);')
            for j,e in enumerate(ex):
                for _ in range(e):checks.append('OTerm'+str(index)+'=reduce(OTerm'+str(index)+'*Dir'+str(j)+',ModB);')
            checks.append('Original'+str(index)+'=reduce(Original'+str(index)+'+OTerm'+str(index)+'*d^'+str(sum(ex))+',ModB);')
        check('Original'+str(index)+'-StoredO'+str(index),'ACTUAL_ORIGINAL_SCALAR_'+str(index))
    first=next(rr for rr in d['original_rows'] if rr['polynomial']);index=first['index'];ui=invmap['B',first['polynomial'][-1]]
    checks.append('poly RunningD=reduce(Original'+str(index)+'*UI'+str(ui)+',ModB);')
    for i,t in enumerate(traces):
        if t['extension_phase']!='B':continue
        index=int(t['label'][5:]);trace(i,'RunningD','Original'+str(index));checks.append('RunningD=T'+str(i)+'Gcd;')
    add('DeltaGcd',outer(d['delta_gcd'],'d'));check('RunningD-DeltaGcd','FINAL_SCALAR_GCD');check('DeltaGcd-1','SCALAR_UNIT_IDEAL')
    inf=cover['infinity_unit'];source=src['rows'][inf['source_index']];used=next(rr for rr in d['original_rows'] if rr['index']==inf['source_index'])
    degree=max(sum(mon.get('e'+str(i),0) for i in range(n)) for co,mon in parse_terms(source['polynomial']));assert degree==inf['degree']==len(used['polynomial'])-1 and degree>0
    assert inf['leading_coefficient']==used['polynomial'][-1];add('InfinityLC',inf['leading_coefficient']);add('InfinityInv',inf['inverse']);check('InfinityLC*InfinityInv-1','FULL_DEGREE_PROJECTIVE_INFINITY_UNIT')
    checks += ['if(reduce(DeltaGcd-1+1,ModB)==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("ORIGINAL_SCALAR_UNIT_GCD_AND_PROJECTIVE_INFINITY_OK FAULT_REJECTED");print("GENERIC_GUARD_FUNCTION_CERTIFICATE_COMPLETE");quit;']
    # The finite model identity is also checked over Q(z), before modular replay.
    qnames={'QSupport':cover['A_support'],'QD':cover['A_leading_unit'],'QC':cover['A_constant'],'QBase':el['necessary_polynomials'][coverindex]['polynomial'],'QRaw':cover['B_cover_polynomial'],'QLC':cover['B_leading_unit']}
    for text in qnames.values():audit(text)
    rawterms=parse_terms(cover['B_cover_polynomial']);bdeg=max(mon.get('B',0) for co,mon in rawterms);assert bdeg==3
    lc='+'.join(str(co)+''.join('*'+v+'^'+str(e) for v,e in mon.items() if v!='B') for co,mon in rawterms if mon.get('B',0)==bdeg)
    qlines=['ring Q=(0,z),(A,B),lp;']+['poly '+name+'='+literal(text)+';' for name,text in qnames.items()]
    qlines += ['if(QSupport-QD*A-QC!=0){ERROR("CHAR_ZERO_A_SUPPORT_FAILED");}',
      'if(QRaw-QD^'+str(cover['B_cover_A_clearing_power'])+'*subst(QBase,A,-QC/QD)!=0){ERROR("CHAR_ZERO_FINITE_COVER_IDENTITY_FAILED");}',
      'if(QLC-('+literal(lc)+')!=0){ERROR("CHAR_ZERO_B_LEADING_FAILED");}',
      'print("CHARACTERISTIC_ZERO_FINITE_COVER_IDENTITY_OK");']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_guard_function_'+line);chunks=[];current=[];size=0
    for line_text in decl:
        assert len(line_text)<100000
        if size+len(line_text)>1700000:
            path=Path(str(base)+'.input'+str(len(chunks)).zfill(3)+'.sing');path.write_text('// Last updated '+stamp+' by X41 (Codex)\n'+'\n'.join(current)+'\n');chunks.append(path);current=[];size=0
        current.append(line_text);size+=len(line_text)+1
    if current:
        path=Path(str(base)+'.input'+str(len(chunks)).zfill(3)+'.sing');path.write_text('// Last updated '+stamp+' by X41 (Codex)\n'+'\n'.join(current)+'\n');chunks.append(path)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;']+qlines+['ring R=(65521,z),(e0,e1,e2,e3,A,B,d),lp;']+['execute(read("'+files.ref(path)+'"));' for path in chunks]+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');assert script.stat().st_size<1800000;log=Path(str(base)+'.solver.txt');report=run(script,log,'GENERIC_GUARD_FUNCTION_CERTIFICATE_COMPLETE',seconds=480)
    report.update(updated=stamp+' by X41 (Codex)',line=line,prime=p,coefficient_unit_witnesses=len(d['unit_inverses']),euclidean_traces=len(traces),rational_denominator_checks=denominator_checks,finite_cover_rank=3,
      sources={files.ref(path):files.sha(path) for path in paths},scope='Independent Q(z) finite-cover identity and complete Fp(z) coefficient/Euclid/matrix/source/projective replay. With the audited properness proof this excludes geometric generic-z nonzero-offset solutions; zero-offset proof and earlier source trace are separate checked dependencies.',
      artifacts=[files.pack(path) for path in chunks+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
