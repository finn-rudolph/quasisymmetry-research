"""A common fixed profile and a common valuation on the stationary-affine conic.

At t=q^N, p=2, Nm=(3N-1)/2 write E=t^2 D, X=t^m x, V=t^2 Dd, P=t^2 Dc,
z=t^4 D^2c. The profile is hF=-1, beta=1, all other profiles zero.
Compute W31's normal graph, then H30's two simple transverse rates.
Re-evaluate the original rows with the induced derivation on each graph.
"""
from tie_balance import Ring,Q
from stationary_chart import Chart,table,hom

ALL=('C3','W11','H30','H31','H32','H33','W30','W31','H40','H41','H42','H43','H44')


def pure_conic(engine,N):
    """At q=0 the Hensel graph is exact for arbitrary P, including nonzero P."""
    r=Ring(['c','ic','d','V','P'],['c'],[],0)
    c,ic,d,V,P=r.K.gens()
    field=[P,-ic**2*P,V,-2*P*V*ic-d*P**2*ic**2,P**2*ic]
    def E(y):
        return r.red(sum((y.derivative(i)*v for i,v in enumerate(field)),r.zero))
    jets={}
    for a,y in [('c',c),('d',d)]:
        for j in range(7):
            jets[a+str(j)]=y
            y=E(y)
    for j in range(7):
        suffix=str(j) if j else ''
        cj,dj=jets['c'+str(j)],jets['d'+str(j)]
        jets['s'+suffix],jets['y'+suffix]=cj+dj,cj-dj
    for key in ALL:
        out=r.zero
        for h,l,a,fac,co in table(engine,key):
            if N*(h+l)+(N+1)//2*a:continue
            mon=r.K.constant(co)
            for v,i in fac:
                assert v in jets
                mon=r.red(mon*jets[v]**i)
            out+=mon
        assert not r.red(out),key
    print('q=0 full conic for arbitrary P: all 13 rows zero, z=P^2/c',flush=True)


class Fixed(Chart):
    def __init__(self,engine,order,N):
        self.engine=engine
        self.order=order
        self.N=N
        assert N>=3 and N%2
        m0=(3*N-1)//2
        self.alpha=2*N-m0
        r=self.r=Ring(['c','ic','d','id','V','iV','X','iX','q','P','z','w'],
                      ['c','d','V','X'],['q','P','z','z'],order)
        g=r.g
        q,P,z,X,c,d,V=(g[s] for s in ('q','P','z','X','c','d','V'))
        self.profile={'b':r.one,'hF':-r.one}
        self.log=r.red(4*(q**(2*N)*(c+d)-q**self.alpha*X))
        self.field={}
        self.put('q',q*self.log/(2*N))
        self.put('X',-(1+Q(2*m0,N))*q**self.alpha*X**2+Q(2*m0,N)*q**(2*N)*(c+d)*X+
                 q**(2*N+m0)*(-1+2*q**N*(c-d)-q**(2*N)))
        self.put('c',P)
        self.put('d',V)
        self.put('P',z+self.log*P)
        self.put('V',self.log*V)
        self.put('z',2*self.log*z)
        self.put('V',self.field['V']-self.row('C3')*g['ic']/8)
        self.put('z',self.field['z']-self.row('W11')*g['id']/32)
        assert all(sum(ex[i] for i in r.sidx)>=n for k,n in [('P',1),('z',2),('q',1)] for ex,v in self.field[k].terms())
        assert not self.row('C3') and not self.row('W11')
        self.jets=self.make_jets()

    def make_jets(self):
        r=self.r
        jets=dict(self.profile)
        for a in ('c','d'):
            p=r.g[a]
            for j in range(7):
                jets[a+str(j)]=p
                p=r.red(self.E(p)-j*self.log*p)
        for j in range(7):
            c,d=jets['c'+str(j)],jets['d'+str(j)]
            suf=str(j) if j else ''
            jets['s'+suf],jets['y'+suf]=c+d,c-d
        return jets

    def row(self,key):
        jets=getattr(self,'jets',None) or self.make_jets()
        r=self.r;g=r.g
        out=r.zero
        for h,l,a,fac,co in table(self.engine,key):
            weight=self.N*(h+l)+self.alpha*a
            assert weight>=0
            if weight>r.order or any(v not in jets for v,i in fac):
                continue
            mon=co*g['q']**weight*g['X']**a
            for v,i in fac:
                for _ in range(i):
                    mon=r.red(mon*jets[v])
            out+=mon
        return r.red(out)


