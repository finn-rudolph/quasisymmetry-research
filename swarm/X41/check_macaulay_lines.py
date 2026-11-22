# Last updated 2026-11-22 17:43 by X41 (Codex), independent assistant
"""Independent Singular verification of four exact conditional line exclusions."""
import gzip,hashlib,json,subprocess,time
from pathlib import Path
from check_macaulay_finite import poly

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent
def main():
    source=HERE/'runs'/'conditional_macaulay.json.gz';raw=source.read_bytes();data=json.loads(gzip.decompress(raw));digest=hashlib.sha256(raw).hexdigest()
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(r,z),dp;']
    for i,item in enumerate(data['certificates'][0]['selections'][:2]):
        n=len(item['matrix']);lines.append('matrix M'+str(i)+'['+str(n)+']['+str(n)+']='+','.join(s for row in item['matrix'] for s in row)+';')
    sources={};records=[]
    for j,value in enumerate((-16,-8,8,-6)):
        path=HERE/'runs'/f'macaulay_pencil_r{value}.json.gz';dd=path.read_bytes();d=json.loads(gzip.decompress(dd));assert d['source_sha256']==digest
        sources[path.name]=hashlib.sha256(dd).hexdigest()
        for i,item in enumerate(d['pencils'][:2]):
            name='P'+str(j)+'_'+str(i)
            lines += ['poly '+name+'='+poly(item['coefficients_ascending'],'z')+';',
              'if(det(subst(M'+str(i)+',r,'+str(value)+'))!='+name+'){ERROR("PENCIL_IDENTITY_FAILED");}']
        lines += ['poly G'+str(j)+'=gcd(P'+str(j)+'_0,P'+str(j)+'_1);',
          'if(deg(G'+str(j)+')!=0){ERROR("LINE_GCD_NOT_UNIT");}',
          'print("LINE_'+str(value)+'_EXCLUDED_EXACT");']
        records.append({'r':value,'determinant_z_degrees':[d['pencils'][i]['degree'] for i in range(2)],'gcd':'1'})
    lines += ['P0_0=P0_0+1;if(det(subst(M0,r,-16))==P0_0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("FAULT_REJECTED");print("ALL_LINE_CERTIFICATES_COMPLETE");quit;']
    script=HERE/'runs'/'check_macaulay_lines.sing';script.write_text('\n'.join(lines)+'\n');assert script.stat().st_size<1900000
    start=time.monotonic();run=subprocess.run(['Singular','-q',str(script.relative_to(ROOT))],capture_output=True,text=True,timeout=50)
    text=run.stdout+run.stderr;log=HERE/'runs'/'check_macaulay_lines.solver.txt';log.write_text(text)
    ok=run.returncode==0 and 'ALL_LINE_CERTIFICATES_COMPLETE' in text and not any(s.lstrip().startswith('?') for s in text.splitlines())
    print(text.rstrip(),flush=True)
    out={'updated':stamp+' by X41 (Codex)','passed':ok,'records':records,'source_sha256':digest,'pencil_sources':sources,
      'script_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),'solver_log_sha256':hashlib.sha256(log.read_bytes()).hexdigest(),
      'seconds':time.monotonic()-start,'scope':'Exact unit gcds of two determinant pencils imply no solutions to the polynomial conditional four-core model at these r, for any z. Interpretation as original jets requires valid candidate maps; no unconditional exclusion.'}
    (HERE/'runs'/'check_macaulay_lines.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASSED',ok,'SECONDS',round(out['seconds'],3),'SCRIPT_BYTES',script.stat().st_size,flush=True)
    if not ok:raise SystemExit(1)

if __name__=='__main__':main()
