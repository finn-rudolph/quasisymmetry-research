"""First jet of the axial W graph with unrestricted speed L, F=0 at the base."""
from stationary_chart import Chart
from affine_vanish import Free
from tie_balance import Ring,PROFILE,Q
import sympy as s

class AxialFree(Free):
    def __init__(self,engine,order=1):
        self.engine=engine
        names=['c','ic','d','id','V','L','F','P','z','A','T','omF']+PROFILE
        self.r=r=Ring(names,['c','d'],['P','z','A','T'],order)
        g=r.g;c,d,V,L,F,P,z,A,T=(g[k] for k in ('c','d','V','L','F','P','z','A','T'))
        self.F=F
        self.profile={k:g[k] for k in ['omF',*PROFILE]}
        e=T*L;h=g['hF']+2*g['b']*T*(c-d)-g['b']**2*T**2
        self.field={}
        self.put('c',P);self.put('d',V);self.put('P',z);self.put('V',r.zero);self.put('z',r.zero)
        self.put('L',2*L*(A-e*(c+d)));self.put('A',-A**2+e**2*h);self.put('T',2*T*(e*(c+d)-A))
        self.put('F',-2*e*(c+d)*F+2*(4-g['omF'])*A*e*L*h)
        self.put('V',-self.row('C3')*g['ic']/8)
        self.put('z',-self.row('W11')*g['id']/32)
        assert not self.row('C3') and not self.row('W11')
        self.jets=self.make_jets()

def expr(ch,y):
    sym={n:s.Symbol(n) for n in ch.r.names}
    for x in ch.r.units:sym['i'+x]=1/sym[x]
    return sum(s.Rational(int(cf.p),int(cf.q))*s.prod(sym[n]**i for n,i in zip(ch.r.names,e) if i)
               for e,cf in y.terms())

def main(engine):
    ch=AxialFree(engine);r=ch.r;g=r.g;origin=dict.fromkeys(r.small,0)
    fs={k:ch.row(k) for k in ('W30','W31','H30','H41','H42')}
    for k in ('W30','W31','H41','H42','H30'):fs['D'+k]=ch.E(fs[k])
    fs['DDW30']=ch.E(fs['DW30'])
    M={k:[v.derivative(i).subs(origin) for i in ('P','z','A','T')] for k,v in fs.items()}
    assert all(not v.subs(origin) for v in fs.values())
    u,v=M['W30'],M['W31'];det=r.red(u[0]*v[1]-u[1]*v[0])
    print('det',det.factor(),flush=True)
    L,V,c,d,F=s.symbols('L V c d F')
    def actual(k,ind):
        h=M[k];num=r.red(det*h[ind]+(h[0]*u[1]-h[1]*u[0])*v[ind]+(h[1]*v[0]-h[0]*v[1])*u[ind])
        return s.factor(expr(ch,num.subs({'F':0}))/expr(ch,det.subs({'F':0})))
    for k in fs:
        za,zt=actual(k,2),actual(k,3)
        # At delta=1, A=T c V x/(1) since dimensionless x=a/j=A/(cVT).
        x=s.symbols('x')
        row=s.factor(za*c*V*x+zt)
        print(k,'T coefficient',row,flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
