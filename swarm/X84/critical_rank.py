"""Normal ranks of all nonsingular affine rows at the two critical-rate exceptional loci."""
from affine_vanish import Free
from axial_free import expr
from itertools import combinations
import sympy as s

def main(engine):
    ch=Free(engine);r=ch.r;g=r.g;zero=dict.fromkeys(r.small,0)
    keys=['W30','W31','H30','H31','H32','H33','H41','H42','H43','H44']
    fs={k:ch.row(k) for k in keys}
    for k in keys:fs['D'+k]=ch.E(fs[k])
    rr=s.Symbol('r')
    shift={s.Symbol('c'):2,s.Symbol('d'):3,s.Symbol('L'):1,s.Symbol('U'):(1+rr)/16,s.Symbol('V'):(1+rr)/(16*rr)}
    M=s.Matrix([[s.factor(s.sympify(expr(ch,yp.derivative(k).subs(zero))).subs(shift)) for k in ('n','z','A','T')] for yp in fs.values()])
    for p in [rr-1,rr**2+4*rr+1]:
        def mod(y):
            n,d=y.as_numer_denom()
            return s.rem(n*s.invert(d,p,rr),p,rr).expand()
        mm=M.applyfunc(mod)
        nonH=[i for i,k in enumerate(fs) if 'H30' not in k]
        def minors(indices,cols):
            for idx in combinations(indices,len(cols)):
                a=mod(s.factor(mm.extract(idx,cols).det()))
                if a:return [list(fs)[i] for i in idx],s.factor(a)
            return None
        a=minors(nonH,[0,1])
        print('exception',p,'two nonradial pivots',a,'two all',minors(range(len(fs)),[0,1]),flush=True)
        print('first columns n,z,A matrix',[(k,list(mm[i,:3])) for i,k in enumerate(fs) if k in keys],flush=True)
        print('n,z,T',minors(nonH,[0,1,3]),flush=True)
    print('complete')
if __name__=='__main__':
    import sys
    main(sys.argv[1])
