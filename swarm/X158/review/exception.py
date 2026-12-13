"""Independent Cartesian row check of the exceptional pole and matching end.
Use ordinary velocity jets, before any angular equation is solved.
"""
from swarm.X152.review import disk
from transfer import reduced,lower
from math import comb
import sympy as s

j=s.I
n,V,Z,A,e,b02,b20,b11,H=s.symbols('n V Z A e b02 b20 b11 H')
P=s.symbols('p:8')
T=s.symbols('t:8')
h,y,x,c=s.symbols('h y x c')
t=s.Symbol('t')


def faces():
    r,raw=disk.derive()  # checks all subtractions on Cartesian free jets
    X,p=r.get('X P0')
    raw['H']=r.red(raw['Q3']+2*X*r.h*(r.D(raw['C32'])-2*p*raw['C32']))
    full=reduced(r,raw)
    full['N']=lower(r,full,raw['C43'])
    # K=V/u^2, X=jn(Z u^2/V-e), a=A V/u^3, b=-je a,
    # D^i(p,jT)=(P_i,T_i)/u^(i+1). Extract powers -2..1, checking cancellation.
    env={f'P{i}':v for i,v in enumerate(P)}
    env.update({f'T{i}':-j*v for i,v in enumerate(T)})
    env.update(h=1/n,a=A*V,b=-j*e*A*V)
    rows={}
    for d,lab in enumerate('QCMN',2):
        f=r.sub(full[lab],**dict.fromkeys('c d a3 b3 c3 d3'.split(),r.z))
        parts={}
        for m,v in f.to_dict().items():
            g={key:power for key,power in zip(r.names,m) if power}
            k=g.pop('k',0)-g.pop('L',0)
            assert k%2==0
            degree=k//2-int(lab!='M')
            mX=g.pop('X',0)
            u=d-k+2*int(lab!='M')-3*(g.get('a',0)+g.get('b',0))
            u-=sum((1+int(z[1:]))*i for z,i in g.items() if z[0] in 'PT')
            if u>1:continue
            coef=s.Rational(str(v))*(-j if lab=='C' else 1)*V**degree
            coef*=s.prod(env.get(a,s.Symbol(a))**b for a,b in g.items())
            for i in range(mX+1):
                if u+2*i>1:break
                parts.setdefault(u+2*i,[]).append(coef*(j*n)**mX*comb(mX,i)*(-e)**(mX-i)*(Z/V)**i)
        def clean(expr):
            f=s.expand(expr)
            return s.expand((f.subs(e,1)+f.subs(e,-1))/2+e*(f.subs(e,1)-f.subs(e,-1))/2)
        terms={i:clean(s.Add(*a)) for i,a in parts.items()}
        assert all(not val for i,val in terms.items() if i<0)
        rows[lab]=[terms.get(i,s.S.Zero) for i in range(2)]
        print('free Cartesian layers',lab,[len(s.Add.make_args(a)) for a in rows[lab]])
    return rows


def vary(f,base,change):
    return s.cancel(f.xreplace(base)),s.cancel(sum(f.diff(k).xreplace(base)*v for k,v in change.items()))


def polar(rows):
    # On W=0, Y=-8+y*k^-h determines B=2Y+8a and q=3a+E log B.
    # Only three amplitudes remain: y, c (variation of Z/t), x (of t^-2).
    da=-h*y/16
    dB=2*y+8*da
    dq=3*da+h*dB/8
    dv=da-dq
    dr=dq-3*x
    mat=[(h-1)*c+2*dr,(h-6)*x]
    base={V:-8*(1-t*t),A:s.S.One,Z:-2*t,b02:b20-3}
    change={V:y*(1-t*t),A:-(dB-y)/8,Z:c*t}
    # Gamma=1/4 and reality.
    base[b11]=s.S.Zero
    p,r,dp,dr0=s.S.One,s.S.One,0,0
    for i in range(len(P)):
        base[P[i]],base[T[i]]=p,t*r
        change[P[i]],change[T[i]]=dp,t*dr0
        dp=(-h-2*(i+1))*dp+(i+1)*dv*p
        dr0=(3-h-2*(i+1))*dr0+(dr+(i+1)*dv)*r
        p,r=-2*(i+1)*p,(3-2*(i+1))*r
    for key,power in zip('QCMN',(0,1,2,2)):
        # Normalize by Y. C and N are tested without reducing by any
        # already imposed angular evolution, including its derivatives.
        f=rows[key][0]
        g,dg=vary(f/t**power,base,change)
        print('pole leading',key,s.factor(g))
        assert not g.has(e) and not dg.has(e)
        assert s.limit(g,t,s.oo)==0
        response=s.factor(s.limit(dg,t,s.oo)+x*s.limit(t**2*g,t,s.oo))
        # x has eigenvalue -6. Quotient out multiples of the exact
        # second indicial relation, including all free profile terms.
        response=s.factor(response.subs(x,0)+x*response.diff(x).subs(h,6))
        print('pole response',key,response)
        assert response.free_symbols<={x,y,c,h}
        mat.append(response)
    M=s.Matrix(mat).jacobian([y,c,x])
    from itertools import combinations
    minors=[s.factor(M[list(ix),:].det()) for ix in combinations(range(len(mat)),3)]
    gcd=s.gcd_list(minors)
    print('indicial gcd',gcd)
    assert gcd==1


def correction(rows):
    u,p,q,d=s.symbols('u p q d')
    # Compare symbols on arbitrary Euler powers. No elimination of T jets.
    mu=s.Symbol('mu')
    b={A:s.Integer(2),Z:s.S.One,b02:b20-s.Rational(3,2),b11:s.S.Zero}
    move={Z:d}
    f,g,r=s.S.One,p,q
    for i in range(len(P)):
        b[P[i]]=b[T[i]]=f
        move[P[i]]=g
        move[T[i]]=g-V*r
        # u has weight two irrespective of the trial exponent for p and q.
        g=(mu-2*(i+1))*g+(2-mu)*u*s.diff(g,u)-(i+1)*(2*p+j*e*n*u)*f
        r=(mu+4-2*i)*r
        f=-2*(i+1)*f
    res={}
    for key,(top,sub) in rows.items():
        g,dg=vary(top,b,move)
        assert not g,(key,g)
        res[key]=s.expand(dg+u*sub.xreplace(b))
    L=s.expand(3*res['Q']/2)
    assert s.expand(L-(mu-2)*p-4*(mu**2-4)*q)==0
    assert s.expand((mu-10)*L-4*res['C']-8*mu*(mu-2)*(mu+2)*q
                    -(mu+6)*(mu+4)*V*q)==0
    print('Euler symbols agree for every exponent',L)
    # Restrict to residual velocity and position changes of weight two.
    M,N=[s.expand(res[key].subs({q:0,mu:2})) for key in 'MN']
    print('degree-four joint response',M.coeff(V),N.coeff(V))
    assert M.coeff(V)==p-j*e*n*u and N.coeff(V)==-4*p/5+2*j*e*n*u/3
    assert M.subs({p:0,u:0})==-24*d
    print('incompatible velocity multipliers')


if __name__=='__main__':
    rows=faces()
    correction(rows)
    polar(rows)
