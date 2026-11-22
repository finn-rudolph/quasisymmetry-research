# Last updated 2026-11-22 15:47 by X41 (Codex), inverse-check assistant
"""Independent Singular multiplication check of the saved polynomial left inverse.

No FLINT polynomial parsing/multiplication and no Groebner basis are used here.
Source coefficients are substituted textually at h=1,g=6, and Singular performs
all rational polynomial arithmetic. A deliberate corrupted inverse must fail.
"""
import gzip, hashlib, json, re, subprocess, time
from pathlib import Path

HERE=Path(__file__).resolve().parent


def main():
    t=time.time()
    source=HERE/'runs'/'reduced_L11.json.gz'
    certfile=HERE/'runs'/'bounded_inverse_certificate.json.gz'
    source_bytes=source.read_bytes();cert_bytes=certfile.read_bytes()
    hashes={'source':hashlib.sha256(source_bytes).hexdigest(),
            'certificate':hashlib.sha256(cert_bytes).hexdigest(),
            'checker':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print('INPUT HASHES',hashes,flush=True)
    d=json.loads(gzip.decompress(source_bytes));c=json.loads(gzip.decompress(cert_bytes))
    assert c['source_sha256']==hashes['source']
    assert c['h']=='1' and c['g']=='6' and c['normal']==['s1v','nr2','nr3']
    assert c['inverse_input_stage']==9
    labels=[(row['st'],row['lab']) for row in d['residual'] if row['st']<=9]
    assert [list(x) for x in labels]==c['inverse_input_labels']
    rows=[row for row in d['residual'] if row['st']<=9]
    assert len(c['left_inverse'])==3 and all(len(row)==len(rows) for row in c['left_inverse'])
    def substitute(text):
        return re.sub(r'\bg0\b','(6)',re.sub(r'\bh0\b','(1)',text))
    A=[substitute(row['r'].get(n,'0')) for row in rows for n in c['normal']]
    L=[f for row in c['left_inverse'] for f in row]
    for text in A+L:
        assert not re.search(r'[^A-Za-z0-9_+*/^(). \-]',text)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    body=[f'// Last updated {stamp} by X41 (Codex)',
          '// Reproducible multiplication-only verifier; no std, reduce, or lift.',
          'ring R=0,('+','.join(c['avars'])+'),dp;',
          'matrix A['+str(len(rows))+'][3]='+',\n'.join('('+s+')' for s in A)+';',
          'matrix L[3]['+str(len(rows))+']='+',\n'.join('('+s+')' for s in L)+';',
          'matrix U[3][3]=1,0,0,0,1,0,0,0,1;',
          'matrix C=L*A-U;',
          'int i; int j; int bad=0;',
          'for(i=1;i<=3;i++){for(j=1;j<=3;j++){if(C[i,j]!=0){bad++;}}}',
          'print("ORIGINAL_NONZERO_ENTRIES "+string(bad));',
          'if(bad==0){print("INVERSE_MULTIPLICATION_VERIFIED");}',
          'matrix LF=L; LF[1,1]=LF[1,1]+1;',
          'matrix F=LF*A-U; int faultbad=0;',
          'for(i=1;i<=3;i++){for(j=1;j<=3;j++){if(F[i,j]!=0){faultbad++;}}}',
          'print("CORRUPTED_NONZERO_ENTRIES "+string(faultbad));',
          'if(faultbad>0){print("CORRUPTED_INVERSE_REJECTED");}',
          'quit;']
    text='\n'.join(body)+'\n'
    path=HERE/'runs'/'verify_inverse_input.sing'
    path.write_text(text)
    print('SINGULAR_INPUT bytes',path.stat().st_size,'sha256',hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
    result=subprocess.run(['Singular','-q',str(path)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=60)
    print(result.stdout,end='',flush=True)
    assert result.returncode==0,('Singular exit',result.returncode)
    assert 'INVERSE_MULTIPLICATION_VERIFIED' in result.stdout
    assert 'ORIGINAL_NONZERO_ENTRIES 0' in result.stdout
    assert 'CORRUPTED_INVERSE_REJECTED' in result.stdout
    assert not re.search(r'(?im)^\s*\?|\berror\b|// \*\*',result.stdout), 'Singular diagnostics require inspection'
    if path.stat().st_size>1900000:
        path.unlink()
        print('Large generated script removed; regenerate from saved source/certificate; input hash above',flush=True)
    print('INDEPENDENT SINGULAR CHECK PASSED; seconds',round(time.time()-t,3),flush=True)

if __name__=='__main__':main()
