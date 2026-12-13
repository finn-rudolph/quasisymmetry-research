"""Transverse Taylor calculation near G=C+H/4, T=D+B/R.

Freeze a scalar c of order t^m, normalized derivative c*D/(jn).
A,F include -(S+e) and K, l=1/[K(S+e)], H=c^2 K/n^2.
The direct cubic amplitude L is named T in this script.
"""
from functools import lru_cache
from flint import fmpq, fmpq_mat
from faces import Chart, get_rows, group
from lift import family, layers

def model(labels='QCMN',jet=7,source=None):
    c=Chart(extra='l')
    a,f=get_rows(labels) if source is None else source
    for tag,row in f.items():
        v=max(i for i in range(10) for s in 'PQ' if row.degrees()[a.idx[s+str(i)]]>0)
        assert v==dict(Q=2,C=3,M=3,N=5)[tag]
        z=a.sub(row,a3=a.z,b3=a.z,c3=a.z,d3=a.z)
        assert row-z==((3*a.g['c3']-a.g['a3'])/5 if tag=='N' else a.z)
    raw=layers(c,c.faces(a,f))
    P,Q,A,F,L,S,e,t,H,l=c.get('P0 Q0 A F T S e c H l')
    out={}
    # Truncate by total degree in c,l, leaving full H,F for now.
    for (j,k),rows in raw.items():
        if j+k>2:continue
        extra=c.one
        if k==2:extra,j,k=c.n**2*c.H,j+1,k-2
        for tag,p in rows.items():
            for v,u in group(c,p,dict(A=1,F=1)).items():
                u*=extra*t**k*l**j
                if j>=v:
                    u*=(-1)**v*(S+e)**(j-v)
                else:
                    h=c.z
                    for sig in (1,-1):
                        val,rem=divmod(c.sub(u,e=c.one*sig),(-S-sig)**(v-j))
                        assert not rem,(tag,v,j,k,rem)
                        h+=val*(1+sig*e)/2
                    u=h
                out[tag]=out.get(tag,c.z)+c.red(u)
    def trunc(p):
        return sum((u for j,u in group(c,p,dict(c=1,l=1,H=1,F=1,T=1)).items() if j<=2),c.z)
    c.d={s+str(i):c.g[s+str(i+1)] for s in 'PQ' for i in range(9)}
    c.block=['P9','Q9']
    c.d.update(A=(2*P-t*S-2*t*l*(S+e)+2*l*Q)*A,
               F=(2*P+t*(e-S)-2*t*l*(S+e)+2*l*Q)*F, T=3*t*e*L,
               S=t*(S*S-1)+2*l*(S+e)*Q,
               H=(2*P-2*t*S-2*t*l*(S+e))*H,
               l=(-2*P+t*(S+e)+2*t*l*(S+e)-2*l*Q)*l)
    ans={}
    for tag,row in out.items():
        row=trunc(row)
        v=max(i for i in range(10) for s in 'PQ' if row.degrees()[c.idx[s+str(i)]]>0)
        print(tag,'jet',v,'size',len(row),flush=True)
        for i in range(jet-v+1):
            ans[tag+str(i)]=row
            if i<jet-v:row=trunc(c.D(row))
    print('prolongations',len(ans),'size',sum(map(len,ans.values())),flush=True)
    return c,ans,jet


def scalar(f):
    assert f.is_constant(),f
    return next(iter(f.to_dict().values()),fmpq(0))


def evalpoint(c,pt,dbar):
    env,v=family(c)
    point=dict(y0=pt[0]*c.one/pt[2],y1=pt[1]*c.one/pt[2],y2=pt[1]*c.one/pt[2]-dbar,H=c.z)
    env={k:c.sub(f,**point) for k,f in env.items()}
    vv,m=divmod(c.sub(v,**point),point['y2'])
    assert not m
    env.update(A=vv,c=c.z,l=c.z,H=c.z)
    return env


