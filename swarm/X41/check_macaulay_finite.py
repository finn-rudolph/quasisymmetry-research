# Last updated 2026-11-22 17:33 by X41 (Codex), parameter-input assistant
"""Independent Singular arithmetic check of the finite conditional container.
Only polynomial products, univariate determinants and gcd; no Groebner basis.
"""
import gzip,hashlib,json,subprocess,time
from pathlib import Path
from parameter_inputs import parse_terms

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent
def read(name):
    p=HERE/'runs'/name;raw=p.read_bytes();return json.loads(gzip.decompress(raw) if name.endswith('.gz') else raw)
def poly(cs,x):return '+'.join('('+c+')*'+x+'^'+str(i) for i,c in enumerate(cs) if c!='0') or '0'

def main():
    files=['conditional_macaulay.json.gz','macaulay_degree.json.gz','macaulay_pencil_r6.json.gz','macaulay_pencil_z1.json.gz']
    mats,degrees,r6,z1=[read(n) for n in files]
    sourcehash=hashlib.sha256((HERE/'runs'/files[0]).read_bytes()).hexdigest()
    assert all(d['source_sha256']==sourcehash for d in (degrees,r6,z1))
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(r,z),dp;']
    for k in range(2):
        item=mats['certificates'][0]['selections'][k];d=degrees['certificates'][k];n=len(item['matrix']);u=d['row_weights'];v=d['column_weights']
        leading=[]
        for i,row in enumerate(item['matrix']):
            for j,text in enumerate(row):
                terms=[]
                for c,mon in parse_terms(text):
                    assert set(mon)<={'r','z'}
                    assert mon.get('z',0)<=u[i]+v[j]
                    if mon.get('z',0)==u[i]+v[j]:terms.append('('+str(c)+')*r^'+str(mon.get('r',0)))
                leading.append('+'.join(terms) or '0')
        assert d['proven_bound']==sum(u)+sum(v)-2==r6['pencils'][k]['degree']
        kernels=d['kernel_coefficients_ascending']
        lines+=['matrix M'+str(k)+'['+str(n)+']['+str(n)+']='+','.join(e for row in item['matrix'] for e in row)+';',
          'matrix L'+str(k)+'['+str(n)+']['+str(n)+']='+','.join(leading)+';',
          'matrix K'+str(k)+'['+str(n)+'][2]='+','.join(poly(kernels[col][i],'r') for i in range(n) for col in range(2))+';',
          'matrix E'+str(k)+'=L'+str(k)+'*K'+str(k)+';',
          'if(size(ideal(E'+str(k)+'))!=0){ERROR("KERNEL_IDENTITY_FAILED");}',
          'matrix C'+str(k)+'=subst(K'+str(k)+',r,6);int independent'+str(k)+'=0;int i'+str(k)+',j'+str(k)+';',
          'for(i'+str(k)+'=1;i'+str(k)+'<='+str(n)+';i'+str(k)+'++){for(j'+str(k)+'=i'+str(k)+'+1;j'+str(k)+'<='+str(n)+';j'+str(k)+'++){if(C'+str(k)+'[i'+str(k)+',1]*C'+str(k)+'[j'+str(k)+',2]-C'+str(k)+'[i'+str(k)+',2]*C'+str(k)+'[j'+str(k)+',1]!=0){independent'+str(k)+'=1;}}}',
          'if(independent'+str(k)+'!=1){ERROR("KERNELS_DEPENDENT");}',
          'poly P'+str(k)+'='+poly(r6['pencils'][k]['coefficients_ascending'],'z')+';',
          'poly Q'+str(k)+'='+poly(z1['pencils'][k]['coefficients_ascending'],'r')+';',
          'if(det(subst(M'+str(k)+',r,6))!=P'+str(k)+'){ERROR("R6_DETERMINANT_FAILED");}',
          'if(det(subst(M'+str(k)+',z,1))!=Q'+str(k)+'){ERROR("Z1_DETERMINANT_FAILED");}',
          'print("DEGREE_AND_PENCILS_CHECKED '+str(k)+'");']
    lines+=['poly GP=gcd(P0,P1);poly GQ=gcd(Q0,Q1);',
      'if(deg(GP)!=0){ERROR("R6_GCD_NOT_UNIT");}',
      'GQ=GQ/leadcoef(GQ);if(GQ!=r^24*(r-2)){ERROR("VERTICAL_GCD_UNEXPECTED");}',
      'P0=P0+1;if(det(subst(M0,r,6))==P0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("R6_GCD_UNIT Z1_GCD_r24_rminus2 FAULT_REJECTED");',
      'print("FINITE_CONTAINER_CERTIFICATE_COMPLETE");quit;']
    script=HERE/'runs'/'check_macaulay_finite.sing';script.write_text('\n'.join(lines)+'\n');assert script.stat().st_size<1900000
    start=time.monotonic();run=subprocess.run(['Singular','-q',str(script.relative_to(ROOT))],capture_output=True,text=True,timeout=40)
    text=run.stdout+run.stderr;log=HERE/'runs'/'check_macaulay_finite.solver.txt';log.write_text(text)
    ok=run.returncode==0 and 'FINITE_CONTAINER_CERTIFICATE_COMPLETE' in text and not any(s.lstrip().startswith('?') for s in text.splitlines())
    print(text.rstrip(),flush=True)
    out={'updated':stamp+' by X41 (Codex)','passed':ok,'seconds':time.monotonic()-start,
      'sources':{n:hashlib.sha256((HERE/'runs'/n).read_bytes()).hexdigest() for n in files},
      'script_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),'solver_log_sha256':hashlib.sha256(log.read_bytes()).hexdigest(),
      'scope':'Independent Singular checks of two polynomial leading-kernel identities, independence, all four exact univariate determinant pencils, their gcds and fault injection. No GB.'}
    (HERE/'runs'/'check_macaulay_finite.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASSED',ok,'SECONDS',round(out['seconds'],3),'SCRIPT_BYTES',script.stat().st_size,flush=True)
    if not ok:raise SystemExit(1)

if __name__=='__main__':main()
