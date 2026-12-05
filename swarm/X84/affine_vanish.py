"""The effective affine W and degree-four rows have no terms A, T or A^2, for all speeds and rates."""
from stationary_chart import Chart,table
from tie_balance import Ring,PROFILE,Q

class Free(Chart):
    def __init__(self,engine,order=2,pure=False):
        self.engine=engine
        self.pure=pure
        units=['c','d']
        names=['c','ic','d','id','U','V','L','n','z','A','T','omF']+PROFILE
        self.r=r=Ring(names,units,['n','z','A','T'],order)
        g=r.g;c,d,U,V,L,n,z,A,T=(g[k] for k in ('c','d','U','V','L','n','z','A','T'))
        self.profile={k:g[k] for k in ['omF',*PROFILE]}
        self.F=F=L*(U+V)-16*U*V+n
        if pure:T=r.zero
        h=g['hF']+2*g['b']*T*(c-d)-g['b']**2*T**2;e=T*L
        self.field={}
        self.put('c',U);self.put('d',V);self.put('U',z);self.put('V',r.zero);self.put('z',r.zero)
        self.put('L',2*L*(A-e*(c+d)));self.put('A',-A**2+e**2*h);self.put('T',2*T*(e*(c+d)-A))
        dF=-2*e*(c+d)*F+2*(4-g['omF'])*A*e*L*h
        def field_n():
            self.put('n',dF-self.field['L']*(U+V)-L*(z+self.field['V'])+16*(z*V+U*self.field['V']))
        field_n()
        self.put('V',-self.row('C3')*g['ic']/8);field_n()
        self.put('z',-self.row('W11')*g['id']/32)
        assert not self.row('C3') and not self.row('W11')
        self.jets=self.make_jets()
    def row(self,key):
        r=self.r;g=r.g;out=r.zero
        jets=getattr(self,'jets',None) or self.make_jets()
        for h,l,a,fac,co in table(self.engine,key):
            if h<0:continue
            if h and getattr(self,'pure',False):continue
            if h+a>r.order:continue
            t=co*g['T']**h*g['L']**l*g['A']**a
            for n,p in fac:
                for _ in range(p):t=r.red(t*jets[n])
            out+=t
        if key=='C3':out+=self.F
        if key=='H32':out+=2*self.F*jets['s1']
        return r.red(out)

def certify(engine):
    ch=Free(engine);r=ch.r;g=r.g
    zero={k:0 for k in r.small}
    fs={k:ch.row(k) for k in ('W30','W31','H30','H41','H42')}
    for k in ('W30','W31','H41','H42'):fs['D'+k]=ch.E(fs[k])
    M={k:[v.derivative(i).subs(zero) for i in ('n','z','A','T')] for k,v in fs.items()}
    assert all(not v.subs(zero) for v in fs.values())
    u,v=M['W30'],M['W31'];det=r.red(u[0]*v[1]-u[1]*v[0])
    print('normal determinant',det.factor(),flush=True)
    def reducecol(k,y):
        h=M[k]
        return r.red(det*y[k]+(h[0]*u[1]-h[1]*u[0])*y['W31']+(h[1]*v[0]-h[0]*v[1])*y['W30'])
    for k in fs:assert not reducecol(k,{n:x[2] for n,x in M.items()}),k
    for k in fs:
        if k!='H30':assert not reducecol(k,{n:x[3] for n,x in M.items()}),k
    n=r.red(u[1]*v[2]-v[1]*u[2]);z=r.red(v[0]*u[2]-u[0]*v[2])
    tvars=['n','z','A']
    # Remove the common Laurent monomial and the common rate factor before squaring.
    terms=[n,z,det]
    m=r.g['c']**max(v.degrees()[r.names.index('ic')] for v in terms)*r.g['d']**max(v.degrees()[r.names.index('id')] for v in terms)
    terms=[r.red(m*v) for v in terms];common=terms[0].gcd(terms[1]).gcd(terms[2])
    direction=[v//common for v in terms]
    second={k:r.red(sum((v.derivative(i).derivative(j).subs(zero)*t*b/2 for i,t in zip(tvars,direction)
                          for j,b in zip(tvars,direction)),r.zero)) for k,v in fs.items() if k!='H30'}
    for k in second:assert not reducecol(k,second),k
    print('identically zero at all L,U,V: regular H30 at A; H41,H42,DW30,DW31,DH41,DH42 at A,T,A^2',flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    certify(sys.argv[1])
