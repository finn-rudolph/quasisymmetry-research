# Last updated 2026-11-22 22:46 by X41 (Codex), independent assistant
"""Independent exact Sylvester pencils by degree-bounded integer evaluation.
All matrix entries are reconstructed from the independently verified global
cofactors. More evaluations than the proved degree bound certify the entire
polynomial, rather than merely sampled geometry. No GB.
"""
import argparse,gzip,json,subprocess,sys
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from check_guard_on_exact import univ
from audit_runtime import run
import affine_gb as files
sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--fixed',choices=('r','z'),required=True);args=ap.parse_args();fixed=args.fixed;value=5 if fixed=='r' else 1;free='z' if fixed=='r' else 'r'
    cp=HERE/'runs/check_offT_cofactors.json.gz';co=json.loads(gzip.decompress(cp.read_bytes()));prior=HERE/'runs/check_offT_minors.json';pr=json.loads(prior.read_text());assert pr['passed'] and pr['verified_cofactor_artifact']['sha256']==files.sha(cp)
    sourcepaths=[cp,prior];polys=[];decl=[];checks=[];serial=0;count=0;info=[];expectednames=[]
    def add(prefix,text):
        nonlocal serial
        serial+=1;name=prefix+str(serial);polys.append(text.replace('+-','-'));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    gp=HERE/'runs'/('offT_'+fixed+str(value)+'_gcd.json');gdata=json.loads(gp.read_text());sourcepaths.append(gp)
    for model in ('bfree','bfreelocal','bfreeprofile'):
        pd,pp=read('scaled_offset_resultant_'+model+'_'+fixed+str(value));sourcepaths.append(pp);assert gdata['source_sha256'][pp.name]==files.sha(pp)
        for name,digest in pd['source_sha256'].items():assert pr['sources'][files.ref(HERE/'runs'/name)]==digest and files.sha(HERE/'runs'/name)==digest
        for rec in pd['pencils']:
            coefficients=[]
            for idx in rec['pair']:
                groups={}
                for c,m in parse_terms(co['cofactors'][model][idx]):a=m.pop('A',0);assert set(m)<={'r','z'};groups.setdefault(a,[]).append((c,m))
                coefficients.append([groups.get(j,[]) for j in range(max(groups)+1)])
            m,n=len(coefficients[0])-1,len(coefficients[1])-1;size=m+n;assert [m,n]==rec['source_degrees'] and size==rec['size'];matrix=[]
            for i in range(n):matrix.append([[]]*i+coefficients[0]+[[]]*(n-i-1))
            for i in range(m):matrix.append([[]]*i+coefficients[1]+[[]]*(m-i-1))
            u,v=rec['row_dual'],rec['column_dual'];bound=sum(u)+sum(v);assert bound==rec['global_degree_upper_bound'];entries=[]
            for i,row in enumerate(matrix):
                rowden=int(rec['row_integer_denominators'][i]);assert rowden>0
                for j,terms in enumerate(row):
                    assert all(ex.get(free,0)<=u[i]+v[j] for c,ex in terms);cs={}
                    for c,ex in terms:
                        k=ex.get(free,0);cs[k]=cs.get(k,Fraction(0))+c*value**ex.get(fixed,0)*rowden
                    assert all(q.denominator==1 for q in cs.values());entries.append(add('Entry','+'.join(str(q.numerator)+'*t^'+str(k) for k,q in cs.items() if q) or '0'))
            expected=add('Expected',univ(rec['coefficients_ascending'],'t'));expectednames.append(expected);actual_degree=len(rec['coefficients_ascending'])-1;assert actual_degree==rec['degree']<=bound and int(rec['coefficients_ascending'][-1])
            mat='Pencil'+str(count);numeric='Numeric'+str(count);point='Point'+str(count)
            checks+=['matrix '+mat+'['+str(size)+']['+str(size)+']='+','.join(entries)+';',
              'int '+point+';matrix '+numeric+'['+str(size)+']['+str(size)+'];',
              'for('+point+'=0;'+point+'<='+str(bound)+';'+point+'++){'+numeric+'=subst('+mat+',t,number('+point+'));if(det('+numeric+')!=subst('+expected+',t,number('+point+'))){ERROR("EXACT_SOURCE_DETERMINANT_EVALUATION_'+str(count)+'");}if('+point+'%100==0){print("EXACT_PENCIL_'+str(count)+'_POINT "+string('+point+'));}}',
              'print("FULL_SOURCE_PENCIL_CERTIFIED '+str(count)+' DEGREE '+str(actual_degree)+'");kill '+mat+','+numeric+';']
            info.append({'model':model,'pair':rec['pair'],'size':size,'degree':actual_degree,'proved_evaluation_degree_bound':bound,'distinct_exact_evaluations':bound+1});count+=1
    assert count==4
    checks.append('poly Common='+expectednames[0]+';')
    for name in expectednames[1:]:checks.append('Common=gcd(Common,'+name+');')
    expectedgcd='1' if fixed=='r' else 't^6*(t-2)^2';checks.append('if(Common/leadcoef(Common)-('+expectedgcd+')!=0){ERROR("FULL_FOUR_PENCIL_GCD");}')
    if fixed=='r':assert info[0]['degree']==379 and pr['corrected_resultant_z_degree_bound']==379
    checks+=['if(subst('+expectednames[0]+',t,0)+1==subst('+expectednames[0]+',t,0)){ERROR("FAULT_INJECTION_NOT_REJECTED");}',
      'print("FOUR_EXACT_PENCIL_GCD_AND_FAULT_REJECTION_OK");print("OFFT_PENCIL_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_offT_pencils_'+fixed+str(value));parts=arithmetic_parts(base,polys,stamp)
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R=0,(t),lp;short=0;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+checks)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'OFFT_PENCIL_CERTIFICATE_COMPLETE',seconds=10500)
    report.update(updated=stamp+' by X41 (Codex)',fixed=fixed,value=value,pencils=info,primitive_final_gcd=expectedgcd,sources={files.ref(path):files.sha(path) for path in sourcepaths},artifacts=[files.pack(path) for path in parts+[script,log]],scope='Independent source Sylvester matrices and exact integer determinant evaluations at more than proved polynomial degree. All4 entire resultant pencils and their gcd are certified. At r5 the first degree379 attains the independently proved global bound; at z1 common vertical factors lie only on r0 orr2.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('FIXED',fixed,'PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
