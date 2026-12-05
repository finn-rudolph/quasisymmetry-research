"""Restore a regular normal at F/(VL)=1 using the exact pair of base solutions."""
import sympy as s
from angular_system import angular,w,a,l,f,j,o,K
from l_cubic import jet3
from l_interior import branch

def main(engine):
    fs=angular(engine,5,2);keys=['W','B','B2','DW','DB','DB2','Z','H']
    rows={k:s.cancel(fs[k].subs({l:1,K:0,j:(4-o)*a**2/f})) for k in keys}
    cof={k:s.cancel(v.subs(a,0)/(w*(f+16*w-1))) for k,v in rows.items()}
    G={k:s.cancel((cof['W']*v-cof[k]*rows['W'])/a) for k,v in rows.items() if k!='W'}
    pt={w:0,a:0,f:1};bc=s.factor(cof['W'].subs(pt));pivot=s.factor(G['B'].diff(w).subs(pt))
    print('W cofactor',bc,'divided B pivot',pivot,flush=True)
    w0=(1-f)/16;wx=branch(rows,w0)
    cubic=lambda k: s.factor(s.limit(jet3(rows[k],w0,wx,3),f,1))
    d2=s.factor(-bc*cubic('B')/pivot)
    hh=s.factor(s.limit(jet3(rows['H'],w0,wx,2),f,1)+rows['H'].diff(w).subs(pt)*d2)
    vals=[hh]
    for k in ('DW','DB','DB2','Z'):
        v=s.factor(bc*cubic(k)+G[k].diff(w).subs(pt)*d2)
        vals.append(v);print(k,'second on the divided B graph',v,flush=True)
    print('H second',hh,'common gcd',s.factor(s.gcd_list(vals)),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