def solve_graph(ch):
    r=ch.r;g=r.g;q=g['q']
    pure_conic(ch.engine,ch.N)
    f=ch.row('W31')
    piv=f.derivative('z').subs({'z':0,'P':0,'q':0})
    print('W31 z pivot',piv,flush=True)
    assert piv==-192*g['id']**2*g['V']**3
    inv=r.invert_monomial(piv)
    zz=r.zero
    for k in range(2,r.order+1):
        zz-=r.red(inv*hom(r,r.positive_sub(f,{'z':zz}),k))
    assert not r.positive_sub(f,{'z':zz})
    z2=r.degree_coeff(r.positive_sub(zz,{'P':q*g['w']}),2,'q')
    assert z2==r.red(g['ic']*g['w']*(g['w']+g['X']**2*g['iV']/4))
    print('z/q^2 leading',z2.factor(),flush=True)
    hh=r.positive_sub(ch.row('H30'),{'z':zz})
    hw=r.positive_sub(hh,{'P':q*g['w']})
    for k in range(3):assert not r.degree_coeff(hw,k,'q')
    leading=r.degree_coeff(hw,3,'q')
    assert leading==r.red(-Q(4,3)*g['X']**2*g['ic']**2*g['w']*(4*g['w']+g['X']**2*g['iV']))
    print('H30/q^3',leading.factor(),flush=True)
    roots=(r.zero,-g['X']**2*g['iV']/4)
    data=[]
    for root in roots:
        assert not r.red(leading.compose(*[root if k=='w' else v for k,v in g.items()]))
        deriv=r.red(leading.derivative('w').compose(*[root if k=='w' else v for k,v in g.items()]))
        inv=r.invert_monomial(deriv)
        determinant=r.red(piv*deriv)
        assert determinant==(-1 if root else 1)*256*g['ic']**2*g['id']**2*g['V']**2*g['X']**4
        print('divided normal determinant at w =',root,':',determinant,flush=True)
        pp=q*root
        for j in range(4,r.order+1):
            err=r.degree_coeff(r.positive_sub(hh,{'P':pp}),j,'q')
            pp-=r.red(q**(j-2)*err*inv)
        assert not r.positive_sub(hh,{'P':pp})
        z=r.positive_sub(zz,{'P':pp})
        data.append((root,pp,z))
    return data


def main(engine,order,N):
    ch=Fixed(engine,order,N);r=ch.r;g=r.g
    bases=solve_graph(ch)
    original_field=ch.field.copy()
    for index,(root,pp,zz) in enumerate(bases):
        ch.field=original_field.copy()
        vals={'P':pp,'z':zz}
        restricted={k:r.positive_sub(v,vals) for k,v in ch.field.items()}
        ch.field={k:v for k,v in restricted.items() if k not in ('P','z')}
        ch.jets=ch.make_jets()
        print('branch',index,'P/q =',root,flush=True)
        for k,p in [('P',pp),('z',zz),('EV',ch.field['V'])]:
            print(k,'through q^3',[str(r.degree_coeff(p,i,'q')) for i in range(4)],flush=True)
        for k in ALL:
            f=ch.row(k)
            nz=next((i for i in range(order+1) if r.degree_coeff(f,i,'q')),None)
            if N==3 and order==7 and k=='C3':
                assert nz==4 and r.degree_coeff(f,4,'q')==(-112 if index==0 else Q(700,9))*g['c']*g['d']*g['X']**2
            print(k,'first order',nz,'coefficient',r.degree_coeff(f,nz,'q') if nz is not None and len(r.degree_coeff(f,nz,'q'))<12 else '',flush=True)
        for k,y in vals.items():
            f=r.red(restricted[k]-ch.E(y))
            nz=next((i for i in range(order+1) if r.degree_coeff(f,i,'q')),None)
            print('tangency',k,'first order',nz,flush=True)
    print('complete',flush=True)


if __name__=='__main__':
    import sys
    main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
