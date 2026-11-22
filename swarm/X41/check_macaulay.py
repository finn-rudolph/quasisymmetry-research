# Last updated 2026-11-22 17:26 by X41 (Codex), parameter-input assistant
"""Independent Singular check of determinant-container coefficient matrices.
Checks polynomial row reconstruction and exact nonzero sample determinants;
never expands a bivariate determinant and never computes a GB.
"""
import gzip,hashlib,json,subprocess,time
from pathlib import Path

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent


def main():
    source=HERE/'runs'/'conditional_macaulay.json.gz';raw=source.read_bytes();d=json.loads(gzip.decompress(raw))
    original=HERE/'runs'/'scaled_conditional.json';assert hashlib.sha256(original.read_bytes()).hexdigest()==d['source_sha256']
    fs=json.loads(original.read_text())['rows']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(A,B,r,z),dp;']
    index=0
    for family in d['certificates']:
        support=family['support_A_B'];n=len(support)
        for item in family['selections']:
            tag=str(index);matrix='M'+tag;vector='V'+tag;equations='F'+tag;difference='E'+tag;point='P'+tag
            lines+=['matrix '+matrix+'['+str(n)+']['+str(n)+']='+','.join(v for row in item['matrix'] for v in row)+';',
              'matrix '+vector+'['+str(n)+'][1]='+','.join(f'A^{i}*B^{j}' for i,j in support)+';']
            polys=[]
            for row in item['selected_definitions']:
                polys.append('A^'+str(row['A_power'])+'*B^'+str(row['B_power'])+'*('+fs[row['source_index']]['poly']+')')
            lines+=['matrix '+equations+'['+str(n)+'][1]='+','.join(polys)+';',
              'matrix '+difference+'='+matrix+'*'+vector+'-'+equations+';',
              'if(size(ideal('+difference+'))!=0){ERROR("ROW_RECONSTRUCTION_FAILED '+tag+'");}',
              'matrix '+point+'=subst(subst('+matrix+',r,6),z,1);',
              'if(det('+point+')!=('+item['determinant_at_r6_z1']+')){ERROR("SAMPLE_DETERMINANT_FAILED '+tag+'");}',
              'if(det('+point+ ')==0){ERROR("ZERO_DETERMINANT '+tag+'");}',
              matrix+'[1,1]='+matrix+'[1,1]+1;',
              difference+'='+matrix+'*'+vector+'-'+equations+';',
              'if(size(ideal('+difference+'))==0){ERROR("FAULT_INJECTION_MISSED '+tag+'");}',
              'print("MATRIX_CHECKED '+str(family['kind'])+' '+item['variant']+' SIZE '+str(n)+'");']
            index+=1
    lines+=['print("ALL_MACAULAY_CHECKS_PASSED");quit;']
    script=HERE/'runs'/'check_macaulay.sing';script.write_text('\n'.join(lines)+'\n');assert script.stat().st_size<1900000
    start=time.monotonic();run=subprocess.run(['Singular','-q',str(script.relative_to(ROOT))],capture_output=True,text=True,timeout=30)
    text=run.stdout+run.stderr;log=HERE/'runs'/'check_macaulay.solver.txt';log.write_text(text)
    ok=run.returncode==0 and 'ALL_MACAULAY_CHECKS_PASSED' in text and not any(s.lstrip().startswith('?') for s in text.splitlines())
    print(text.rstrip(),flush=True)
    report={'updated':stamp+' by X41 (Codex)','passed':ok,'matrices':index,'seconds':time.monotonic()-start,
      'source_sha256':hashlib.sha256(raw).hexdigest(),'script_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),
      'solver_log_sha256':hashlib.sha256(log.read_bytes()).hexdigest(),
      'scope':'Independent exact polynomial row reconstruction and numeric rational determinant checks. Symbolic adjugate membership follows algebraically; no expanded bivariate determinant is claimed.'}
    (HERE/'runs'/'check_macaulay.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PASSED',ok,'SECONDS',round(report['seconds'],3),'SCRIPT_BYTES',script.stat().st_size,flush=True)
    if not ok:raise SystemExit(1)


if __name__=='__main__':main()
