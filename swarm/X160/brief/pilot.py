"""Signed leading rows and the first critical correction, in the notation of X152 U."""
import sys

sys.path.insert(0, "swarm/X152")
from fpoles import Sign
from modes import more
from transfer import group, weights
from signed import normal


def edge(s, label, edges):
    # Relative loss 1 at k^6. b=(S^2+n^2)B'/B, f and h are the
    # coefficients in p and q, and lam is the log derivative of rho.
    S,I,J,n,b,f,h,lam,z=s.get('s W J n Z G v m t')
    source=J*(S+I*n)
    p,q=s.one,source
    u,v=f,h*q
    env=dict(X=S,k=s.one,L=s.one,a=96*n,b=-96*I*n)
    for i in range(10):
        env['P'+str(i)] = p+z*u
        env['Q'+str(i)] = q+z*v
        u = -2*i*u + (i+1)*(lam+b-2*f+2*S)*p
        v = (8-2*i)*v + ((i-2)*(lam+b)+S+(6-2*i)*(f-S))*q
        p,q = -2*(i+1)*p,(6-2*i)*q
    u=s.sub(edges[0],**env)
    assert s.coeff(u,t=0)==0
    p=s.coeff(u,t=1)+s.coeff(s.sub(edges[1],**env),t=0)
    p=s.red(p*dict(Q=1,C=-J,M=1,N=1,A=n,B=n*n)[label])
    q,rem=divmod(p,source)
    assert not rem
    assert s.sub(q,G=-(lam+b)/2-13*S/4,v=lam+b+13*S/2)==0
    print(label, "order-one equation at k^6:",q)
    return q


def run():
    r,F=more()
    s=Sign()
    ff={}
    first={}
    for label,d in zip("QCMNAB",(2,3,4,5,6,8)):
        row=s.change(r,F[label])
        for gam in (0,1,2):
            w=weights(1,1,0,x=0)
            w.update(a=gam+1,b=gam+1,c=gam+3,d=gam+3,a3=gam+5,b3=gam+5,c3=gam+5,d3=gam+5)
            w.update({'Q'+str(i):gam-1+i for i in range(10)})
            m=group(s,row,w)
            assert max(m)==d+gam
            if gam < 2:
                ff[label+str(gam)] = m[d+gam]
            if gam == 0:
                edges=[]
                wt=weights(-2,6,1,x=0)
                wt.update({"Q"+str(i):6-2*i for i in range(10)})
                degree=dict(a=1,b=1,**{'Q'+str(i):1 for i in range(10)})
                for shift in (0,1):
                    # Compute the contribution without the explicitly separated
                    # second and third pairs. The first pair is still present.
                    low=s.sub(m[d-shift],c=s.z,d=s.z,a3=s.z,b3=s.z,c3=s.z,d3=s.z)
                    extra=group(s,low,wt)
                    assert max(extra)+2*d+(2 if label=="M" else 0)==4+2*shift
                    part=extra[max(extra)]
                    assert set(group(s,part,degree))=={1}
                    edges.append(part)
                first[label]=edge(s,label,edges)
        print(label, "weights at 0,1,2 and k-degrees 4,6 checked")
    q,c=first["Q"],first["C"]
    det=s.diff(q,'G')*s.diff(c,'v')-s.diff(q,'v')*s.diff(c,'G')
    print('Q,C determinant',det)
    assert det
    eq=normal(s,ff)
    J,I,Z,A,W,h,L,H,X,v=s.get('J W Z A V m G U X v')
    zeros={'P'+str(i):s.z for i in range(1,7)}
    for label in "CMN":
        f=eq[label]
        f0=s.sub(f,v=-2*s.one,**zeros)
        print(label,'at v=-2',f0)
        assert not s.sub(f0,V=A*Z/12,D=s.z)
        lin=s.diff(f,'G')/48+s.diff(f,'V')/12+s.diff(s.diff(f,'A'),'Z')
        ind=s.diff(lin,'v')+sum(h**i*s.diff(lin,'P'+str(i)) for i in range(1,6))
        ind=s.sub(ind,v=-2*s.one,**zeros)
        print(label,'at infinity, Euler exponent m',ind)
        if label=='C':
            assert ind==(h*h+2*h-16)/48 and f0==-s.g['D']/2
        if label=='M':
            assert s.diff(f0,'D')==2*Z-10
    for label in "AB":
        high=ff[label+'1']
        low=ff[label+'0']-high
        y=s.red(dict(A=s.n,B=s.n**2)[label]*(high+H*s.L**2*low))
        env=dict(a=A,d=s.z,b=-I*A,c=s.z,X=s.n*(J*(1-Z)*s.L**2-I),a3=s.z,c3=s.z,b3=s.z,d3=s.z)
        p=s.one
        q=(L-H/4)/2
        for i in range(10):
            env['P'+str(i)]=p
            env['Q'+str(i)]=q
            p=s.D(p)+(i+1)*v*p
            q=s.D(q)+(i-1)*v*q
        y=s.sub(y,**env)
        assert not s.sub(y,V=A*Z/12,v=-2*s.one,**zeros)
        assert not s.sub(y,A=s.z,V=s.z,U=s.z,v=-2*s.one,**zeros)
        for j in (0,1,2):
            env=dict(v=j*v-2,G=(H-1)/4,U=H,A=s.z,V=s.z)
            p=env['v']
            for i in range(1,7):
                p=s.diff(p,'v')*(2*v-2*v**2)
                env['P'+str(i)]=p
            p=s.sub(y,**env)
            assert s.diff(s.diff(p,'U'),'U')==0
            assert s.red(s.diff(p,'U')*v+s.sub(p,U=s.z))==0
        print(label,'leading row vanishes on all three families')
    print("Passed.")


if __name__=='__main__':
    try:
        run()
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(3)
