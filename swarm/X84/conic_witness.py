"""Construct finite jets in Q(c,d)[q]/q^6, then evaluate the raw rows directly.
N=5, t=q^5, p=2, m=7/5. E=q^10 D. c and d are independent indeterminates.
"""
from collections import defaultdict
from tie_balance import Ring,Q,native
from conic_split import Fixed,solve_graph,ALL


class Base:
    def __init__(self,order=5):
        self.r=Ring(['c','ic','d','id','q'],['c','d'],['q'],order)
        self.c,self.ic,self.d,self.id,self.q=self.r.K.gens()

    def inverse(self,p):
        r=self.r
        assert r.degree_coeff(p,0,'q')==r.one
        s=r.one
        for _ in range(r.order):
            s=r.red(1+(1-p)*s)
        assert r.red(p*s)==r.one
        return s

    def transport(self,p,X,V):
        r=self.r
        basis={'c':self.c,'ic':self.ic,'d':self.d,'id':self.id,'q':self.q,
               'X':X,'iX':self.inverse(X),'V':V,'iV':self.inverse(V)}
        names=p.context().names()
        out=r.zero
        for ex,coeff in p.terms():
            mon=r.K.constant(coeff)
            for i,k in enumerate(ex):
                if k:
                    v=basis[names[i]]
                    for _ in range(k):mon=r.red(mon*v)
            out+=mon
        return r.red(out)

    def field(self,f,X,V,P):
        r=self.r
        eq=r.red(Q(2,5)*self.q*(self.q**10*(self.c+self.d)-self.q**3*X))
        return r.red(eq*f.derivative('q')+P*(f.derivative('c')-self.ic**2*f.derivative('ic'))+
                     V*(f.derivative('d')-self.id**2*f.derivative('id')))

    def integrate_d(self,f):
        r=self.r
        terms={}
        for ex,co in f.terms():
            k=ex[2]-ex[3]
            assert k!=-1,'a logarithm would leave the rational residue field'
            m=list(ex)
            m[2]=max(k+1,0);m[3]=max(-k-1,0)
            terms[tuple(m)]=co/(k+1)
        result=r.K.from_dict(terms)
        assert r.red(result.derivative('d')-self.id**2*result.derivative('id'))==f
        return result

    def integrate_graph(self,ch,pp,zz):
        r=self.r
        circ={'P':pp,'z':zz}
        rhs=[ch.r.positive_sub(ch.field[k],circ) for k in ['X','V']]
        X=V=r.one
        for k in range(1,r.order+1):
            P=self.transport(pp,X,V)
            corrections=[self.integrate_d(r.degree_coeff(self.transport(f,X,V)-self.field(v,X,V,P),k,'q'))
                         for f,v in zip(rhs,[X,V])]
            X+=self.q**k*corrections[0]
            V+=self.q**k*corrections[1]
        P=self.transport(pp,X,V)
        assert all(not r.red(self.transport(f,X,V)-self.field(v,X,V,P)) for f,v in zip(rhs,[X,V]))
        return X,V,P


def check_raw(base,engine,X,V,P):
    r=base.r;c,d,q=base.c,base.d,base.q
    df=lambda f:base.field(f,X,V,P)
    dlog=4*(q**10*(c+d)-q**3*X)
    assert r.red(df(c)-P)==r.red(df(d)-V)==r.zero
    assert not r.red(df(X)+Q(19,5)*q**3*X**2-Q(14,5)*q**10*(c+d)*X-
                     q**17*(-1+2*q**5*(c-d)-q**10))
    jets={'hF':-r.one,'b':r.one}
    for a,v in [('c',c),('d',d)]:
        for k in range(7):
            jets[a+str(k)]=v
            v=r.red(df(v)-k*dlog*v)
    for k in range(7):
        cj,dj=jets['c'+str(k)],jets['d'+str(k)]
        suffix=str(k) if k else ''
        jets['s'+suffix]=cj+dj;jets['y'+suffix]=cj-dj
    names,rows=native(engine)
    order=r.order
    for key in ALL:
        parts=[]
        for ex,co in rows[key].terms():
            mon={v:e for v,e in zip(names,ex) if e}
            a=mon.pop('x',0);i=mon.pop('t',0)
            j=sum(int(n[1:])*v for n,v in mon.items() if n[0] in 'cdsy' and n[1:].isdigit())
            parts.append((5*i-7*a-10*j,a,mon,co))
        low=min(w for w,a,m,b in parts)
        out=r.zero
        for w,a,mon,co in parts:
            if w-low>order or any(k not in jets for k in mon):continue
            # No surviving beta-dependent coefficient enters these orders.
            assert 'b' not in mon,(key,w-low,mon)
            v=r.red(co*q**(w-low)*X**a)
            for k,i in mon.items():
                for _ in range(i):v=r.red(v*jets[k])
            out+=v
        assert not r.red(out),(key,out)
    return len(ALL)


def main(engine):
    ch=Fixed(engine,7,5)
    branches=solve_graph(ch)
    base=Base()
    for branch,(root,pp,zz) in enumerate(branches):
        X,V,P=base.integrate_graph(ch,pp,zz)
        p_order=3 if branch==0 else 1
        assert all(not base.r.degree_coeff(P,k,'q') for k in range(p_order))
        assert base.r.degree_coeff(P,p_order,'q')==(-Q(3,2)*base.c if branch==0 else -base.r.one/4)
        print('branch',branch,'E0=d/dd','X0=V0=1',flush=True)
        for name,val in [('X',X),('V',V),('P',P)]:
            for k in range(6):
                a=base.r.degree_coeff(val,k,'q')
                if a:print(name,k,a,flush=True)
        count=check_raw(base,engine,X,V,P)
        print(count,'complete normalized rows zero modulo q^6; scaled slope zero modulo q^6',flush=True)
    print('complete',flush=True)


if __name__=='__main__':
    import sys
    main(sys.argv[1])
