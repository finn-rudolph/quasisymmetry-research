# Last updated 2026-11-21 10:04 by X38 (Codex)
"""Independent integer-list Euclidean/Singular resultants and restart controls."""
from pathlib import Path
import numpy as np
from flint import nmod_poly
import closure
import probe

def plain_resultant(aa,bb,P):
    """Independent exact long division using Python integers only."""
    def trim(v):
        while v and not v[-1]:v.pop()
        return v
    a=trim([int(x)%P for x in aa]);b=trim([int(x)%P for x in bb]);ans=1
    while b:
        m,n=len(a)-1,len(b)-1
        if n==0:return ans*pow(b[0],m,P)%P
        if m<n:
            if m*n%2:ans=-ans%P
            a,b=b,a;continue
        r=a.copy();iv=pow(b[-1],-1,P)
        while len(r)>=len(b):
            off=len(r)-len(b);c=r[-1]*iv%P
            for j,v in enumerate(b):r[j+off]=(r[j+off]-c*v)%P
            trim(r)
        if not r:return 0
        k=len(r)-1
        ans=ans*pow(b[-1],m-k,P)%P
        if m*n%2:ans=-ans%P
        a,b=b,r
    return 0

root=Path('swarm/X38/work/closure_controls');root.mkdir(parents=True,exist_ok=True)
for P in (2147483647,2147483629,65521):
    A=closure.strip(closure.load('swarm/M57/runs/D_degasc.json.xz',P),P)
    B=closure.strip(closure.load('swarm/M57/runs/D_nat.json.xz',P),P)
    statements=['ring r=%d,(x),dp;'%P]
    expected=[]
    for k,t in enumerate((2,17)):
        af=nmod_poly([int(nmod_poly(row.tolist(),P)(t)) for row in A],P)
        bf=nmod_poly([int(nmod_poly(row.tolist(),P)(t)) for row in B],P)
        expected.append(int(af.resultant(bf)))
        assert plain_resultant(af.coeffs(),bf.coeffs(),P)==expected[-1]
        def fmt(f):return '+'.join('%d*x^%d'%(int(c),i) for i,c in enumerate(f.coeffs()) if c) or '0'
        statements+=['poly a%d=%s;'%(k,fmt(af)),'poly b%d=%s;'%(k,fmt(bf)),
                     'print("R%d "+string(resultant(a%d,b%d,x)));'%(k,k,k)]
    statements+=['print("DONE");quit;']
    print('PYTHON INTEGER-LIST RESULTANTS PASS P',P,'points',2,17,'values',expected,flush=True)
    if P>=2**29:
        print('Singular resultant backend rejects characteristic >=2^29; independent integer-list engine used',flush=True)
        continue
    sf=root/('check_%d.sing'%P);of=root/('check_%d.txt'%P)
    sf.write_text('// Last updated %s by X38 (Codex)\n'%probe.stamp()+'\n'.join(statements)+'\n')
    rc,elapsed,peak,why=probe.run(str(sf),str(of),120,2.5)
    lines=of.read_text().splitlines();assert rc==0 and 'DONE' in lines and not any(x.lstrip().startswith('?') for x in lines)
    got=[int(next(x.split()[1] for x in lines if x.startswith('R%d '%k)))%P for k in range(2)]
    assert got==expected
    print('SINGULAR INDEPENDENT RESULTANTS PASS P',P,'points',2,17,'values',got,'seconds',elapsed,flush=True)

P=65521
A=np.array([[1,0],[P-1,1]],dtype=np.int64);B=np.array([[P-1],[1]],dtype=np.int64)
R=closure.resultant(A,B,P,chunk=7,cache=root/'drop_cache')
assert R==nmod_poly([0,P-1],P)
R2=closure.resultant(A,B,P,chunk=7,cache=root/'drop_cache');assert R2==R
print('CONTROL PASS leading-degree drop skipped; checkpoint restart exactly agrees',flush=True)
try:closure.resultant(np.array([[P-1,1]]),np.array([[P-1,1]]),P)
except AssertionError:print('CONTROL PASS constant-in-eliminated-variable pair rejected',flush=True)
else:raise AssertionError('constant-variable pair accepted')
print('ALL CLOSURE CONTROLS PASS',flush=True)
