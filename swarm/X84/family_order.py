"""Full frozen normal graphs with F an indeterminate: cubic transverse order.
The normal w is P for the quadratic family and P+F/(16V) for the affine family.
Keep c,d,V,F as units. K=2*lFG+omF*omG is an independent profile combination.
"""
from axial_coeff import Axial,factor
from stationary_chart import table
from tie_balance import Ring,PROFILE,Q
from functools import lru_cache

class Family(Axial):
    def __init__(self,engine,branch,order):
        self.reflected=engine=='reflected'
        self.engine='review' if self.reflected else engine
        self.free_l=False;self.branch=branch
        units=['c','d','V','F','b4']
        names=[v for k in units for v in (k,'i'+k)]+['P','z','A','L','S','kap']+PROFILE
        self.r=r=Ring(names,units,['P','z','A','L'],order)
        g=r.g;c,d,V,F,b4,n,z,A,L=[g[k] for k in ('c','d','V','F','b4','P','z','A','L')]
        self.profile={k:g[k] for k in PROFILE};self.profile['omF']=4+b4
        self.profile['lFG']=(g['kap']-(4+b4)*g['omG'])/2
        T=-b4*A**2*g['iF'];e=T*L
        h=g['hF']+2*g['b']*T*((d-c) if self.reflected else (c-d))-g['b']**2*T**2
        self.p0=0*n if branch=='axial' else -F*g['iV']/16
        self.W=n+self.p0
        self.field={}
        self.put('c',self.W);self.put('d',V)
        self.put('V',r.zero);self.put('z',r.zero)
        self.put('L',2*L*(A-e*(c+d)))
        self.put('A',-A**2+e**2*h)
        self.put('F',-2*e*(c+d)*F-2*b4*A*T*L**2*h)
        self.put('P',z-self.E(self.p0))
        self.put('V',-self.row('C3')*g['ic']/8)
        self.put('P',z-self.E(self.p0))
        self.put('z',-self.row('W11')*g['id']/32)
        assert not self.row('C3') and not self.row('W11')
        self.jets=self.make_jets()

    def make_jets(self):
        jets=super().make_jets()
        if self.reflected:
            for j in range(7):
                cj,dj='c'+str(j),'d'+str(j)
                jets[cj],jets[dj]=jets[dj],jets[cj]
                y='y'+(str(j) if j else '')
                jets[y]=-jets[y]
        return jets

    def row(self,key):
        out=super().row(key)
        return -out if self.reflected and key in ('W11','W30','H31','H33','H41','H43') else out

def hom(r,y,i):
    return r.K.from_dict({e:v for e,v in y.terms() if sum(e[j] for j in r.sidx)==i})

def get(engine,branch,order):
    ch=Family(engine,branch,order);r=ch.r;g=r.g
    fs={k:ch.row(k) for k in ('W30','W31','H30','H40','H41','H42')}
    origin=dict.fromkeys(r.small,0)
    (a,b),(c,d)=[[y.derivative(n).subs(origin) for n in ('P','z')] for y in (fs['W30'],fs['W31'])]
    det=r.red(a*d-b*c);inv=r.invert_monomial(det)
    print(branch,'normal determinant',det,flush=True)
    sub={'P':r.zero,'z':r.zero}
    for t in range(1,order+1):
        y,z=[hom(r,r.positive_sub(fs[k],sub),t) for k in ('W30','W31')]
        sub['P']+=r.red(inv*(b*z-d*y))
        sub['z']+=r.red(inv*(c*y-a*z))
    fs={k:r.positive_sub(y,sub) for k,y in fs.items()}
    assert not fs['W30'] and not fs['W31']
    phys={k:r.positive_sub(v,sub) for k,v in ch.field.items()}
    def D(y):
        return r.red(sum((v*y.derivative(k) for k,v in phys.items() if k not in ('P','z')),r.zero))
    fs['TP']=r.red(D(sub['P'])-phys['P'])
    fs['TZ']=r.red(D(sub['z'])-phys['z'])
    fs['DH']=D(fs['H30'])
    return ch,sub,fs,D

def tie(r,poly,degree):
    g=r.g;out=r.zero
    for i in range(degree+1):
        v=r.degree_coeff(r.degree_coeff(poly,i,'A'),degree-i,'L')
        out+=v*g['S']**i
    return r.red(out)

def main(engine,branch,order):
    ch,sub,fs,D=get(engine,branch,order);r=ch.r;g=r.g
    for n in range(1,order+1):
        for k,y in fs.items():
            term=tie(r,y,n)
            if term:print(n,k, factor(r,term) if len(term)<65 else ('length',len(term)),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1],sys.argv[2],int(sys.argv[3]))
