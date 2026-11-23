# Last updated 2026-11-22 21:41 by X41 (Codex), independent assistant
"""Independent Fraction Taylor transforms and Singular q-adic norm replay.
No GB, no parameter-field inversion, no full bivariate determinant expansion.
"""
import gzip,hashlib,json,math,resource,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent

def transform(text,precision):
    """Exact substitution z=(2r+6-t)/3, discarded terms divisible by t^N."""
    output={};cache={}
    for co,mon in parse_terms(text):
        assert set(mon)<={'b','r','z'};j=mon.get('z',0);k=mon.get('b',0);i=mon.get('r',0)
        if j not in cache:
            cache[j]=[(ell,m,Fraction((-1)**ell*math.comb(j,ell)*math.comb(j-ell,m)*2**m*6**(j-ell-m),3**j))
                       for ell in range(min(j+1,precision)) for m in range(j-ell+1)]
        for ell,m,c in cache[j]:
            e=(k,i+m,ell);output[e]=output.get(e,Fraction(0))+co*c
    return {e:c for e,c in output.items() if c}

def string(poly):
    return '+'.join(str(c)+''.join('*'+v+'^'+str(k) for v,k in zip(('b','r','t'),e) if k)
                    for e,c in sorted(poly.items()) if c).replace('+-','-') or '0'

