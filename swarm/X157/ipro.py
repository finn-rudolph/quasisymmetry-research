from isys import *
import sys
sys.path.append('.')
from qslib import singular as sg
def equations():
    A=system()
    V={L:L*(2+2*z+L/2),u:b+(3*z+2-u)*u+L*z/2,b:6*z*(z-u)-b*(2*u-4-4*z-L/2),z:z*(4+3*z+L/2-u)}
    B={k:s.cancel(p.subs(z,4*z/L)) for k,p in A.items()}
    assert all(s.denom(p)==1 for p in B.values())
    return B,V
def run(eqs,vs,tag='Q',add=[],timeout=35,take=1200):
    ps=list(eqs)+list(add)
    code=sg.ring(0,[str(v) for v in vs])+'\n'+sg.ideal(ps,[str(v) for v in vs])+'\noption(redSB);ideal g=std(I);\n'+sg.emit('g','g')+'\n'+sg.emit('d','dim(g)')
    a=sg.run(code,timeout=timeout)
    if not a.ok:
        print('error',a.killed,a.error_lines)
        sys.exit(3)
    print(tag,a.seconds,a.values['d'],len(a.values['g']),a.values['g'][:take],flush=True)
    return a.values['g']
if __name__=='__main__':
    A,V=equations()
    D=lambda p:s.expand(sum(s.diff(p,k)*v for k,v in V.items()))
    f=list(A.values())
    q=s.Symbol('q')
    f+=[D(p) for p in f]
    run(f,[u,b,z,L])
    run(f,[u,b,z,L,q],'z nonzero',[z*q-1])
