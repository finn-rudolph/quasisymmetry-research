# Last updated 2026-11-22 20:51 by X41 (Codex), independent assistant
"""Independent guard-line B-resultants, common gcd and linear-cube support.
The earlier guard-module source consequences are an explicit dependency.
"""
import gzip,json,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    fp=HERE/'runs/guard_curve_factor.json';factors=json.loads(fp.read_text());paths=[fp]
    polys=[];decl=[];checks=[];summary=[];resultants=0
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];')
    def check(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    for i,rec in enumerate(factors['records']):
        path=HERE/'runs'/('guard_rank_elim_'+rec['line']+'.json.gz');paths.append(path);d=json.loads(gzip.decompress(path.read_bytes()));prefix='L'+str(i)
        assert d['line']==rec['line'];add(prefix+'Q',rec['Q']);add(prefix+'SourceQ',d['common_gcd']);check(prefix+'Q-'+prefix+'SourceQ','Q_PROVENANCE_'+rec['line'])
        add(prefix+'Support',rec['linear_factor']);add(prefix+'T',rec['T'])
        ratio=rec['ratio'];checks.append('poly '+prefix+'Universal=(32*('+str(ratio)+')-48*z+96)*A-497*('+str(ratio)+')^3-30*('+str(ratio)+')^2*z+2076*('+str(ratio)+')^2+27*('+str(ratio)+')*z^2+112*('+str(ratio)+')*z-1656*('+str(ratio)+')-60*z^2-16*z+224;')
        check(prefix+'T-'+prefix+'Universal','UNIVERSAL_T_'+rec['line'])
        linear=parse_terms(rec['linear_factor']);qterms=parse_terms(rec['Q']);assert all(set(mon)<={'A','z'} and mon.get('A',0)<=1 for co,mon in linear)
        lc=sum((co for co,mon in linear if mon=={'A':1,'z':1}),Fraction(0));assert lc
        qlc=sum((co for co,mon in qterms if mon=={'A':3,'z':3}),Fraction(0));assert qlc
        multiplier=qlc/lc**3;check(prefix+'Q-('+str(multiplier)+')*'+prefix+'Support^3','ACTUAL_LINEAR_CUBE_'+rec['line'])
        z0=Fraction(rec['actual_A_leading_zero_z']);value=Fraction(rec['actual_factor_on_A_leading_zero']);assert value
        check('subst(diff('+prefix+'Support,A),z,('+str(z0)+'))','ACTUAL_LEADING_ZERO_'+rec['line'])
        check('subst('+prefix+'Support,z,('+str(z0)+'))-('+str(value)+')','EMPTY_LEADING_ZERO_FIBRE_'+rec['line'])
        if rec['matches_universal_T']:
            check(prefix+'Q-('+rec['Q_over_T_cubed']+')*'+prefix+'T^3','UNIVERSAL_T_CUBE_'+rec['line'])
        else:
            assert rec['line']=='g_2';checks.append('if('+prefix+'T+4*'+prefix+'Support==0){ERROR("RATIO2_FACTOR_DISTINCTION_LOST");}')
        for j,poly in enumerate(d['necessary_polynomials']):add(prefix+'N'+str(j),poly['polynomial'])
        running=None
        for j,row in enumerate(d['B_resultants']):
            a,b=row['pair'];add(prefix+'R'+str(j),row['polynomial']);add(prefix+'Unit'+str(j),row['removed_z_unit'])
            unit=parse_terms(row['removed_z_unit']);assert len(unit)==1 and unit[0][0] and set(unit[0][1])<={'z'}
            check('resultant('+prefix+'N'+str(a)+','+prefix+'N'+str(b)+',B)-'+prefix+'Unit'+str(j)+'*'+prefix+'R'+str(j),'NECESSARY_B_RESULTANT_'+rec['line']+'_'+str(j));resultants+=1
            if running is None:
                running=prefix+'Gcd';checks.append('poly '+running+'='+prefix+'R'+str(j)+';')
            else:checks.append(running+'=gcd('+running+','+prefix+'R'+str(j)+');')
        assert running
        check(running+'*leadcoef('+prefix+'Q)-'+prefix+'Q*leadcoef('+running+')','EXACT_COMMON_GCD_'+rec['line'])
        checks.append('print("RESULTANTS_GCD_LINEAR_CUBE_AND_DEGENERATE_FIBRE_OK '+rec['line']+'");')
        summary.append({'line':rec['line'],'actual_factor':rec['linear_factor'],'cube_multiplier':str(multiplier),'actual_A_leading_zero_z':str(z0),'actual_factor_on_A_leading_zero':str(value),'matches_universal_T':rec['matches_universal_T']})
    checks += ['if(L0Q-('+summary[0]['cube_multiplier']+')*L0Support^3+1==0){ERROR("FAULT_INJECTION_MISSED");}','print("GUARD_LINEAR_CUBE_SUPPORT_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_guard_curve_factor';chunks=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(A,B,z),lp;ideal I;']+['execute(read("'+files.ref(p)+'"));' for p in chunks]+decl+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');log=Path(str(base)+'.solver.txt');report=run(script,log,'GUARD_LINEAR_CUBE_SUPPORT_COMPLETE',seconds=240)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(p):files.sha(p) for p in paths},records=summary,resultants=resultants,
      scope='Independent exact B-resultants, common gcd and actual linear-cube support. Earlier necessity of the supplied guard-module minors is a separate dependency. Ratio2 has a different linear factor; no finite/proper exclusion follows from these checks alone.',
      artifacts=[files.pack(p) for p in chunks+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
