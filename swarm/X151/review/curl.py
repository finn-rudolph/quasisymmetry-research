"""Referee exporter. Binary forms dehomogenized at u=1, t=v/u.
Use Cartesian curl of the induced one-form for the terminal condition.
No lane code until comparison. Includes free jets and forced ellipses.
"""
from flint import fmpq_mpoly_ctx, fmpq, fmpq_mpoly
from pathlib import Path
from math import comb
import gc

profiles = ('b20 b11 b02 c30 c21 c12 c03 e40 e31 e22 e13 e04 '
            'g50 g41 g32 g23 g14 g05 I2 I4 I6 pp pp2 pp4 j2 j4').split()
here=Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0,str(here))

def export(a,cap=None):
    free = not a
    orbit = (['ki','ni','k','nu','x']+[f'{s}{i}' for s in 'PT' for i in range(9)]
              if free else 'w L omi k om A p2 q2 p4 q4'.split())
    if a=="general":
        assert cap==3
        orbit+=["ni","nu"]
    names=['t']+orbit+profiles
    ctx=fmpq_mpoly_ctx.get(names)
    g=dict(zip(names,ctx.gens()))
    one=ctx.constant(1)
    zero=ctx.constant(0)
    def get(seq):return (g[s] for s in seq.split())
    t,k,I,J,pp,p2,p4,sh,sh4=get('t k I2 I4 pp pp2 pp4 j2 j4')
    q=1+t*t
    if free:
        l,ni,n,x,p,T=get('ki ni nu x P0 T0')
        sigma=-x*ni
        tau=I+T-n*l*l
        vel={'k':k*(p-x),'ki':l*(x-p),'x':x*x+n*n*(1-l**4)+2*n*T*l*l}
        vel.update({f'{s}{i}':g[f'{s}{i+1}'] for s in 'PT' for i in range(8)})
        rel=[l*k-1,ni*n-1]
    else:
        w,l,oi,o,A=get('w L omi om A')
        n=g["nu"] if a=="general" else a*o
        ni=g["ni"] if a=="general" else oi/a
        sigma=w*oi*l
        tau=I+(o-n)*A-o*l*l
        vel={'w':o*o*(l**3-k),'k':w,'L':-l*l*w}
        rel=[w*w-o*o*(2*A-k*k-l*l),l*k-1,oi*o-1]
        if a=="general":rel.append(ni*n-1)
    def red(p):
        for f in rel:p=divmod(p,f)[1]
        return p
    def D(p):
        if free:
            assert all(p.degrees()[names.index(s)]<=0 for s in ['P8','T8'])
        return red(sum((p.derivative(names.index(s))*v for s,v in vel.items()),zero))
    def v(p):return p.derivative(0)
    def u(p,d):return d*p-t*v(p)
    def th(p,d):return v(p)-t*u(p,d)
    def coef(p,i):return p.derivative(0).subs({'t':0})/i if i==1 else (p.subs({'t':0}) if i==0 else coef(v(p),i-1)/i)
    assert not red(D(sigma)+n*(1+sigma*sigma+l**4)+2*l*l*(tau-I))
    # B*S*B=G+iota I. Use spectral projectors of the angular derivative
    # to split off the mean, and invert on each real harmonic separately.
    if cap is None:cap=4 if free else 5
    B=[one,one]
    for j,c in enumerate('bceg',2):
        B.append(sum((g[f'{c}{j-i}{i}']*t**i for i in range(j+1)),zero))
    B2=[sum((B[j]*B[i-j] for j in range(i+1)),zero) for i in range(cap+1)]
    G={0:one}
    ii={2:q*I,4:q*q*J,6:q**3*g['I6']}
    io={0:n,2:q*sh,4:q*q*sh4}
    pr={0:pp,2:p2*q,4:p4*q*q}
    S={}
    beta={}
    def mul(x,y,i):return red(sum((x[j]*y[i-j] for j in x if i-j in y),zero))
    for i in range(cap+1):
        S[i]=red(G.get(i,zero)+mul(ii,io,i)-sum((B2[j]*S[i-j] for j in range(1,i+1)),zero))
        if i>=cap:break
        forcing=red(mul(pr,S,i)+mul({j-2:h*j/q for j,h in ii.items()},io,i)
                    -sum((io[j]*th(beta[i-j],i-j) for j in io if 0<j<=i),zero))
        beta[i]=zero
        mean=forcing
        for mode in range(i,0,-2):
            f=forcing
            for b in range(i,-1,-2):
                if b!=mode:f=(th(th(f,i),i)+b*b*f)/(b*b-mode*mode)
            beta[i]-=red(ni*th(f,i)/mode**2)
            mean-=f
        if i%2:assert not mean
        else:
            assert not th(mean,i),(i,mean,forcing)
            G[i+2]=-mean*q/(i+2)
        assert not red(n*th(beta[i],i)+mean-forcing)
    if a and cap==5:
        # Use multiple-angle identities in cos(phi)=K-A, sin(phi)=-kw/o
        # with their common amplitude left in.
        b,c=k*k-A,-k*w*oi
        for m in (2,4):
            j=m*a//2
            h=sum((comb(j,i)*b**(j-i)*c**i*(-1)**(i//2) for i in range(0,j+1,2)),zero)
            r=sum((comb(j,i)*b**(j-i)*c**i*(-1)**(i//2) for i in range(1,j+1,2)),zero)
            P,Q=g['p'+str(m)],g['q'+str(m)]
            co,si=((1-t**4,2*t*q) if m==2 else (1-6*t*t+t**4,4*t-4*t**3))
            extra=red((P*h-Q*r)*co+(Q*h+P*r)*si)
            assert not red(D(extra)+n*th(extra,4))
            beta[4]+=extra
    vec={1:(l,k*(sigma+t),zero)}
    F={0:(zero,zero,one)}
    H={}
    def update(j):
        X,Y,Z=vec[j]
        F[j]=(red(D(X)+k*Z-tau*Y),red(D(Y)+tau*X),red(D(Z)-k*X))
        H[j]=tuple(red(z+sum((io[r]*th(vec[j-r][i],j-r) for r in io if r<j),zero))
                   for i,z in enumerate(F[j]))
    def dot(x,y):return red(sum((a*b for a,b in zip(x,y)),zero))
    def cross(x,y):return tuple(red(x[i-2]*y[i-1]-x[i-1]*y[i-2]) for i in range(3))
    def du(x,i):return tuple(u(f,i) for f in x)
    def dv(x):return tuple(v(f) for f in x)
    update(1)
    rows={}
    for d in range(2,cap+1):
        z=red((q*mul(beta,S,d-2)-sum(i*dot(vec[i],H[d-i]) for i in range(1,d)))/d)
        xnew=red(l*(2*D(z)+sum(io[i]*th(z if not i else vec[d-i][2],d-i) for i in io if i<d)
                       +sum(dot(F[i],H[d-i]) for i in range(1,d))-mul(G,S,d))/2)
        jac=zero
        for i in vec:
            for j in vec:
                if i+j<=d+1:
                    jac+=dot(cross(du(vec[i],i),dv(vec[j])),F[d+1-i-j])
        ynew=red(k*(S[d-1]-jac-k*(u(xnew,d)-sigma*v(xnew)))).integral(0)
        vec[d]=(xnew,ynew,z)
        update(d)
        # d(Dx.dx) projected at homogeneous degree d-1
        curl=th(mul(beta,S,d-1),d-1)
        for i in vec:
            j=d+1-i
            curl+=dot(du(H[i],i),dv(vec[j]))-dot(dv(H[i]),du(vec[j],j))
        source,rem=divmod(mul(ii,S,d+1),q)
        assert not rem
        R=red(curl/(d+1)-source)
        assert R.degrees()[0]<d
        c=[coef(R,i) for i in range(d)]
        for j in range(2,d):rows[f'C{d}{j}']=c[j]
        rows[f'Q{d}']=red((d-1)*n*c[0]+D(c[1])+2*(k*D(l)+n*sigma)*c[1])
        if d<cap:
            vec[d]=(xnew,red(ynew+c[1]*(d+1)*ni*l/(d*(d-1))),z)
            update(d)
    if free:
        # Assemble the six necessary rows independently by reading only
        # the printed differential multipliers, not the reduction code.
        cc={'Q':rows['Q2'],'C':rows['C32'],'M':rows['Q3']}
        for line in (here/'row_lifts.txt').read_text().splitlines():
            if line[:2] in ('CQ','MQ','MC'):
                name,h=line.split(' ',1)
                f=rows[{'Q':'Q2','C':'C32'}[name[1]]]
                for i in range(int(name[-1])):f=D(f)
                cc[name[0]]=red(cc[name[0]]+f*fmpq_mpoly(h,ctx))
        for s,tag,file in [('N','C43','43'),('A','C42','42'),('B','Q4','Q4')]:
            val=rows[tag]
            for line in (here/f'drop{file}.txt').read_text().splitlines():
                lab,h=line.split(' ',1)
                if lab=='jet':
                    j,h=h.split(' ',1)
                    lab='Q'+'1'*int(j)
                if lab[0] not in 'QCM' or lab[1:].strip('1'):continue
                f=cc[lab[0]]
                for i in lab[1:]:f=D(f)
                val=red(val-f*fmpq_mpoly(h,ctx))
            cc[s]=val
        rows.update(cc)
    return names,rows

def compare(a):
    names,mine=export(a)
    if a:
        from quartic_cert import forced
        r,test,_=forced(a)
    else:
        from speed import raw
        from pole7 import build
        r,test=raw(4)
        del test['H']
        test.update(build(True)[1])
    assert set(test)==set(mine)
    for name,f in mine.items():
        assert all(d<=0 or n in r.g for n,d in zip(names,f.degrees()))
        assert f.degrees()[0]<=0
        y=f.compose(*[r.g.get(i,r.zero) for i in names],ctx=r.ctx)
        assert y==test[name],(a,name,len(y),len(test[name]),len(y-test[name]))
        print(a,name,len(f),'equal',flush=True)
    print('all rows equal',a,flush=True)

if __name__=='__main__':
    import sys
    for a in map(int,sys.argv[1:] or [0,1,2]):
        compare(a)
        gc.collect()
