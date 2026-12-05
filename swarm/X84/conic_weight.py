"""Weighted stationary-affine chart. E=eD holds the speed e constant in jet calculations.
Give (P,A,L,F) weight 1, z and e weight 2, T weight 0. Use TL=e, TF=(4-o)A^2,
eF=(4-o)LA^2 in every product; the normal-form reductions never lower weight.
"""
from collections import defaultdict
from functools import lru_cache
from math import comb
from stationary_chart import Chart,table
from tie_balance import Ring, PROFILE, Q


class Weighted(Ring):
    def __init__(self,order):
        units=['c','d','V']
        names=[v for n in units for v in (n,'i'+n)]+['P','z','A','L','F','T','e','o','kappa']+PROFILE
        super().__init__(names,units,['P','z','A','L','F','e'],order)
        self.weights=dict(zip(self.sidx,(1,2,1,1,1,2)))
        self.index={n:names.index(n) for n in names}

    def weight(self,e):
        return sum(e[i]*w for i,w in self.weights.items())

    def hom(self,f,deg):
        return self.K.from_dict({e:a for e,a in f.terms() if self.weight(e)==deg})

    def red(self,f):
        data=defaultdict(lambda:Q(0))
        T,L,A,F,e,o=(self.index[s] for s in ('T','L','A','F','e','o'))
        for ex,val in f.terms():
            if self.weight(ex)>self.order:
                continue
            m=list(ex)
            k=min(m[T],m[L]);m[T]-=k;m[L]-=k;m[e]+=k
            k=min(m[T],m[F]);m[T]-=k;m[F]-=k;m[A]+=2*k
            j=min(m[e],m[F]);m[e]-=j;m[F]-=j;m[A]+=2*j;m[L]+=j
            if self.weight(m)>self.order:
                continue
            for i,n in self.pairs:
                p=min(m[i],m[n]);m[i]-=p;m[n]-=p
            for u in range(k+j+1):
                mm=m.copy();mm[o]+=u
                data[tuple(mm)]+=val*comb(k+j,u)*4**(k+j-u)*(-1)**u
        return self.K.from_dict(data)


class Stationary(Chart):
    def __init__(self,engine,order):
        self.reflected=engine=='reflected'
        self.engine='review' if self.reflected else engine
        self.r=r=Weighted(order)
        g=r.g
        c,d,V,P,z,A,L,F,T,e=(g[s] for s in ('c','d','V','P','z','A','L','F','T','e'))
        self.profile={s:g[s] for s in PROFILE};self.profile['omF']=g['o']
        h=g['hF']+2*g['b']*T*((d-c) if self.reflected else (c-d))-g['b']**2*T**2
        self.field={}
        self.put('c',P)
        self.put('d',V)
        self.put('P',z)
        self.put('V',r.zero)
        self.put('z',r.zero)
        self.put('T',2*T*(e*(c+d)-A))
        self.put('L',2*L*(A-e*(c+d)))
        self.put('A',-A**2+e**2*h)
        self.put('F',-2*e*(c+d)*F+2*(4-g['o'])*A*e*L*h)
        self.put('V',-self.row('C3')*g['ic']/8)
        self.put('z',-self.row('W11')*g['id']/32)
        assert all(r.weight(ex)>=r.weights[r.index[k]] for k in r.small if k in self.field for ex,_ in self.field[k].terms())
        assert not self.row('C3') and not self.row('W11')
        self.jets=self.make_jets()

    def make_jets(self):
        jets=super().make_jets()
        if self.reflected:
            for i in range(7):
                c,d='c'+str(i),'d'+str(i)
                jets[c],jets[d]=jets[d],jets[c]
                y='y'+(str(i) if i else '')
                jets[y]=-jets[y]
        return jets

    def row(self,name):
        r=self.r;g=r.g
        jets=getattr(self,'jets',None) or self.make_jets()
        out=r.zero
        for h,l,a,fac,co in table(self.engine,name):
            if h<0:
                assert name in ('C3','H32','H30','H40')
                continue
            k=min(h,l)
            if 2*k+l-k+a>r.order:
                continue
            mon=co*g['e']**k*g['T']**(h-k)*g['L']**(l-k)*g['A']**a
            for v,i in fac:
                for _ in range(i):
                    mon=r.red(mon*jets[v])
            out+=mon
        if name=='C3':out+=g['F']
        if name=='H32':out+=2*g['F']*jets['s1']
        if name=='H30':out-=Q(4,3)*g['kappa']*g['L']*g['A']*g['F']
        if self.reflected and name in ('W11','W30','H31','H33','H41','H43'):
            out=-out
        return r.red(out)


def solve(ch,keys):
    r=ch.r
    fs={k:ch.row(k) for k in dict.fromkeys(['W31',*keys])}
    pivot=r.hom(fs['W31'].derivative('z'),0)
    print('z pivot',pivot,flush=True)
    inv=r.invert_monomial(pivot)
    z0=r.zero
    for j in range(2,r.order+1):
        v=r.positive_sub(fs['W31'],{'z':z0})
        z0-=r.red(r.hom(v,j)*inv)
    out={k:r.positive_sub(v,{'z':z0}) for k,v in fs.items()}
    out['tangent']=r.positive_sub(ch.E(r.g['z']-z0),{'z':z0})
    assert not out['W31']
    return z0,out


def main(engine,order):
    ch=Stationary(engine,order);r=ch.r
    keys=['H30','W30','H31','H32','H33','H41','H42','H43','H44']
    z,out=solve(ch,keys)
    for key,f in {'z':z,**out}.items():
        for i in range(2,order+1):
            h=r.hom(f,i)
            if h:
                print(key,i,'terms',len(h),'at T=0',h.subs({'T':0}).factor() if len(h)<165 else 'large',flush=True)
    print('complete',flush=True)


if __name__=='__main__':
    import sys
    main(sys.argv[1],int(sys.argv[2]))
