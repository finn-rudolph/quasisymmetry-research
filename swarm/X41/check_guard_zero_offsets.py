# Last updated 2026-11-22 21:04 by X41 (Codex), independent assistant
"""Independent original zero-offset equations and necessary resultants; no GB."""
import json,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    polys=[];decl=[];checks=[];paths=[];records=[]
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];')
    def check(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    for i,line in enumerate(('g_m16','g_m8','g_2','g_8')):
        data,dp=read('guard_zero_offsets_'+line);source,sp=read('guard_offsets_'+line);paths += [dp,sp];prefix='L'+str(i)
        for j,row in enumerate(data['source_polynomials']):
            original=source['rows'][row['source_index']];assert original['index']==row['source_index'];terms=[]
            for co,mon in parse_terms(original['polynomial']):
                if any(mon.get('e'+str(k),0) for k in range(len(source['normal_names']))):continue
                assert set(mon)<={'A','B','z'};terms.append(str(co)+''.join('*'+v+'^'+str(e) for v,e in mon.items()))
            add(prefix+'Constant'+str(j),'+'.join(terms));add(prefix+'Source'+str(j),row['polynomial']);add(prefix+'Unit'+str(j),row['removed_z_unit'])
            unit=parse_terms(row['removed_z_unit']);assert len(unit)==1 and unit[0][0] and set(unit[0][1])<={'z'}
            check(prefix+'Constant'+str(j)+'-'+prefix+'Unit'+str(j)+'*'+prefix+'Source'+str(j),'ORIGINAL_CONSTANT_ROW_'+line+'_'+str(j))
        running=None
        for j,row in enumerate(data['B_resultants']):
            a,b=row['pair'];add(prefix+'Res'+str(j),row['polynomial']);add(prefix+'ResUnit'+str(j),row['removed_z_unit'])
            unit=parse_terms(row['removed_z_unit']);assert len(unit)==1 and unit[0][0] and set(unit[0][1])<={'z'}
            check('resultant('+prefix+'Source'+str(a)+','+prefix+'Source'+str(b)+',B)-'+prefix+'ResUnit'+str(j)+'*'+prefix+'Res'+str(j),'ZERO_OFFSET_B_RESULTANT_'+line+'_'+str(j))
            if running is None:running=prefix+'Gcd';checks.append('poly '+running+'='+prefix+'Res'+str(j)+';')
            else:checks.append(running+'=gcd('+running+','+prefix+'Res'+str(j)+');')
        assert running;add(prefix+'StoredGcd',data['plane_gcd']);check(running+'*leadcoef('+prefix+'StoredGcd)-'+prefix+'StoredGcd*leadcoef('+running+')','EXACT_ZERO_OFFSET_GCD_'+line)
        checks.append('if(deg('+running+')!=0 || '+running+'==0){ERROR("ZERO_OFFSET_COMMON_GCD_NOT_CONSTANT '+line+'");}');checks.append('print("ORIGINAL_ZERO_OFFSET_EQUATIONS_RESULTANTS_AND_CONSTANT_GCD_OK '+line+'");')
        records.append({'line':line,'source_constant_rows':len(data['source_polynomials']),'resultants':len(data['B_resultants'])})
    checks += ['if(L0Gcd+1==L0Gcd){ERROR("FAULT_INJECTION_MISSED");}','print("ALL_GUARD_ZERO_OFFSET_CERTIFICATES_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_guard_zero_offsets';chunks=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(A,B,z),lp;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in chunks]+decl+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');log=Path(str(base)+'.solver.txt');report=run(script,log,'ALL_GUARD_ZERO_OFFSET_CERTIFICATES_COMPLETE',seconds=240)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(path):files.sha(path) for path in paths},records=records,
      scope='Exact independent original constant-row and resultant gcd replay. Constant gcd in Q[A,z] implies a finite common plane locus and generic emptiness over Q(z); not a multivariate unit-ideal claim.',
      artifacts=[files.pack(path) for path in chunks+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
