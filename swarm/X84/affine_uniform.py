"""Two transverse orders of the full affine forced tie for arbitrary L=e/t.

Freeze e during differential substitutions, q^2=t, X=e*x/q, U=eDc, V=eDd,
n=(4-omF)X^2-L(U+V)+16UV, z=e^2D^2c. L is retained as a coefficient.
The two engines provide independently constructed ordinary Frenet rows.
"""
from stationary_chart import Chart,table
from tie_balance import Ring,PROFILE,Q


class Uniform(Chart):
    def __init__(self,engine):
        self.engine=engine
        units=['c','d','U','V','X']
        names=[v for n in units for v in (n,'i'+n)]+['L','q','n','z']+PROFILE
        self.r=r=Ring(names,units,['q','n','z'],2)
        g=r.g
        c,d,U,V,X,L,q,n,z=(g[k] for k in ('c','d','U','V','X','L','q','n','z'))
        F=n+L*(U+V)-16*U*V
        h=g['hF']+2*g['b']*q**2*(c-d)-g['b']**2*q**4
        self.profile={k:g[k] for k in PROFILE}
        self.profile['omF']=4-F*g['iX']**2
        self.field={}
        self.put('q',q*(q**2*L*(c+d)-q*X))
        self.put('L',2*L*(q*X-q**2*L*(c+d)))
        self.put('X',-q**2*L*(c+d)*X+q**3*L**2*h)
        self.put('c',U);self.put('d',V);self.put('U',z)
        self.put('V',r.zero);self.put('z',r.zero)
        def update_n():
            self.put('n',2*F*self.field['X']*g['iX']-self.field['L']*(U+V)-
                     L*(z+self.field['V'])+16*(V*z+U*self.field['V']))
        update_n()
        self.put('V',-self.row('C3')*g['ic']/8)
        update_n()
        self.put('z',-self.row('W11')*g['id']/32)
        assert not self.row('C3') and not self.row('W11')
        assert not self.E(self.profile['omF'])
        self.jets=self.make_jets()

    def row(self,name):
        r=self.r;g=r.g
        jets=getattr(self,'jets',None) or self.make_jets()
        out=r.zero
        for h,l,a,fac,co in table(self.engine,name):
            degree=2*h+a
            assert degree>=0
            if degree>r.order:continue
            mon=co*g['q']**degree*g['L']**l*g['X']**a
            for v,j in fac:
                for _ in range(j):mon=r.red(mon*jets[v])
            out+=mon
        return r.red(out)


def main(engine):
    ch=Uniform(engine);r=ch.r;g=r.g
    q,X,L=g['q'],g['X'],g['L']
    W=ch.row('W30');N=ch.row('W31');H=ch.row('H30')
    K=2*g['lFG']+ch.profile['omF']*g['omG']
    H=r.red(H+Q(4,3)*K*q*L*X**3)
    orig=dict.fromkeys(['q','n','z'],0)
    rows=[W,N,H]
    assert all(not f.subs(orig) for f in rows)
    (a,b,u),(c,d,v),(h,j,w)=[[f.derivative(k).subs(orig) for k in ('n','z','q')] for f in rows]
    det=r.red(a*d-b*c)
    n1=r.red(b*v-d*u)
    z1=r.red(c*u-a*v)
    assert not r.red(h*n1+j*z1+w*det)
    print('regular first-order augmented determinant zero identically in L',flush=True)
    print('normal minor',det.factor(),flush=True)
    at=lambda f:f.subs({'L':0})
    inv=r.invert_monomial(at(det))
    disp={'n':r.red(q*at(n1)*inv),'z':r.red(q*at(z1)*inv)}
    q2=[r.degree_coeff(r.positive_sub(at(f),disp),2,'q') for f in rows]
    n2=r.red((at(b)*q2[1]-at(d)*q2[0])*inv)
    z2=r.red((at(c)*q2[0]-at(a)*q2[1])*inv)
    result=r.red(q2[2]+at(h)*n2+at(j)*z2)
    print('regular H30 / q^2 at L=0 after normal elimination',result,flush=True)
    assert result==-Q(1400,27)*g['U']*g['V']*X**2
    print('complete',flush=True)


if __name__=='__main__':
    import sys
    main(sys.argv[1])
