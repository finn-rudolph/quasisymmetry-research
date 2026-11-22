# Last updated 2026-11-22 15:25 by X41 (Codex)
"""Polynomial left inverse for the three low normal columns, then Sigma.
This run uses Singular liftstd; its output identities are checked by multiplication.
Use: module_reduce.py L generic|h,g [prime]
"""
import sys,json,gzip,subprocess,time,hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent
L=int(sys.argv[1]);mode=sys.argv[2];p=int(sys.argv[3]) if len(sys.argv)>3 else 0
with gzip.open(HERE/'runs'/'reduced_L11.json.gz','rt') as f:d=json.load(f)
av=d['par'][2:L-3]
# a2..a(L-4); no free top a(L-3).
polys=[];rhs=[]
for r in d['residual']:
    if r['st']>L:continue
    pol=[r['r'].get(v,'0') for v in ['s1v','nr2','nr3','s0']]
    if mode!='generic':
        h,g=mode.split(',');pol=[s.replace('h0',f'({h})').replace('g0',f'({g})') for s in pol]
    polys.append('['+','.join(pol[:3])+']');rhs.append(pol[3])
params=f'({p},h0,g0)' if mode=='generic' else str(p)
tag=f'module{L}_{mode.replace(",","_")}_p{p}';base=HERE/'runs'/tag
script='option(redSB);\nring R='+params+',('+','.join(av)+'),dp;\nmodule A='+',\n'.join(polys)+';\n'
script+='matrix B[1]['+str(len(rhs))+']='+','.join(rhs)+';\nmatrix TT; module G=liftstd(A,TT);\n'
script+='number cc; int i; int j; for(j=1;j<=size(G);j++){cc=leadcoef(G[j]);G[j]=G[j]/cc;for(i=1;i<=nrows(TT);i++){TT[i,j]=TT[i,j]/cc;}} print("MODULE "+string(G)); print("IDENTITY CHECK "+string(matrix(G)-matrix(A)*TT));\n'
script+='matrix C=B*TT; print("RHS computed");\n'
# For G=identity, solve v=-C^T. General G not accepted.
script+='if (size(G)!=3 || G[1]!=[1,0,0] || G[2]!=[0,1,0] || G[3]!=[0,0,1]) { print("NO IDENTITY BASIS"); quit; }\n'
script+='matrix E=B-C*matrix(A); ideal I=E; ideal S=std(I);\nprint("SIGMA DIM "+string(dim(S))+" MULT "+string(mult(S))+" SIZE "+string(size(S)));\n'
script+=f'write("{base}.basis.txt",S);\nwrite("{base}.inverse.txt",TT);\nwrite("{base}.rhs.txt",C);\n'
script+='quit;\n'
scriptfile=Path(str(base)+'.sing');scriptfile.write_text(script)
print('input',scriptfile,'sha256',hashlib.sha256(scriptfile.read_bytes()).hexdigest(),flush=True)
t=time.time()
try:
    z=subprocess.run(['Singular','-q',str(scriptfile)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=180)
    print(z.stdout);print('exit',z.returncode,'elapsed',time.time()-t,flush=True)
except subprocess.TimeoutExpired as e:
    print('TIMEOUT',time.time()-t,flush=True)
    if e.stdout:print(e.stdout.decode() if isinstance(e.stdout,bytes) else e.stdout)
