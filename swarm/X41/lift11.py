# Last updated 2026-11-22 15:49 by X41 (Codex)
"""One bounded exact unit-certificate attempt for normalized Sigma11 at (1,6)."""
from pathlib import Path
import subprocess,time,hashlib
H=Path(__file__).resolve().parent
p=H/'runs'/'small_L11_p0_h1_g6.ms';s=p.read_text().splitlines();names=s[0].strip();polys='\n'.join(s[2:]).strip().rstrip(',')
out=H/'runs'/'lift11_certificate.txt';q=H/'runs'/'lift11.sing'
q.write_text('option(redSB); short=0;\nring R=0,('+names+'),dp;\nideal I='+polys+';\nmatrix TT=lift(I,ideal(1));\nideal C=matrix(I)*TT;\nprint("PRODUCT "+string(C));\nif(C[1]!=1){print("FAIL");quit;}\nwrite("'+str(out)+'",TT);\nTT[1,1]=TT[1,1]+1; C=matrix(I)*TT;\nif(C[1]==1){print("FAULT MISSED");}else{print("FAULT REJECTED");}\nquit;\n')
print('input sha256',hashlib.sha256(q.read_bytes()).hexdigest(),flush=True);t=time.time()
try:
    r=subprocess.run(['Singular','-q',str(q)],capture_output=True,text=True,timeout=60)
    print(r.stdout);print(r.stderr);print('exit',r.returncode,'seconds',time.time()-t,flush=True)
except subprocess.TimeoutExpired as e:print('TIMEOUT 60s; NO CERTIFICATE',flush=True)
