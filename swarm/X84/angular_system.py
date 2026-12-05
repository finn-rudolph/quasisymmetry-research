"""Lowest-weight equations on the stationary conic after the W31 normal solve.
w=P, a=cA, l=L, f=F/V, j=c^2 V e, up to an overall weight-one scale.
The raw (w,a,l,f,j) have weights (1,1,1,1,2).
"""
from functools import lru_cache
import sympy as s
from conic_weight import Stationary,solve
from conic_limits import symbols,c,d,V,P,A,L,F,T,e,o,k,a,l,f,w,j

K=s.Symbol('K')
# K here denotes c*(2 lFG+omF*omG)/(4-omF); the unregularized case omF=4 needs a direct Laurent term.

def reduce_dim(ch,poly):
    orig=symbols(ch,poly.subs({'T':0}))
    g=orig.subs({P:w,A:a/c,L:l,F:V*f,e:j/(c**2*V),k:K/c})
    g=s.factor(g.subs(s.Symbol('lFG'),((4-o)*K/c-o*s.Symbol('omG'))/2))
    unit=s.factor(g/g.subs({c:1,d:1,V:1})) if g!=0 else s.Integer(1)
    assert not unit.has(w,a,l,f,j),('non-homogeneous after scaling',len(str(unit)))
    return s.expand(g.subs({c:1,d:1,V:1})),unit

@lru_cache(None)
def angular(engine,order=4,depth=1):
    ch=Stationary(engine,order);r=ch.r;g=r.g
    z,res=solve(ch,['H30','W30','H41','H42','H40'])
    field={k:r.positive_sub(v,{'z':z}) for k,v in ch.field.items() if k!='z'}
    def E(y):return r.red(sum((v*y.derivative(key) for key,v in field.items()),r.zero))
    fs={'H':(res['H30'],3),'W':(res['W30'],4),'B':(r.red(g['d']*res['H41']),4),
        'B2':(r.red(g['d']*res['H42']),4),'J':(r.red(g['d']*res['H40']),4),
        'Z':(r.red(g['id']*res['tangent']),4)}
    for t in range(depth):
        new={}
        for key,(val,wt) in fs.items():
            if key.startswith('D'*t) and wt+1<=order:
                new['D'+key]=(E(val),wt+1)
        fs.update(new)
    out={}
    for key,(val,wt) in fs.items():
        if wt>order:continue
        for i in range(wt):assert not r.hom(val,i),(key,i)
        part=r.hom(val,wt)
        out[key]=reduce_dim(ch,part)[0]
    return out

def series(eq,root,var,wbase,order):
    cur=wbase
    pivot=s.factor(s.diff(root,w).subs(w,wbase).subs(var,0))
    for t in range(1,order+1):
        v=s.factor(s.series(root.subs(w,cur),var,0,t+1).removeO().expand().coeff(var,t))
        cur-=v/pivot*var**t
    return [s.factor(s.series(eq.subs(w,cur),var,0,order+1).removeO().expand().coeff(var,t))
            for t in range(order+1)]

def main(engine):
    eq=angular(engine)
    ev={k:s.factor(v.subs({f:1,j:(4-o)*l*a*a})) for k,v in eq.items()}
    for key,v in ev.items():
        print(key,'terms',len(s.Poly(v,w,a,l).terms()),'a=l=0',s.factor(v.subs({a:0,l:0})),flush=True)
    h=s.Symbol('h')
    x,y=s.symbols('x y')
    ang={k:s.expand(v.subs({a:x*h,l:y*h})) for k,v in ev.items()}
    for center in (0,-s.Rational(1,16)):
        print('branch',center,flush=True)
        for k0 in ('W','H'):
            print('root built from',k0,flush=True)
            p=ang[k0]
            # iterated truncated Taylor with a degree-two univariate series.
            slope=s.diff(p,w).subs({h:0,w:center})
            p1=s.factor(-p.diff(h).subs({h:0,w:center})/slope)
            p2=s.factor(-(p.diff(h,2)/2+p.diff(h,w)*p1+p.diff(w,2)*p1**2/2).subs({h:0,w:center})/slope)
            for key,v in ang.items():
                v1=s.factor((v.diff(h)+p1*v.diff(w)).subs({h:0,w:center}))
                v2=s.factor((v.diff(h,2)/2+v.diff(h,w)*p1+v.diff(w,2)*p1**2/2+v.diff(w)*p2).subs({h:0,w:center}))
                print(key,v1,v2,flush=True)
    print('complete',flush=True)

if __name__=='__main__':
    import sys
    main(sys.argv[1])