def products(c,fs,env,one,two,linear,quadratic):
    """Replay the two solved variations by products in Q[epsilon]/epsilon^3."""
    trip=[(env.get(v,c.g[v]),one.get(v,c.z),two.get(v,c.z)) for v in c.names]

    @lru_cache(maxsize=4096)
    def evaluate(indices):
        if not indices:
            return c.one,c.z,c.z
        x,y,z=trip[indices[-1]]
        a,b,d=evaluate(indices[:-1])
        return a*x,a*y+b*x,a*z+b*y+d*x

    for tag,f in fs.items():
        val=[c.z]*3
        for mon,q in f.to_dict().items():
            factors=tuple(i for i,r in enumerate(mon) for _ in range(r))
            val=[a+q*b for a,b in zip(val,evaluate(factors))]
        assert tuple(map(c.red,val))==(c.z,linear.get(tag,c.z),quadratic.get(tag,c.z)),tag
    print('Direct products through second order matched',len(fs),'projected equations')
    evaluate.cache_clear()


def solve(c,fs,jet,pt=(3,5,4),d=1,quadratic=True):
    env=evalpoint(c,pt,d)
    # Work in the slice T=T0, U=-T_1/(2P)=T0-D. Thus T_1=-2P U,
    # P^2-T^2-H/4=-1 and T=P-Q.
    p,y,u=env['P0'],env['P0']-env['Q0'],env['P0']-env['Q0']-d
    vars0=['P1']+[k+str(i) for i in range(2,jet+1) for k in 'PQ']+['A']
    extra=['H','F','T','c','l']
    coords=['P0','Q0','Q1']+vars0+extra
    dp=c.H/(8*scalar(p))
    dp2=-dp**2/(2*scalar(p))
    de={k:c.g[k] for k in extra}
    de.update(P0=dp,Q0=dp,Q1=2*u*dp)
    grad={}
    mat=[];rhs=[]
    for tag,f in fs.items():
        assert not c.sub(f,**env),tag
        g={k:c.sub(c.diff(f,k),**env) for k in coords}
        grad[tag]=g
        mat.append([scalar(g[k]+(g['Q1'] if k=='P1' else c.z)) for k in vars0])
        rhs.append(c.red(sum((g[k]*v for k,v in de.items()),c.z)))
    piv=[i for i,tag in enumerate(fs) if tag[0] in 'QC' or tag in ('M0','M1','M2')]
    assert len(piv)==len(vars0)
    inv=fmpq_mat([mat[i] for i in piv]).inv().tolist()
    def solve_linear(b):
        sol=[c.red(sum((-q*b[i] for q,i in zip(row,piv) if q),c.z)) for row in inv]
        err={}
        for tag,row,y0 in zip(fs,mat,b):
            v=c.red(y0+sum((q*x for q,x in zip(row,sol) if q),c.z))
            if v:err[tag]=v
        return sol,err
    sol,err=solve_linear(rhs)
    print('Point',pt,'D',d,'pivots',[list(fs)[i] for i in piv])
    if not quadratic:return err,None
    assert all(not c.sub(v,T=c.z) for v in err.values()),err
    de.update(dict(zip(vars0,sol)))
    de['Q1']+=de['P1']
    # Hessian contraction along the solved first variation, plus
    # the scalar square root in P0, Q0 and its contribution to Q1.
    b2=[]
    for tag,f in fs.items():
        g=grad[tag]
        y0=(g['P0']+g['Q0']+2*u*g['Q1'])*dp2
        for i,k in enumerate(coords):
            x=c.diff(f,k)
            if not x or not de[k]:continue
            h=c.z
            for j in range(i+1):
                l=coords[j]
                if not de[l] or x.degrees()[c.idx[l]]<=0:continue
                h+=de[l]*c.sub(c.diff(x,l),**env)/(2 if j==i else 1)
            y0+=h*de[k]
        b2.append(c.red(y0))
    sol2,e2=solve_linear(b2)
    de2=dict(zip(vars0,sol2))
    de2.update(P0=dp2,Q0=dp2,Q1=de2['P1']+2*u*dp2)
    products(c,fs,env,de,de2,err,e2)
    return err,e2

def trim(c,f):
    # H*l=c^2/(n^2*(S+e)) = B*c^2
    B,t,H,l,n,S,e=c.get('B c H l n S e')
    u,m=divmod(f,H*l)
    a=c.red(u*c.h**2)
    vals=[]
    for sig in (1,-1):
        q,r=divmod(c.sub(a,e=c.one*sig),S+sig)
        vals.append((1+sig*e)*(q+c.red(r*n*n*B))/2)
    out=c.red(m+t*t*sum(vals,c.z))
    check=c.red(m+u*B*t*t-out)
    assert not c.diff(c.diff(check,'B'),'B')
    assert not c.red(c.sub(check,B=c.z)*n*n*(S+e)+c.diff(check,'B'))
    return out
