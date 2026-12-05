"""First two-dimensional normal test on the intermediate equal-rate affine chart."""
from itertools import combinations
from critical_actual import Critical
from affine_vanish import Free
from axial_free import expr
import sympy as s

def main(engine):
    y=Free(engine,2)
    c,d,U,V,L=s.symbols('c d U V L');vals={U:s.Rational(1,8),V:s.Rational(1,8),L:1}
    r=y.r
    idx=['n','z','A','T'];zero={k:0 for k in r.small}
    def sym(p):
        return s.factor(s.sympify(expr(y,p)).subs(vals))
    keys=['W30','W31','H30','H41','H42','H43','H44']
    fs={k:y.row(k) for k in keys}
    for k in keys:fs['D'+k]=y.E(fs[k])
    M={k:[sym(p.derivative(i).subs(zero)) for i in idx] for k,p in fs.items()}
    u=M['W30'];assert u[0]
    for k,row in M.items():
        eps=[s.factor(z-row[0]*a/u[0]) for z,a in zip(row,u)]
        if any(eps):print('first row after eliminating n',k,eps,flush=True)
    print('W30 first normal',u,flush=True)
    # For the unforced physical branch n is rate displacement from its conic value.
    y=Critical(engine,2,False);r=y.r
    keys+=['H31','H32','H33'];fs={k:y.row(k) for k in keys}
    for k in keys:fs['D'+k]=y.E(fs[k])
    zero=dict.fromkeys(r.small,0)
    ns=s.symbols('n z A T v');nv,zv,av,tv,vv=ns
    def sym2(p):
        return s.sympify(expr(y,p)).subs(s.Symbol('r'),1)
    rows={}
    for k,p in fs.items():
        lin=sum(n*sym2(p.derivative(i).subs(zero)) for n,i in zip(ns,idx))
        # The base rows vanish identically along the conic. Only mixed rate derivatives enter.
        quad=sum(ns[i]*ns[j]*sym2(p.derivative(idx[i]).derivative(idx[j]).subs(zero))/(2 if i==j else 1)
                 for i in range(4) for j in range(i,4))
        for name,n in zip(idx,ns):
            f=s.sympify(expr(y,p.derivative(name).subs(zero)))
            quad+=vv*n*f.diff(s.Symbol('r')).subs(s.Symbol('r'),1)
        rows[k]=lin,quad
    l0,q0=rows['W30'];sub=s.factor(-l0.subs(nv,0)/l0.diff(nv))
    print('physical linear n',sub,flush=True)
    first={}
    for k,(li,qu) in rows.items():
        lin=s.factor(li.subs(nv,sub));quad=s.factor((qu-li.diff(nv)*q0/l0.diff(nv)).subs(nv,sub))
        first[k]=lin,quad
        if lin:print('physical residual linear',k,lin,flush=True)
    for k,(li,qu) in first.items():
        if not qu:continue
        if k not in ('W31','H30','H41','H42','DW30','DW31','DH30'):continue
        print('physical residual quadratic at T=0',k,s.factor(qu.subs(tv,0)),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
