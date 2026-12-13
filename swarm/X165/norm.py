"""Compare forced polar formulas with the unforced X153 principal charts.

Uses X152's real polar exporter for the changes and the full polar
equations. X153 hnormal.py supplies the old unforced moving solutions.
"""
import sys
import traceback
import sympy as sy

sys.path.insert(0,'swarm/X152')
import rates


def split(r,f):
    out = {}
    for p,m in f.to_dict().items():
        i = {k:a for k,a in zip(r.names,p) if a}
        # Fundamental scale c=1/rho, m=1/G, y=k^2*m, ell=1/k^2.
        # p,Y,A,W,X all have weight 1, W1 has weight 2.
        assert not i.get('G',0)
        e = sum(i.get(k,0) for k in ['X','p','Y','A','W'])+2*i.get('W1',0)
        b = i.get('Gi',0)
        d = i.get('k',0)-i.get('L',0)
        assert not d%2
        cls = (e,b,d//2)
        out.setdefault(cls,{})[p] = m
    return {key:r.R.from_dict(t) for key,t in out.items()}


def compact(r,deltas):
    p,v,X,A,W,S,gi,k,a,ni=r.get('p Y X A W W1 Gi k a h')
    for name,level in [('A',2),('H',3),('R',4)]:
        top=r.z
        at_boundary=r.z
        force=deltas[name]
        loose=split(r,force)
        for (e,b,d),f in loose.items():
            c=level-e
            assert c>=0 and b>=0
            # Every change vanishes on c=m=0. For the vertical
            # family the c=0 part has at least a factor m*(X,p,Y).
            assert c+b>0
            if c==0:
                assert b>=1 and not f.subs({'X':0,'p':0,'Y':0})
            # Angular family has m=c^2/(1+v^2).
            assert c+2*b>=2
            # Tilt chart extends to ell=0 by c^2=ell*y*(u^2+v^2).
            shift=max(0,d-b)
            assert c>=2*shift
            c1=c-2*shift
            y=b+shift
            ell=b-d+shift
            assert min(c1,y,ell)>=0
            if c1+y==1:
                assert name=='R' and c1==0 and y==1 and shift==0 and ell==0
                top+=f
            if c1==0 and ell==0:
                assert name=='R' and not f.subs({'a':0})
                at_boundary+=f
        print('compact',name,'terms',len(force),'weight groups',len(loose),
              'terms at c=ell=0 before normalization',len(at_boundary))
        if name=='R':
            goal=(v*p*X**2/2+v*X*(A**2+W**2)+2*p**2*X*W+p*X**2*W/2
                   -2*p*X*A*W-p*X*S)
            assert top==a*ni*k**2*gi*goal
            print('linear change with y=k^2/G',goal)
            u=sy.Symbol('u')
            h=-u/(1+4*u)
            j=sy.I
            b=j*(h+2*u)
            s=j*(u/2+h/2+2*u*h-2*h**2-4*u**2)
            mp={'Y':-j*u,'p':u,'X':1,'A':h,'W':b,'W1':s}
            value=sy.factor(sum(sy.Rational(str(q))*sy.prod(mp[k]**i for k,i in
                   zip(r.names,mon) if i) for mon,q in goal.to_dict().items()))
            assert value==12*j*u**3
            print('on H1',value)


def top(r,f,wts):
    high=max(sum(t*wts.get(k,0) for t,k in zip(m,r.names)) for m in f.to_dict())
    part=r.R.from_dict({m:q for m,q in f.to_dict().items()
        if sum(t*wts.get(k,0) for t,k in zip(m,r.names))==high})
    return high,part


def degree(r,Q3):
    # X degree of W is at most two. If W has degree two, DW
    # first has degree <=4, then <=3. Finally W has degree <=1.
    p,v,X,A,W,S,gi,k,n,L,G=r.get('p Y X A W W1 Gi k n L G')
    d0=2-4*r.g['b20']+2*r.g['b02']-r.g['pp']
    for h,goal in [(4,4*G*L**2*S**2),(3,G*L**2*(4*v*W**3-8*n*L**2*W**3
            -7*X**2*W**2-16*X*A*W**2-4*X*W*S+4*S**2)+d0*X**2*W**2/2)]:
        w,q=top(r,Q3,dict(X=1,A=1,W=2,W1=h))
        print('weight (1,1,2,%d)'%h,'Q3',w,q)
        assert q==r.red(goal) and w==2*h
    w,q=top(r,r.d['W1'],dict(X=1,A=1,W=1,W1=2))
    print('weight (1,1,1,2) DH',w,q)
    assert w==3 and q==r.red((d0*k**2*gi*X**2/4-5*X**2/2-6*X*A)*W
                                      -(5*X/2+4*A)*S)
    # A is bounded at clock infinity in the last algebraic-norm test.
    # W=O(clock), DW=O(clock^2).
    w,q=top(r,Q3,dict(a=1,b=1,c=2,d=2,W=1,W1=2))
    print('clock test Q3',w,q)
    assert w==4 and q==4*G*L**2*S**2


def transfer():
    # X153's verifier works on five unforced pivot columns. Show that
    # propagating the extra y coefficient in R produces the same span.
    sys.path.insert(0,'swarm/X153')
    import hnormal as hn
    q=hn.Normal()
    q.prepare(1,1,True)
    mat=q.matrix(list(q.iterate(7)))
    assert q.cols==['a','b','s','v','y','K','c']
    piv=mat[:,[0,1,2,3,5]]
    u=sy.Symbol('u')
    a=-u/(1+4*u)
    r=12*sy.I*u**3
    vals=[]
    for _ in range(8):
        vals.append(r.subs(u,1))
        r=sy.cancel(-u*(1+2*u)*r.diff(u)+2*(u-1-a)*r)
    extra=sy.Matrix(vals)
    inv=piv[:5,:].inv()
    print('pivot determinant',piv[:5,:].det())
    for test in [mat,extra]:
        assert (test-piv*inv*test[:5,:]).applyfunc(sy.expand).is_zero_matrix
    print('additional y column in fixed span',list(inv*extra[:5,:]))
    # Compare unforced polar equations with X151's exporter. Their
    # normal forms may differ, so reduce in X152 after substitution.
    import polar
    r0,old=polar.derive()
    a,d=rates.build()
    off={k:a.z for k in ['a','b','c','d']}
    alias=dict(T='Y',x='X',b='W',b1='W1',a='A',gi='Gi',nu='n',ni='h',ki='L')
    mp=[a.z if k in ('c03','j2') else a.g.get(alias.get(k,k),a.z) for k in r0.names]
    for name,f in zip('ABR',[a.d['A'],a.d['W1'],d]):
        poly=old[name]
        assert all(j<=0 or alias.get(k,k) in a.g or k in ['j2','c03']
                   for k,j in zip(r0.names,poly.degrees()))
        err=a.red(poly.compose(*mp)-a.sub(f,**off))
        assert not err,(name,str(err)[:600])
    print('unforced comparison passed')



def angular_solve(r):
    # 3Q2=8G(DA - solved_DA). Use unused derivative symbols for partials.
    X,p,Y,A,W,G,gi,k,L,n,B,I,a,b = r.get('X p Y A W G Gi k L n b11 I2 a b')
    U,V,J,K0,J2 = r.get('A1 A2 A3 A4 A5')
    K=k*k
    N=n*L**2
    first=U*(p-X)+J
    ang=r.red(gi*first/2)
    second=V*(p-X)**2+2*K0*(p-X)+J2+U*(ang*p-W*Y-r.d['X'])
    row=r.red(4*second-4*gi*first**2-8*G*r.sub(r.d['A'],A=ang))
    den=(4*U+2*K)*Y+4*N*G
    d0=2-4*r.g['b20']+2*r.g['b02']-r.g['pp']
    gamma=4*V-2*U+d0*K
    linp=-8*V+6*U-4*G+4*I**2-6*K-(2*U+K)*U*gi
    linear=linp*p+12*B*Y+6*n*K*B-8*K0-2*J
    rem=r.red(row+den*W-gamma*X**2-linear*X-2*(p*a+n*b))
    assert not any(r.diff(rem,key) for key in ['W','X','a','b','c','d'])
    assert rem.degrees()[r.idx['p']]<=2
    print('3Q2 angular solve and tilt coefficients passed')
def main():
    r,q=rates.build()
    off={k:r.z for k in ['a','b','c','d']}
    rows={'A':r.d['A'],'H':r.d['W1'],'R':r.red(q*r.g['Gi']*r.k**2)}
    delta={k:v-r.sub(v,**off) for k,v in rows.items()}
    compact(r,delta)
    degree(r,q)
    angular_solve(r)
    transfer()
    print('PASS')


if __name__=='__main__':
    try:main()
    except Exception: traceback.print_exc();raise SystemExit(3)
