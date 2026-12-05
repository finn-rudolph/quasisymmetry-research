"""Next angular coefficients of W30's normal graph with F as the dominant scale."""
import sympy as s
from angular_system import angular,w,a,l,f,j,o,K

def coeff(poly, root, n, h):
    # Polynomial Taylor coefficient after a univariate truncated root substitution.
    c0=root[0]
    correction=sum(v*h**i for i,v in enumerate(root) if i)
    out=0
    tab=s.Poly(poly,w,h)
    for (k,y),v in tab.terms():
        if y>n:continue
        for t in range(min(k,n-y)+1):
            term=s.expand(correction**t).coeff(h,n-y)
            out+=v*s.binomial(k,t)*c0**(k-t)*term
    return s.factor(out)

def main(engine,depth=3):
    h,x,y=s.symbols('h x y')
    rows=angular(engine)
    ang={k:s.expand(poly.subs({f:1,j:(4-o)*l*a**2}).subs({a:h*x,l:h*y})) for k,poly in rows.items()}
    for center in (0,-s.Rational(1,16)):
        root=[center]
        slope=ang['W'].diff(w).subs({h:0,w:center})
        for n in range(1,depth+1):
            root.append(s.factor(-coeff(ang['W'],root,n,h)/slope))
            if n<2:continue
            for k in ['H','B','Z','DH']:
                val=coeff(ang[k],root,n,h)
                print('root',center,'degree',n,k,val,flush=True)
    print('complete',flush=True)

if __name__=='__main__':
    import sys
    main(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 3)
