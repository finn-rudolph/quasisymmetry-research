"""Resolve the F/(VL)=1/4 normal using H and regular ratios of nonradial linear columns."""
import sympy as s
from angular_system import angular,w,a,l,f,j,o,K
from l_cubic import jet3

def main(engine):
    fs=angular(engine,5,2)
    keys=['W','H','B','B2','DW','DB','DB2','Z']
    rows={k:s.cancel(fs[k].subs({l:1,j:(4-o)*a**2/f})) for k in keys}
    f0=s.Rational(1,4);wbase=(1-f)/16
    nat={w:wbase,a:0};z0={w:wbase.subs(f,f0),a:0}
    lam={k:s.factor(row.diff(w).subs(nat)/rows['W'].diff(w).subs(nat)) for k,row in rows.items() if k not in ('H','W')}
    ev={k:s.factor(v.subs(f,f0)) for k,v in rows.items()}
    hp=s.factor(ev['H'].diff(w).subs(z0));w0=z0[w]
    wx=[w0,0,0,0]
    for n in (1,2,3):wx[n]=s.factor(-jet3(ev['H'],w0,wx,n)/hp)
    print('H pivot',hp,'common W slope at K=0',wx[1].subs(K,0),'actual first shift',wx[1],flush=True)
    vals=[];v3=[]
    for k,Lam in lam.items():
        v=s.factor(ev[k]-Lam.subs(f,f0)*ev['W'])
        q2=s.factor(jet3(v,w0,wx,2));q3=s.factor(jet3(v,w0,wx,3).subs(K,0))
        print(k,'column ratio',Lam,'second',q2,'third K=0',q3,flush=True)
        vals.append(q2);v3.append(q3)
    W2=s.factor(jet3(ev['W'],w0,wx,2).subs(K,0))
    print('quadratic gcd',s.factor(s.gcd_list(vals)),'W2 at K=0',W2,'third gcd with W2',s.factor(s.gcd_list(v3+[W2])),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