def main():
    mp=HERE/'runs/scaled_offset_T_qvaluation.manifest.json';meta=json.loads(mp.read_text());pieces=[];paths=[mp]
    for rec in meta['parts']:
        path=mp.parent/rec['name'];raw=path.read_bytes();assert hashlib.sha256(raw).hexdigest()==rec['sha256'];pieces.append(raw);paths.append(path)
    raw=b''.join(pieces);assert hashlib.sha256(raw).hexdigest()==meta['assembled_sha256'];data=json.loads(gzip.decompress(raw));del raw,pieces
    model,modelp=read('scaled_offset_T_compact');row0,row0p=read('scaled_offset_T_compact_row0');paths += [modelp,row0p]
    for name,digest in data['source_sha256'].items():assert files.sha(HERE/'runs'/name)==digest
    reports=[]
    for rec in data['records']:
        row=rec['row'];source,sourcep=read('scaled_offset_T_compact_row'+str(row));paths.append(sourcep)
        N=rec['q_truncation'];rawpower=rec['raw_scalar_q_power'];assert (row,N,rawpower) in ((4,3,5),(7,4,4))
        polys=[];decl=[];checks=[]
        def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
        def check(expr,label):checks.append('if(reduce('+expr+',ModT)!=0){ERROR("'+label+'");}')
        def unitpart(text,power,name):
            transformed=transform(text,N+power)
            assert all(e[2]>=power for e in transformed),'claimed source q valuation failed'
            out={(e[0],e[1],e[2]-power):co for e,co in transformed.items() if e[2]<N+power}
            return add(name,string(out))
        add('Pactual',string(transform(model['P'],N)));add('LcActual',string(transform(model['P_leading_coefficient'],N)))
        for name,key in [('P','P_truncated'),('Lc','P_lc_truncated'),('StoredS','S_normalized_truncated'),('StoredR','S_remainder')]:add(name,rec[key])
        check('P-Pactual','EXACT_SOURCE_CUBIC_TAYLOR');check('Lc-LcActual','EXACT_SOURCE_LEADING_TAYLOR')
        checks.append('if(subst(Lc,t,0)==0){ERROR("LEADING_COEFFICIENT_NOT_T_UNIT_OVER_QR");}')
        unitpart(row0['delta_coefficients'][1],rec['L_q_power'],'Lunit')
        unitpart(row0['delta_coefficients'][2],rec['Q_q_power'],'Qunit')
        checks+=['poly S=0;poly Term;poly LPower;poly QPower;int j;']
        assert len(rec['scalar_terms'])==len(source['delta_coefficients'])==4
        for j,item in enumerate(rec['scalar_terms']):
            assert item['delta_power']==j
            power=item['g_q_power']+j*rec['L_q_power']+(3-j)*rec['Q_q_power']-rawpower
            assert power==item['remaining_q_power'] and power>=0
            unitpart(source['delta_coefficients'][j],item['g_q_power'],'Gunit'+str(j))
            checks+=['Term=Gunit'+str(j)+';']
            for _ in range(j):checks.append('Term=reduce(-Term*Lunit,ModT);')
            for _ in range(3-j):checks.append('Term=reduce(Term*Qunit,ModT);')
            checks.append('S=reduce(S+t^'+str(power)+'*Term,ModT);')
        check('S-StoredS','EXACT_NORMALIZED_RAW_SCALAR_TAYLOR')
        checks+=['print("SOURCE_Q_DIVISIBILITIES_AND_TAYLOR_IDENTITIES_OK '+str(row)+'");list reduction=reduceB(S);',
          'if(reduction[1]!='+str(rec['S_pseudo_steps'])+'){ERROR("SCALAR_PSEUDO_STEP_COUNT_FAILED");}',
          'poly Rem=reduction[2];']
        check('Rem-StoredR','EXACT_SCALAR_PSEUDO_REMAINDER')
        checks+=['matrix Actual[3][3];poly Column;int power;']
        common=rec['multiplication_matrix_common_lc_power']
        for col in range(3):
            checks+=['reduction=reduceB(Rem*b^'+str(col)+');power=reduction[1];Column=reduction[2];',
              'if(power>'+str(common)+'){ERROR("MATRIX_COMMON_MULTIPLIER_TOO_SMALL");}',
              'for(j=power;j<'+str(common)+';j++){Column=reduce(Column*Lc,ModT);}']
            expression=[]
            for i,text in enumerate(rec['matrix_by_columns'][col]):
                nm=add('M'+str(i)+'_'+str(col),text);expression.append(nm+'*b^'+str(i));checks.append('Actual['+str(i+1)+','+str(col+1)+']='+nm+';')
            check('Column-('+ '+'.join(expression)+')','ACTUAL_MULTIPLICATION_COLUMN_'+str(col))
        checks+=['poly Determinant=0;poly Prod;']
        for perm,sign in [((0,1,2),1),((1,2,0),1),((2,0,1),1),((0,2,1),-1),((1,0,2),-1),((2,1,0),-1)]:
            checks.append('Prod=reduce(Actual[1,'+str(perm[0]+1)+']*Actual[2,'+str(perm[1]+1)+'],ModT);Prod=reduce(Prod*Actual[3,'+str(perm[2]+1)+'],ModT);Determinant=reduce(Determinant'+('+' if sign>0 else '-')+'Prod,ModT);')
        check('Determinant','EXACT_TRUNCATED_NORM_DETERMINANT')
        assert rec['raw_norm_q_divisibility']==3*rawpower+N
        checks+=['if(Determinant+1==0){ERROR("FAULT_INJECTION_MISSED");}',
          'print("EXACT_Q_NORM_VALUATION '+str(rec['raw_norm_q_divisibility'])+' OK");print("T_QVALUATION_CERTIFICATE_COMPLETE");quit;']
        proc=r'''proc reduceB(poly f){int count,k;poly work,top;f=reduce(f,ModT);while(f!=0 && leadexp(f)[1]>=3){k=leadexp(f)[1];work=f;top=0;while(work!=0 && leadexp(work)[1]==k){top=top+lead(work)/b^k;work=work-lead(work);}f=reduce(Lc*f-top*b^(k-3)*P,ModT);count++;}return(list(count,f));}'''
        stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_T_qvaluation_row'+str(row));parts=arithmetic_parts(base,polys,stamp)
        script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(b,r,t),lp;ideal I;ideal ModT=t^'+str(N)+';attrib(ModT,"isSB",1);']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+[proc]+checks)+'\n')
        assert script.stat().st_size<1800000
        print('PREPARED_ROW',row,'PYTHON_PEAK_RSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000
        log=Path(str(base)+'.solver.txt');report=run(script,log,'T_QVALUATION_CERTIFICATE_COMPLETE',seconds=300)
        report.update(updated=stamp+' by X41 (Codex)',row=row,q_divisibility=rec['raw_norm_q_divisibility'],truncation=N,
          sources={files.ref(path):files.sha(path) for path in paths},scope='Independent Fraction Taylor source transform and exact Singular truncated pseudo-reduction/multiplication determinant prove the global q-adic scalar-resultant divisibility.',
          artifacts=[files.pack(path) for path in parts+[script,log]])
        Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');reports.append(report)
        print('ROW',row,'PASSED',report['passed'],'SECONDS',report['seconds'],'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
        if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
