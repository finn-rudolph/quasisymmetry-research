"""First obstructed coefficient on the double component of the critical equations."""
from critical_lift import Lift
from itertools import combinations
from functools import reduce
from flint import fmpq as Q

def double():
    m=Lift();c,ic,d,id,x,g,V,Z,b=m.r.gens()[:9]
    J=m.red((c+g)*(d-g)*ic*id)
    U0=m.red((c+g)*id/8);V0=m.red((d-g)*ic/8);Z0=m.red(U0*(1-8*V0)*id/8)
    gs=list(m.r.gens());gs[5:8]=[U0,V0,Z0]
    sub=lambda f:m.red(f.compose(*gs))
    zF=m.red((id*(1-8*V0)/16-U0*ic/2)*id/8)
    a=(id/16,ic/16,zF)
    n=tuple(m.red(-8*g*e+(J*id/8 if i==2 else 0)) for i,e in enumerate(a))
    znn=m.red(-n[0]*n[1]*id)
    rr=m.evaluate(("H30","W30","W31","H40","H41","H42","H43","H44"))
    A={}
    for k,(p,q) in rr.items():
        assert not sub(p)
        first=[sub(p.derivative(5+i)) for i in range(3)]
        assert not m.red(sum((f*z for f,z in zip(first,n)),m.zero))
        al=m.red(sum((f*z for f,z in zip(first,a)),m.zero))
        be=m.red(first[2]*znn+sum((sub(p.derivative(5+i).derivative(5+j))*n[i]*n[j]/2 for i in range(3) for j in range(3)),m.zero))
        A[k]=al,be,sub(q)
    def primitive(f):
        if not f:return f
        f=m.red(f*c**f.degrees()[1]*d**f.degrees()[3])
        e=f.term_content().degrees()
        ex=list(e);ex[4:]=[0]*(len(e)-4)
        return f//m.r.term(exp_vec=tuple(ex))
    minors=[]
    for i,j in combinations(A,2):
        M=m.red(A[i][0]*A[j][1]-A[j][0]*A[i][1])
        if M:minors.append((len(primitive(M)),i,j,M))
    print('rank drop divisor',reduce(lambda a,b:a.gcd(b),(primitive(s[3]) for s in minors)).factor(),flush=True)
    _,i,j,M=min(minors)
    print('chosen',i,j,primitive(M).factor(),flush=True)
    f,l,q=A[i];F,L,B=A[j]
    O=[]
    for k,(a,h,off) in A.items():
        obs=primitive(m.red(M*off-a*(L*q-l*B)-h*(f*B-F*q)))
        if not obs:continue
        fs=obs.factor()[1]
        print(k,[(str(pp) if len(pp)<42 else str(pp)[:160],e,len(pp)) for pp,e in fs],flush=True)
        O.append((k,fs))
    return m,O

if __name__=='__main__':double()
