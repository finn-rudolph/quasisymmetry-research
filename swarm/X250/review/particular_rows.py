"""Contrast general particular rows at F with the core packed rows.
swarm/sw run X250 swarm/X250/review/particular_rows.py
"""
import sys
from math import factorial
from flint import fmpq
from clock_rows import names, tables
sys.path.insert(0,'swarm/X162')
import cartesian as c

def packed(rows):
    base={}
    idx=[c.names.index(nm) for nm in names]
    for key,pol in rows.items():
        terms={}
        for e,val in pol.items():
            if any(e[19:25]):continue
            v=[0]*len(c.names)
            for u,i in zip(e,idx):v[i]=u
            terms[tuple(v)]=fmpq(val.numerator,val.denominator)
        base[key]=c.ring.from_dict(terms)
    return base

def check():
    bare=packed(tables())
    full=c.reduced(c.raw(plateau=False),width=4)
    k,h,n,i,x,P,T=c.k,c.ki,c.n,c.ni,c.x,c.p,c.y0
    j,b,I=[c.g[a] for a in ('j2','c03','I2')]
    # ParticularAlgC, ParticularAlgCubicQ, ParticularAlgMCheck, RowLiftMultM.
    tilt=k*k*x*x*i*i
    corr=-36*k*k*x*b+6*(k*k+3*h*h+3*tilt)*j
    qcorr=6*n*((12*h*h*P-6*k*k*x-12*i*x*T)*b+(5*k*k-h*h+4*i*T-tilt)*j)
    m1=n-7*h**4*n-2*i*x*P+8*h*h*T+2*h*h*I
    m2=i*x
    assert bare['Q']==full['Q']
    assert c.red(24*bare['C']+corr)==24*full['C']
    assert c.red(12*bare['M']+qcorr+m1*corr+m2*c.D(corr))==12*full['M']
    print('Q, corrected C, corrected M agree at scales 3,24,12')
    diff=full['N']-bare['N']
    assert diff and not diff.subs(dict(j2=0,c03=0))
    print('unrestricted N minus zero-mode jet_N_0 / 360:',len(diff),'terms')
    # Fast-frame test: how early can these corrections enter z^7 N?
    # The explicit k exponent is even. X and U have zero constant term.
    coeff={}
    z,A,t=c.u,c.x,c.y0
    low=c.zero
    for e,v in diff.to_dict().items():
        d={key:int(deg) for key,deg in zip(c.names,e) if deg}
        power=d.pop('k',0)-d.pop('ki',0)
        assert power%2==0
        o=7-power
        for key,deg in d.items():
            if key.startswith('P'):o-=(1+int(key[1:]))*deg
            if key.startswith('T'):o-=int(key[1:])*deg
        coeff[o]=coeff.get(o,0)+1
        assert o>=3
        if o>4:continue
        # After V1=0 and the order-two Riccati and C pivots,
        # x=A+z*(-n^2-A^2)+..., T0=t+O(z^2).
        # z^(l+1) P_l=l!+z*A*[l=0]+O(z^2), z^l T_l=O(z^2) for l>0.
        term=c.one*v*fmpq(-4)**(power//2)*z**o
        for key,deg in d.items():
            if key=='x':y=A-z*(n*n+A*A)
            elif key.startswith('P'):y=1+z*A if key=='P0' else factorial(int(key[1:]))
            elif key.startswith('T'):y=t if key=='T0' else c.zero
            else:y=c.g[key]
            term*=y**deg
        low+=term
    print('monomial order lower bounds',sorted(coeff.items()))
    low=c.red(low%z**5)
    cube=c.red(low.derivative('u').derivative('u').derivative('u').subs({'u':0})/6)
    want=-48*n**3*b-fmpq(16,5)*n*A*j
    assert not (c.red(n*(cube-want))%(n*n+2*A*A))
    print('correction to N3 after specialization (x=A)',want)
    print('correction to N4 (x=A, T0=t)',(low-z**3*cube)//z**4)

if __name__=='__main__':
    check()
