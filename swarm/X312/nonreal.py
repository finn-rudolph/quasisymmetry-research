"""Two leading harmonics suffice at a nonreal phase in 25 O.

First derive them from X162 at one end. Compare to the full Laurent pullback
of X152. Certify the obstruction over Q with three six-row determinants.
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/nonreal.py
"""
import sys
import traceback
from functools import lru_cache
from flint import fmpq_mpoly_ctx
from weight import raw,red,names,D,g as gen,reduced
from sinusoid import get,resultant,strip
from angular import data,sym


def rows(real=False):
    tab=raw(top=4)
    x,n,h,k=(gen[j] for j in ('x','nu','ni','k'))
    q=tab['Q2']
    c=red(tab['C32']-k**2*h*(D(D(q))+x*D(q)-5*(x*x+n*n)*q)/8)
    if real:
        r=reduced(tab,width=4)
        assert r['Q']==q and r['C']==c
        return dict(Q=q,C=c,M=r['M'])
    return dict(Q=q,C=c)


def ends(real=False):
    r=fmpq_mpoly_ctx.get("z w g t R D H W O C I J".split())
    u,_,g,t,R,d,H,_,_,c12,I,j=r.gens()
    one,zero=r.constant(1),r.constant(0)
    if real:
        v,m,W,d0=t,R,r.gens()[7],d
        H,t,d=1+4*m,g,d0+3*g
        S=g*(1-2*v)
    else:
        S=R*g*t
    U=g+2*(g+S)*u+(2*S*(H+1)+g+t)*u**2+2*(t+S)*H*u**3+t*H**2*u**4
    X=-j*(g+2*S*u+(t-g)*u**2-2*S*H*u**3-t*H**2*u**4)
    P=j*((g-S)+(g-t)*u-(t-S)*H*u**2)
    Z=-((g+t)*u+S*(1+H*u**2))*U-X*P
    N=4*(S**2-g*t)*(H-1)**2
    if real:
        pp=-(12*(2*g-1)*(g+1)*(1-v)+(45*g+9)*d0+106*g*g-34*g+4-36*(g+1)*W)/18
    else:
        W=(-17*(g+t)-55+12*S+45*d+6*R)/36
        pp=(-17*g*t+2-6*S-9*d+36*W+6*R*(g+t))/18
    b02=(d-3*(g+t)/2-pp)/2
    b20=b02+3*(g+t)/2+one/2
    aa=lambda v: -2*(-v**2+(2*S-2*d)*v+S)
    bb=lambda v: -v*((2*v-1)*d-v)/2
    # value = numerator * u^m * n^b / U^a
    env=dict(nu=(one,0,1,0),ni=(one,0,-1,0),x=(X,0,1,1),
             I2=(W,0,-1,0),I4=(I,0,-1,0),
             a=(j*(aa(g)-aa(t)*H*u**2),-1,-1,0),
             b=(aa(g)+aa(t)*H*u**2,-1,-1,0),
             c=(j*(bb(g)-bb(t)*H**2*u**4),-2,-1,0),
             d=(bb(g)+bb(t)*H**2*u**4,-2,-1,0))
    for label,q in dict(b20=b20,b02=b02,b11=3*j*(g-t)/2,pp=pp,c12=c12,
                         c30=c12+(29*(g**2+t**2)+4*(g+t)+1)/6,
                         c21=j*(29*(g**2-t**2)+4*(g-t))/6,c03=zero).items():
        env[label]=(q,0,0,0)
    order=5 if real else 4
    def mod(f):return (f%(u**order))%(j**2+1)
    def step(v,s,b):return mod(-j*((u*v.derivative(0)+s*v)*U-b*v*u*U.derivative(0)))
    P,Z=mod(P),mod(Z)
    for i in range(5):
        env["P"+str(i)]=(P,1,i+1,i+1)
        env["T"+str(i)]=(Z,-1,i-1,i+1)
        P=step(P,1,i+1)
        Z=step(Z,-1,i+1)

    ans={}
    for label,f in rows(real).items():
        l=3 if label=="C" else 2
        depth=dict(Q=4,C=5,M=7)[label]
        res=zero
        for powers,z in f.to_dict().items():
            terms={s:int(h) for s,h in zip(names,powers) if h}
            i=terms.pop('k',0)-terms.pop('ki',0)
            assert i%2==0
            m,b,a=l-i,l-2-i,i//2
            for key,e in terms.items():
                v,slot,pow_n,den=env[key]
                m+=e*slot
                b+=e*pow_n
                a-=e*den
            assert m>=0 and b>=0 and not b%4 and a+depth>=0
            if m>=order:continue
            val=z*u**m
            for key,e in terms.items():
                val=mod(val*env[key][0]**e)
            res+=mod(val*mod(U**(a+depth))*N**(b//4))
        res=mod(res)
        assert not res%(u**2)
        if real:
            ans[label]=res
            continue
        top=2 if label=="Q" else 5
        # weighted residual = u^2 * U^3 * (p_top+u*p_next+...)
        p,t0=divmod(get(res,0,2),g**3)
        assert not t0
        q,t1=divmod(get(res,0,3)-6*(g+S)*g**2*p,g**3)
        assert not t1 and not mod(res-u**2*U**3*(p+q*u))
        for idx,h in ((top,p),(top-1,q)):
            print(label,idx,"terms",len(h),"J degree",h.degrees()[-1])
            ans[label,idx]=h
    return ans


def compare():
    pos=ends()
    a,f=data('QC')
    for key,v in pos.items():
        factor,rem=divmod(v,f[key])
        assert not rem and len(factor)==1 and all(not power or name in ('g','t','R','H') for name,power in zip(a.names,factor.degrees()))
        print("unit",key,factor)
        v=f[key]
        k,i=key
        t=list(a.ctx.gens())
        t[2],t[3]=t[3],t[2]
        assert v.compose(*t)==f[k,-i]
    print("Both leading harmonics at both ends agree with the full pullback.")
    return a,sym(a,{k:v for k,v in f.items() if (k[0],abs(k[1])) in pos})


def columns(a,e):
    p=e.pop(('Q',2,1))
    v=p.derivative(a.idx['D'])
    assert v==-6
    print("D pivot",v)
    choose=p.subs({"D":0})/6
    env=[choose if k=="D" else a.g[k] for k in a.names]
    assert not p.compose(*env)
    def monic(p):
        z=p.compose(*env)
        assert all(not d or s in ('R','H','W','O') for s,d in zip(a.names,z.degrees()))
        return z/z.leading_coefficient()
    e={k:monic(v) for k,v in e.items()}
    R,W,O=(a.g[k] for k in ('R','W','O'))
    l=e["Q",1,1]-R*e["Q",2,0]
    b=e["C",5,1]
    c=e["Q",1,0]-W*e["Q",1,1]
    rows=[l,l*W,l*O,b,b*W,b*O,e["Q",2,0],c,e["C",4,1]]
    cols=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    mat=[[get(get(f,a.idx["W"],i),a.idx["O"],j) for i,j in cols] for f in rows]
    for f,row in zip(rows,mat):
        assert f==sum(z*W**i*O**j for z,(i,j) in zip(row,cols))
    print("two lines and three quadratics", [len(rows[i]) for i in (0,3,6,7,8)])
    @lru_cache(None)
    def det(t):
        if not t:return a.one
        return sum(((-1)**(len(t)-1+i)*mat[w][len(t)-1]*det(t[:i]+t[i+1:]) for i,w in enumerate(t)),a.z)
    ctx=fmpq_mpoly_ctx.get("R b H c d".split())
    out=[]
    for label in ('345678','245678','034568'):
        h=det(tuple(int(c) for c in label))
        k=strip(h,[R])
        power=h.total_degree()-k.total_degree()
        print(label,"R power",power,"terms",len(k),"bidegree",k.degrees()[a.idx['R']],k.degrees()[a.idx['H']])
        assert all(not d or s in ('R','H') for s,d in zip(a.names,k.degrees()))
        out.append(ctx.from_dict({(m[a.idx["R"]],0,m[a.idx["H"]],0,0):z for m,z in k.to_dict().items()}))
    return out


def main():
    a,e=compare()
    f,g,h=columns(a,e)
    x,y=resultant(f,g),resultant(f,h)
    d,u,v=x.xgcd(y)
    assert d==1 and u*x+v*y==d
    print("Bezout checked. No nonreal g in the product chart.")

if __name__=="__main__":
    try:main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
