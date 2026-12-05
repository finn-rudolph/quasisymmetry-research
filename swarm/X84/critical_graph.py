"""Second effective affine coefficients, evaluated exactly on 16UV=U+V, L=1.
The direction is A=T c V x. No rate is specialized. The same ratios apply when
the supercritical affine sheet is rescaled by L (then V is the rate V_phys/L).
"""
import sys
from functools import lru_cache
from itertools import product
import sympy as s
from affine_vanish import Free

def calculate(engine):
    ch=Free(engine,2);r=ch.r;g=r.g
    fs={k:ch.row(k) for k in ('W30','W31','H30','H41','H42')}
    for key in ('W30','W31','H41','H42','H30'):fs['D'+key]=ch.E(fs[key])
    origin=dict.fromkeys(r.small,0)
    rr,c,d,x=s.symbols('r c d x');U=(1+rr)/16;V=U/rr
    sy={k:s.Symbol(k) for k in r.names};sy.update({'c':c,'d':d,'ic':1/c,'id':1/d,'L':1,'U':U,'V':V})
    def convert(y):
        return s.factor(sum(s.Rational(int(cc.p),int(cc.q))*s.prod(sy[k]**n for k,n in zip(r.names,ex) if n)
                 for ex,cc in y.terms()))
    @lru_cache(None)
    def part(k,*vs):
        val=fs[k]
        for v in vs:val=val.derivative(v)
        return convert(val.subs(origin))
    cols=['n','z','A','T']
    rows={k:[part(k,v) for v in cols] for k in fs}
    u,v=rows['W30'],rows['W31']
    det=s.factor(u[0]*v[1]-u[1]*v[0])
    def eliminate(vals):
        n=s.factor((u[1]*vals['W31']-v[1]*vals['W30'])/det)
        z=s.factor((v[0]*vals['W30']-u[0]*vals['W31'])/det)
        return n,z
    lam=c*V*x
    vals={k:s.factor(row[2]*lam+row[3]) for k,row in rows.items()}
    n,z=eliminate(vals);dir=[n,z,lam,1]
    print('normal det',det,'slopes',n,z,flush=True)
    res1={k:s.factor(vals[k]+rows[k][0]*n+rows[k][1]*z) for k in fs}
    print('H30 first',res1['H30'],flush=True)
    assert all(not v0 for k,v0 in res1.items() if k not in ('H30','DH30'))
    qq={}
    for k in fs:
        if k in ('H30','DH30'):continue
        terms=[s.factor(part(k,cols[i],cols[j])*dir[i]*dir[j]/(2 if i==j else 1))
               for i in range(4) for j in range(i,4)]
        qq[k]=s.factor(sum(terms))
    n2,z2=eliminate(qq)
    res={}
    for k,t in qq.items():
        res[k]=s.factor(t+rows[k][0]*n2+rows[k][1]*z2)
        print(k,'second',res[k],flush=True)
    pp=[s.cancel(v0).as_numer_denom()[0] for k,v0 in res.items() if v0]
    print('second common factor',s.factor(s.polys.polytools.terms_gcd(s.gcd_list(pp))),flush=True)
    print('complete',flush=True)
    return res

if __name__=='__main__':calculate(sys.argv[1])
