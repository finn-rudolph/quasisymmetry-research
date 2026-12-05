"""Check uniform exclusion of the nonstationary unforced conic germs."""
from fractions import Fraction
from fast_normal import Chart,red,c,d,u,s,clean,zero
from fast_chart import chart
from jet_combinations import parts
from extra_faces import ev
from irregular_jets import R
import sympy as sp

def normal():
    m=Chart()
    ks=('H30','W30','W31','H41','H42')
    fs={k:m.columns(k) for k in ks}
    def elim(key):
        return [red(fs['W31'][0]*f-fs[key][0]*g) for f,g in zip(fs[key][1:],fs['W31'][1:])]
    from flint import fmpq as Q
    values={
        'H30':[Q(256,3)*c*d*d*u*u*s**4,8192*c*c*d*d*u*u*s**4,256*c*d*u*u*s**3],
        'W30':[768*c*d*d*u**3*s**4,24576*c*c*d*d*u**3*s**4,1536*c*d*u**3*s**3],
        'H41':[-192*c*d*d*u**3*s**5,zero,zero]}
    assert fs['W31'][0]==-192*c*d*s**3
    for k,v in values.items():
        assert elim(k)==v
        print(k,'after W31:',*[str(x) for x in v],flush=True)
    assert red(values['H30'][1]*values['W30'][2]-values['W30'][1]*values['H30'][2])==6291456*c**3*d**3*u**5*s**7
    for k in ('C3','L4_W11',*ks):
        for o4 in (False,True):
            for (h,l,a),pol in chart(k,o4).items():
                assert h<=0 or l+a>0
                if h<0:
                    if k=='C3':assert (h,l,a)==(-1,0,2)
                    elif k=='H30':assert (h,l,a)==(-1,1,3)
                    else:assert False,k
    print('mixed terms with positive T contain additional small factors')
def euler():
    # At p>1, delta=p-m>0. Values are checked on generators of each cone.
    for o4 in (True,False):
        ps=parts('euler',o4)
        for (i,a,j),coef in ps.items():
            slope=6-a-j
            assert slope>=0
            if (i,a,j) in [(1,1,5),(2,0,6)]:continue
            at=lambda p,de:i+slope*p+a*de
            start=0 if o4 else Fraction(1,2)
            assert at(1,start)>=1+start and at(1,1)>=2
            assert slope or at(1,1)>2
            if not o4:assert slope or at(1,start)>1+start
            # If delta=0 is an equality but excluded, delta=1 is strict, so the interior is strict.
        f=ps[1,1,5];g=ps[2,0,6]
        X,c0,d0,u0=sp.symbols('X c d u',nonzero=True)
        assert sp.expand(ev(str(f),'exp')+16*X*u0**5*(c0-d0))==0
        assert sp.expand(ev(str(g),'exp')+256*c0*d0*u0**6*(c0+d0))==0
    print('Euler weights: 1-m-5p and 2-6p; exponential faces checked on both sign charts')
    # Critical p=1 leading support over the open interval in m (without prior profile restriction).
    f=parts('euler',False)
    for (i,a,j) in f:
        if (i,a,j)==(1,1,5):continue
        assert i-j>=-4 and i-j-a>=-5 and (i-j>-4 or i-j-a>-5)
    print('critical 0<m<1: only -16*x*s5')
if __name__=='__main__':
    normal()
    euler()
    print('complete')
