"""Transfer of the zero-place estimates of X151 D to the rank-one recurrence.
Uses free rows only. No division by a jet.
"""
from vcompare import *
from slow_red import reduce as slowreduce,fronts
from slow import weights
from zero_norm import coeff
import sympy as s
raw_names=['Q2','C32','Q3']
def zero_faces(src):
    r,A,B=src
    g=r.g
    kill=dict(I2=0,b11=0)
    def layer(v,weight,w):
        return group(r,v,**weight).get(w,r.zero)
    for n,w in zip(raw_names,[8,10,14]):
        print(n)
        weight=ws(1,2,2,2,2,k=-1)
        both={j+str(i):1 for j in 'Rq' for i in range(7)}
        pure={j+str(i):1 for j in 'q' for i in range(7)}
        for v in [A[n],B[n]]:
            D=group(r,v,**weight)
            assert max(D)==w and all(i%2==0 for i in D)
            for i in (w,w-2):
                z=D.get(i,r.zero)
                for j in 'Rq':
                    assert not z.subs({j+str(i):0 for i in range(7)})
            assert not D[w-4].subs({i:0 for i in both})
            assert not D[w-4].subs({i:0 for i in pure}|kill)
        diff=A[n]-B[n]
        assert not layer(diff,weight,w)
        v=diff.subs({i:0 for i in pure})
        f=layer(v,weight,w-4)
        assert not f,(n,len(f),f)
        f=layer(v.subs(kill),weight,w-6)
        assert not f,(n,len(f),f)
        print('leading, both signed factors, and independent through w-6 pass')
        for u,d in [(-1,2),(-1,4),(1,4)]:
            def adjusted(v):
                if d==2:return v
                if u==-1:v=v.subs(kill)
                return sub(r,v,x=g['x']+u*g['J']*g['ki']**2)
            # At u=-1 cut two only first two equations needed
            if d==2 and n=='Q3':continue
            h=adjusted(B[n]); z=adjusted(A[n])
            for a in [0,2,1]:
                wt=ws(1,2 if d==2 else (a if u==-1 else 0),2,a,-d,k=-1)
                m=w-4-d+a
                assert max(group(r,h,**wt))<=m,(n,a,d,m)
                if a==1:
                    f=layer(h-z,wt,m)
                    assert not f,(n,a,u,d,f)
            print('small residue',u,d,'pass')
def slow(src):
    a,A,B=src
    t=AxisRing(['J','ki','ni','k','nu','s']+[f'{m}{i}' for m in 'LV' for i in range(11)])
    g=t.g
    t.k,t.ki,t.nu,t.ni=[g[n] for n in 'k ki nu ni'.split()]
    J,h,k,L,V,z=g['J'],t.ki**2,t.k,g['L0'],g['V0'],g['s']
    t.rules=[J**2+1,k*t.ki-1]
    t.derivatives.update(k=k*L,ki=-t.ki*L)
    for m in 'LV':
        for i in range(10):t.derivatives[f'{m}{i}']=g[f'{m}{i+1}']
        t.last_jets.append(f'{m}10')
    def make(rows,extra):
        t.derivatives.update(s=z*z+extra+V)
        env=dict(x=J*h+z,P0=J*h+z+L,T0=h-J*(L+z)+k**2*V/2)
        for m in 'PT':
            for i in range(1,7):env[f'{m}{i}']=t.D(env[f'{m}{i-1}'])
        Q,C,M=[image(a,rows[n],t,env) for n in raw_names]
        F={1:t.red(g['V1']-J*k**2*Q/4)}
        for j in range(1,6):
            y=group(t,F[j],ki=1,k=-1)
            assert max(y)==0 and all(y[0].degrees()[t.idx[f'V{i}']]<=0 for i in range(j,11))
            F[j+1]=t.D(F[j])
        C=slowreduce(t,C,F,0)
        kill=dict(I2=0,b11=0)
        M=slowreduce(t,M.subs(kill),{i:h.subs(kill) for i,h in F.items()},2)
        return [Q,C],[Q.subs(kill),C.subs(kill),M]
    a0,a1=make(A,1)
    b0,b1=make(B,0)
    for e,v in [(0,0),(2,0),(2,4),(1,1),(1,2),(1,0)]:
        for f,h,w in zip(a0,b0,[2+e+v,3*e+v]):
            z,q=fronts(t,h,e,v)
            assert z==w
            if e==1:
                d=fronts(t,f,e,v)[1]-q
                assert not d,(e,v,d)
        print('slow',e,v,'pass')
    for e in [0,2,1]:
        for f,h,w in zip(a1,b1,[2,2*e,2+3*e]):
            z,q=fronts(t,h,e,-e)
            assert z==w,(z,w)
            if e==1:
                d=fronts(t,f,e,-e)[1]-q
                assert not d,(e,d)
        print('slow decay',e,'pass')
def finite(src,S):
    r,A,F=src
    t,B,H=S
    J=s.I
    k,u,v,Z=s.symbols('k u v Z')
    # x=p~X, T~AX and DX~X^2. 
    L=dict(x=1,k=k,ki=1/k)
    for i in range(7):
        L['P'+str(i)]=s.factorial(i)
        L['T'+str(i)]=s.factorial(i)*Z
    for n in 'CN':
        z,f=extreme(r,F[n],ws(0,1,1,1,1,k=0),1)
        y=coeff(r,f,L)
        print('x~p',n,z,y)
        if n=='C':assert z==5 and s.expand(y+9*Z*(Z**2+1))==0
        else:assert z==7 and y.subs(Z,0)==-384
    m,I,B,d=s.symbols('m I2 b11 d')
    # Signed p~X at finite curvature.
    L.update(J=J,b20=(2-d)/4)
    for i in range(7):
        L['R'+str(i)]=2*s.factorial(i)
        L['q'+str(i)]=s.rf(-1,i)*v/2
    for i,n in enumerate('QCMN'):
        z,f=extreme(t,H[n],ws(1,1,1,1,-1,k=0),1)
        assert z==2+i
        y=s.expand(coeff(t,f,L)).subs(I**2,m+3*J*B)
        print('finite signed',n,s.factor(y))
        at=s.cancel(y.subs({m:185*k**2/228,v:-10*k**2/57,d:s.Rational(1,19)}))
        assert at==(924*k**2/19 if n=='N' else 0)
    for w in [0,1]:
        # x bounded, p pole exponent u > 0. G~v*(k-k0)^w.
        # signed weights R=u,q=-u-w, D=u+1.
        f=H['C']
        def maxval(a,k0):
            return extreme(t,f,ws(1,0,a+k0,a,-a-w*k0,k=0),1)
        assert (maxval(0,1)[0],maxval(1,0)[0])==(3-w,3)
        z,f=maxval(1,1)
        assert z==6-w
        E=dict(J=J,k=k,ki=1/k)
        for j,c,d in [('R',u,2),('q',-u-w,v/2)]:
            for i in range(7):
                E[j+str(i)]=d
                d*=-(c+i*(u+1))*k
        y=s.factor(coeff(t,f,E).subs(v,-k/2 if w else v))
        print('bounded x',w,z,y)
        assert y==(-2*J*k**3*u*v*(u+1)**2 if w==0 else J*k**4*u*(u+1)*(2*u+1)/2)
if __name__=='__main__':
    U=twin()
    S=sign(U)
    zero_faces(S)
    slow(U)
    finite(U,S)
    print('ZERO_PASS')
