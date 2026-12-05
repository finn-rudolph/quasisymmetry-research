"""The first two centre/speed orders, with F retained, on the stationary-quadratic root.
Before evaluation E=eD freezes e, T=(4-o)A^2/F. F is an indeterminate unit here.
C3,W11 solve the two missing ordinary jets and W30,W31 solve the normal displacements.
"""
from stationary_chart import Chart,table
from tie_balance import Ring,PROFILE,Q

class Axial(Chart):
    def __init__(self,engine,order,free_l=False):
        self.engine=engine;self.free_l=free_l
        units=['c','d','V','F','b4']
        names=[v for k in units for v in (k,'i'+k)]+['P','z','A','L']+PROFILE
        self.r=r=Ring(names,units,['P','z','A']+([] if free_l else ['L']),order)
        g=r.g;c,d,V,F,b4,P,z,A,L=[g[k] for k in ('c','d','V','F','b4','P','z','A','L')]
        self.profile={k:g[k] for k in PROFILE};self.profile['omF']=4+b4
        T=-b4*A**2*g['iF'];e=T*L
        h=g['hF']+2*g['b']*T*(c-d)-g['b']**2*T**2
        self.field={}
        self.put('c',P);self.put('d',V);self.put('P',z)
        self.put('V',r.zero);self.put('z',r.zero)
        self.put('L',2*L*(A-e*(c+d)))
        self.put('A',-A**2+e**2*h)
        self.put('F',-2*e*(c+d)*F-2*b4*A*T*L**2*h)
        self.put('V',-self.row('C3')*g['ic']/8)
        self.put('z',-self.row('W11')*g['id']/32)
        assert not self.row('C3') and not self.row('W11')
        self.jets=self.make_jets()
    def row(self,key):
        r=self.r;g=r.g;out=r.zero
        jets=getattr(self,'jets',None) or self.make_jets()
        for h,l,a,fac,co in table(self.engine,key):
            aw=2*h+a
            assert aw>=0
            if aw+(0 if self.free_l else l)>r.order:continue
            scalar=(-g['b4']*g['iF'])**h if h>=0 else (-g['ib4']*g['F'])**(-h)
            y=r.red(co*scalar*g['A']**aw*g['L']**l)
            for v,i in fac:
                for _ in range(i):y=r.red(y*jets[v])
            out+=y
        return r.red(out)

def factor(r,y):
    # Clear inverse variables for a conventional Laurent factorization.
    fac=r.one
    for var in r.units:
        if y:fac*=r.g[var]**max(0,int(y.degrees()[r.names.index('i'+var)]))
    return (r.red(y*fac).factor(),fac) if y else 0

def coeffs(engine):
    ch=Axial(engine,2);r=ch.r;g=r.g
    keys=['W30','W31','H30','H40','H41','H42']
    rows={k:ch.row(k) for k in keys}
    # Difference combinations with derivatives will be considered on the exact graph.
    orig=dict.fromkeys(r.small,0)
    cols={k:[y.derivative(n).subs(orig) for n in ('P','z')] for k,y in rows.items()}
    first={'P':-Q(3,2)*g['c']*g['A'],'z':r.zero}
    sub={k:r.positive_sub(y,first) for k,y in rows.items()}
    for k,y in sub.items():
        assert all(sum(e[i] for i in r.sidx)>=2 for e,b in y.terms()),k
    x,y=cols['W30'];z,t=cols['W31']
    det=r.red(x*t-y*z)
    def eliminate(key,target):
        m,n=cols[key]
        U,V=target['W30'],target['W31']
        return r.red(det*target[key]+m*(y*V-t*U)+n*(z*U-x*V))
    out={}
    print('normal minor',factor(r,det),flush=True)
    for key in keys[2:]:
        whole=eliminate(key,sub)
        ua=r.degree_coeff(whole.subs({'L':0}),2,'A')
        ul=r.degree_coeff(r.degree_coeff(whole,1,'L'),1,'A')
        assert whole==r.red(ua*g['A']**2+ul*g['A']*g['L'])
        print(key,'A^2',factor(r,ua),'AL',factor(r,ul),flush=True)
        out[key]=ua,ul
    return ch,det,out

def base_models(engine):
    # Pure L,F exact models; P=L-dependent on the affine component.
    from conic_split import ALL
    import sympy as sp
    # Axial residuals in both solving and output rows at A=P=z=0, keeping symbolic L,F.
    ch=Axial(engine,1,True);r=ch.r
    for k in ALL:assert not ch.row(k).subs({'P':0,'z':0,'A':0}),k
    g=r.g
    print('exact axial model for all F,L, EV=',ch.field['V'].subs({'P':0,'z':0,'A':0}),flush=True)
    # Pure-L affine model has only its two first ordinary jets nonzero.
    u=sp.symbols('u');v,ell,ff=sp.symbols('v ell ff')
    cc,dd=sp.symbols('cc dd')
    for k in ALL:
        expr=0
        for h,l,a,fac,co in table(engine,k):
            if 2*h+a:continue
            jet={'c0':cc,'d0':dd,'c1':u,'d1':v,'s':cc+dd,'y':cc-dd,'s1':u+v,'y1':u-v}
            # Terms h=-1, a=2 have aggregate F, normalized as in Axial.row.
            jet['omF']=0
            val=sp.Rational(int(co.p),int(co.q))*ell**l*(ff/4 if h==-1 else 1)
            for n,power in fac:val*=jet.get(n,0)**power
            expr+=val
        assert sp.cancel(expr.subs(ff,ell*(u+v)-16*u*v))==0,k
    print('exact affine model for all F,L, 16PV=L(P+V)-F',flush=True)

if __name__=='__main__':
    import sys
    base_models(sys.argv[1])
    coeffs(sys.argv[1])
    print('complete',flush=True)
