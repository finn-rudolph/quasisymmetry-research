"""Transverse radial Laurent forcing K0 A^3/T on the second critical rank locus."""
from pathlib import Path
import sympy as s

def main(stem):
    r,c,d,x=s.symbols('r c d x');S2=r**2+4*r+1
    Ht=-(r+1)**4/(16*r*S2);U=(r+1)/16;V=U/r
    def mod(p):
        n,de=s.cancel(p).as_numer_denom()
        return s.factor(s.rem(n*s.invert(de,S2,r),S2,r))
    arr={}
    for line in Path(__file__).with_name(stem).read_text().splitlines():
        key,sep,raw=line.partition(' second ')
        if not sep or key not in ('H41','H42','DW30','DW31','DH41','DH42'):continue
        p=s.sympify(raw,locals={str(k):k for k in (r,c,d,x)})
        u=mod(p.diff(x)/(c*V*Ht));v=mod(p.subs(x,0)/Ht**2)
        arr[key]=u,v
        print(key,'AS',u,'S^2',v,flush=True)
    for i,(key,(p,q)) in enumerate(arr.items()):
        if p and q:
            R=mod(p/q)
            print('first nonzero ratio',key,R,'derivative',mod(U*R.diff(c)+V*R.diff(d)),flush=True)
            break
    minors=[mod(p*v-q*u) for p,q in arr.values() for u,v in arr.values()]
    print('nonzero cross-rows',sum(bool(v) for v in minors),'first',next((x for x in minors if x),0),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
