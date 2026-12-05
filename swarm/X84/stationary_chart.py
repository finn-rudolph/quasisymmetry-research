"""Frozen-speed field at one stationary position. Units are c,d and V=e Dd.
The raw monomial table retains exact powers of T=t, L=e/t, A=e x, and jets
e^j D^j. Handle F=(4-o)A^2/T separately in C3 and H32.
"""
from collections import defaultdict
from functools import lru_cache
from tie_balance import Ring, native, PROFILE, Q

# Native t-normalization shift of the referee's raw Frenet rows. The entries
# below are (power of t, total jet order) of the pure-jet fast face.
TOP={'C3':(1,2),'W11':(1,3),'H30':(2,4),'H31':(1,4),'H32':(1,3),'H33':(1,4),
     'W30':(2,5),'W31':(2,5),'H40':(3,6),'H41':(2,6),'H42':(2,6),'H43':(2,6),'H44':(2,6)}

@lru_cache(None)
def table(engine, name):
    names,rr=native(engine)
    i0,j0=TOP[name]
    if engine=='review' and name not in ('C3','H30','H40'):
        i0+=1
    out=[]
    for m,co in rr[name].terms():
        fac = tuple((n,p) for n,p in zip(names,m) if p and n not in ('t','x'))
        j = sum(int(n[1:])*p for n,p in fac if n[0] in ('s','y','c','d') and n[1:].isdigit())
        a = m[names.index('x')]
        l = j0-j-a
        h = m[names.index('t')]-i0+l
        assert l>=0 and h>=-1
        out.append((int(h),int(l),int(a),fac,co))
    return out


class Chart:
    def __init__(self,engine,order,shape='conic'):
        self.engine,self.shape=engine,shape
        units=['c','d','V']
        names=[v for n in units for v in (n,'i'+n)]+['P','z','A','L','F','T','o','kappa']+PROFILE
        small=['P','z','A','L','T']+(['F'] if shape=='conic' else [])
        self.r=r=Ring(names,units,small,order)
        g=r.g
        c,d,V,P,z,A,L,F,T=(g[s] for s in ('c','d','V','P','z','A','L','F','T'))
        eps=T*L
        s,h=c+d,g['hF']+2*g['b']*T*(c-d)-g['b']**2*T**2
        self.profile={s:g[s] for s in PROFILE}
        self.profile['omF']=g['o']
        self.field={}
        self.put('c',P)
        self.put('d',V)
        self.put('P',z)
        self.put('V',r.zero)
        self.put('z',r.zero)
        self.put('T',2*T*(eps*s-A))
        self.put('L',2*L*(A-eps*s))
        self.put('A',-A**2+eps**2*h)
        self.put('F',-2*eps*s*F+2*(4-g['o'])*A*T*L**2*h)
        self.put('V',-self.row('C3')*g['ic']/8)
        self.put('z',-self.row('W11')*g['id']/32)
        assert not self.row('C3') and not self.row('W11')
        self.jets=self.make_jets()

    def put(self,key,val):
        r=self.r
        self.field[key]=r.red(val)
        if key in r.units:
            self.field['i'+key]=r.red(-self.field[key]*r.g['i'+key]**2)

    def E(self,f):
        r=self.r
        return r.red(sum((f.derivative(k)*v for k,v in self.field.items() if v),r.zero))

    def make_jets(self):
        jets=dict(self.profile)
        for a in ('c','d'):
            p=self.r.g[a]
            for j in range(7):
                jets[a+str(j)]=p
                p=self.E(p)
        for j in range(7):
            c,d=jets['c'+str(j)],jets['d'+str(j)]
            suf=str(j) if j else ''
            jets['s'+suf],jets['y'+suf]=c+d,c-d
        return jets

    def row(self,name):
        r=self.r
        jets=getattr(self,'jets',None) or self.make_jets()
        g=r.g
        out=r.zero
        for h,l,a,fac,co in table(self.engine,name):
            if h<0:
                assert h==-1
                if name in ('C3','H32','H30','H40'):
                    continue
                raise AssertionError((name,h,l,a))
            if h+l+a>r.order:
                continue
            mon=co*g['T']**h*g['L']**l*g['A']**a
            for v,i in fac:
                for _ in range(i):
                    mon=r.red(mon*jets[v])
            out+=mon
        if name=='C3':
            out+=g['F']
        if name=='H32':
            out+=2*g['F']*jets['s1']
        if name=='H30':
            # At o!=4, kappa=(2*lFG+o*omG)/(4-o); at o=4 this
            # regularized term is omitted and H30 needs a separate account.
            out-=Q(4,3)*g['kappa']*g['L']*g['A']*g['F']
        if name=='H40':
            # The only omitted Laurent term, a profile times L^2 A^4/T,
            # is not used in tests involving this regular part unless stated.
            pass
        return r.red(out)


def hom(r,f,deg):
    return r.K.from_dict({e:a for e,a in f.terms() if sum(e[i] for i in r.sidx)==deg})


def eliminate_z(chart,keys):
    r=chart.r
    g=r.g
    rows={k:chart.row(k) for k in dict.fromkeys(['W31',*keys])}
    pivot=rows['W31'].derivative('z').subs(dict.fromkeys(r.small,0))
    print('z pivot',pivot,flush=True)
    inv=r.invert_monomial(pivot)
    z0=r.zero
    for i in range(1,r.order+1):
        f=r.positive_sub(rows['W31'],{'z':z0})
        z0-=r.red(hom(r,f,i)*inv)
    res={k:r.positive_sub(f,{'z':z0}) for k,f in rows.items()}
    assert not res['W31']
    res['tangency']=r.positive_sub(chart.E(g['z']-z0),{'z':z0})
    return z0,res


def main(engine,order):
    ch=Chart(engine,order);r=ch.r
    keys=['C3','H30','W30','H31','H32','H33','H41','H42','H43','H44']
    z,res=eliminate_z(ch,keys)
    def show(k,f):
        for i in range(1,order+1):
            h=hom(r,f,i)
            if h:print(k,i,h.factor() if len(h)<70 else str(len(h))+' terms',flush=True)
    show('z',z)
    for k,v in res.items():show(k,v)
    print('complete',flush=True)


if __name__=='__main__':
    import sys
    main(sys.argv[1],int(sys.argv[2]))
