"""Signed growth at a clock pole. See signed.md."""
from fpoles import Sign
from full import build as more
from transfer import *
import sympy as sy
def signed():
    r,F=more()
    s=Sign()
    ff={k:s.change(r,v) for k,v in F.items()}
    for z in (0,1,2):
        wt=weights(1,1,0,x=0)
        wt.update(a=z+1,b=z+1,c=z+3,d=z+3,a3=z+5,b3=z+5,c3=z+5,d3=z+5)
        for i in range(10):wt['Q'+str(i)]=z-1+i
        for k,t in zip('QCMN',(2,3,4,5)):
            g=group(s,ff[k],wt)
            assert max(g)<=t+z,(k,z,max(g),t+z)
            if z==0:
                ff[k+'0']=g[t]
            elif z==1:
                ff[k+'1']=g[t+1]
    return s,ff

def normal(s,ff):
    J,G,H,w,v,A,D,R=s.get('J G U V v A D Z')
    s.d=dict(G=w+A/4,U=2*H,V=(2-v)*w,A=-v*A,D=-3*v*D,Z=2*R,v=s.g['P1'])
    for i in range(1,9):
        s.d['P'+str(i)]=s.g['P'+str(i+1)]
    p=s.one
    q=(G-H/4)/2
    # W is the oscillator sign I. It must cancel from the normalized equations.
    I=s.g['W']
    env=dict(a=A,d=J*D,b=-I*A,c=I*J*D,X=s.n*(J*(1-R)*s.L**2-I),a3=s.z,c3=s.z)
    for i in range(10):
        env['P'+str(i)]=p
        env['Q'+str(i)]=q
        p=s.D(p)+(i+1)*v*p
        q=s.D(q)+(i-1)*v*q
    out={}
    for k in 'QCMN':
        high=ff[k+'1']
        low=ff[k+'0']-high
        factor=dict(C=-J,M=s.k**2,A=s.n,B=s.n**2).get(k,s.one)
        direct=delta(s,high,'a3 b3 c3 d3')
        assert direct==((3*s.g['c3']-s.g['a3'])/5 if k=='N' else s.z)
        high=s.red(factor*high)
        low=s.red(factor*low*s.L**2)
        y=s.sub(high+H*low,**env)
        for i in 'W n k h L J'.split():
            assert not s.diff(y,i),(k,i)
        out[k]=y
        print(k,len(y),'terms in the coefficient forms')
    assert not out['Q']
    c=(G-H/4)*(s.d['v']+v**2+2*v)+w*(v-2)+A*(v+2)/4
    assert s.D(c)+2*v*c-D/2==out['C']
    for k,y in out.items():
        assert y==sum(s.diff(y,x)*s.g[x] for x in 'G U V A D'.split())
        assert not s.diff(s.diff(y,'Z'),'Z')
    return out

def report(s,F):
    v,H,L,w,A,D,R,h=s.get('v U G V A D Z m')
    C,M,N=[F[k] for k in 'CMN']
    zeros={'P'+str(i):s.z for i in range(1,7)}
    for k in 'CMN':
        print('Euler',k,s.sub(F[k],**zeros))
    test=s.sub(N,v=2*s.one/3,G=s.one,V=4*s.one/3,U=s.z,D=s.z,**zeros)
    print("m=2/3 N",test)
    assert test==-5504*A/405-4096*s.one/243
    # m=1 at infinity, after division by A. The first perturbation v_1
    # is multiplied by the enhanced column at order zero.
    for k in 'CMN':
        y=F[k]
        z=s.diff(y,'Z')
        f=s.sub(y,v=s.one,G=-s.one/4,U=s.z,V=s.z,Z=s.z,A=s.one,D=s.z,**zeros)
        d=s.sub(s.diff(z,'D'),v=s.one,**zeros)
        za=s.diff(z,'A')
        assert not s.sub(za,v=s.one,**zeros)
        df=s.sub(s.diff(za,'v')+sum((-h)**i*s.diff(za,'P'+str(i)) for i in range(1,6)),v=s.one,**zeros)
        print('m=1',k,f,d,df)
        if k=='M':
            assert df==2-h and f==12 and d==2
        if k=='N':
            assert not s.sub(df,m=2*s.one) and f-6*d
    # m=-2, W=AZ/12. Both C and M have zero in the L,H columns.
    for k in 'CMN':
        y=F[k]
        assert not s.sub(y,v=-2*s.one,V=A*R/12,D=s.z,**zeros)
        lo=s.diff(y,'G')/48+s.diff(y,'V')/12+s.diff(s.diff(y,'A'),'Z')
        df=s.sub(s.diff(lo,'v')+sum((-h)**i*s.diff(lo,'P'+str(i)) for i in range(1,6)),v=-2*s.one,**zeros)
        print('m=-2 with first',k,df)
        if k=='C':assert df==(h**2-2*h-16)/48
    # No critical oscillators, exact solutions and indicial factors.
    for m in (-2,-1,0):
        for k in 'CMN':
            y=F[k]
            for col in ['G','U']:
                f=s.diff(y,col)
                df=s.sub(s.diff(f,'v')+sum((-h)**i*s.diff(f,'P'+str(i)) for i in range(1,6)),v=m*s.one,**zeros)
                if k in 'CM':
                    print('indicial',m,k,col,sy.factor(sy.sympify(str(df))))
            env=dict(v=(m+2)*v-2,G=(H-1)/4,U=H,A=s.z,D=s.z,V=s.z)
            p=env['v']
            for i in range(1,7):
                p=s.diff(p,'v')*(2*v-2*v**2)
                env['P'+str(i)]=p
            p=s.sub(y,**env)
            assert not s.red(s.diff(p,'U')*v+s.sub(p,U=s.z))
        print('verified exponent',m)
    print('Signed identities passed.')


if __name__=='__main__':
    try:
        s,ff=signed()
        report(s,normal(s,ff))
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)



