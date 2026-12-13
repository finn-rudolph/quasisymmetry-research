"""Transverse Taylor calculation near G=C+H/4, T=D+B/R.

Freeze c=t^m, normalized derivative c*D/(jn).
A,F include -(S+e) and K, l=1/[K(S+e)], H=c^2 K/n^2.
"""
from lift import *

def model(labels='QCMN',jet=8):
    c=Chart(extra='l r')
    a,f=get_rows(labels)
    raw=layers(c,c.faces(a,f,loss=99))
    P,Q,A,F,L,S,e,t,H,l=c.get('P0 Q0 A F T S e c H l')
    out={}
    # Truncate by total degree in c,l, leaving full H,F.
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
               F=(2*P+t*(e-S)+2*l*Q)*F, T=3*t*e*L,
               S=t*(S*S-1)+2*l*(S+e)*Q,
               H=(2*P-2*t*S)*H, l=-2*P*l+t*(S+e)*l-2*l*l*Q)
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


def solve(c,fs,jet,pt=(3,5,4),d=1,quadratic=True,show=True):
    env=evalpoint(c,pt,d)
    # Work in the slice T=T0, U=-T_1/(2P)=T0-D. Thus T_1=-2P U,
    # P^2-T^2-H/4=-1+r and T=P-Q.
    p,y,u=env['P0'],env['P0']-env['Q0'],env['P0']-env['Q0']-d
    vars0=['P1']+[k+str(i) for i in range(2,jet+1) for k in 'PQ']+['A']
    extra=['H','F','T','c','l']
    coords=['P0','Q0','Q1']+vars0+extra
    rr,H=c.get('r H')
    dp=(rr+H/4)/(2*scalar(p))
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
    J=fmpq_mat(mat)
    rref,rank=J.transpose().rref()
    assert rank==len(vars0)
    piv=[next(i for i,v in enumerate(row) if v) for row in rref.tolist()[:rank]]
    inv=fmpq_mat([mat[i] for i in piv]).inv().tolist()
    def solve_linear(b):
        sol=[c.red(sum((-q*b[i] for q,i in zip(row,piv) if q),c.z)) for row in inv]
        err={}
        for tag,row,y0 in zip(fs,mat,b):
            v=c.red(y0+sum((q*x for q,x in zip(row,sol) if q),c.z))
            if v:err[tag]=v
        return sol,err
    sol,err=solve_linear(rhs)
    if show:
        print('Point',pt,'D',d,'pivots',[list(fs)[i] for i in piv])
        for tag,f in list(err.items())[:6]:print('lin',tag,f)
    if not quadratic:return err,sol,grad
    assert all(not c.sub(v,T=c.z) for v in err.values()),err
    de.update(dict(zip(vars0,sol)))
    de['Q1']+=de['P1']
    de={k:c.sub(f,T=c.z) for k,f in de.items()}
    # dr = 2P dP - 2T dT - dH/4, Dbar = T + (DT)/(2P)
    # report the field on r=C+Dbar^2 in this frozen scale
    baseP,baseY=env['P1'],env['P1']-env['Q1']
    dP,dY=de['P1'],de['P1']-de['Q1']
    dY2=de['P2']-de['Q2']
    dd = dY+(dY2+2*u*dP)/(2*scalar(p))-dp*(env['P2']-env['Q2']+2*u*baseP)/(2*scalar(p)**2)
    dr = 2*p*dP+2*dp*baseP-2*y*dY-p*H/2+2*d*dd
    if show:
        print('Ddot',c.red(dd))
        print('rdot',c.red(dr))
        print('Adelta',de['A'])
    b2=[]
    for tag,f in fs.items():
        y0=c.z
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
    _,e2=solve_linear(b2)
    if show:
        for tag,f in list(e2.items())[:3]:print('quadratic',tag,len(f),f)
    return err,e2,c.red(dr),c.red(dd),de

def trim(c,f):
    # H*l=c^2/(n^2*(S+e)) = B*c^2
    B,t,H,l,n,S,e=c.get('B c H l n S e')
    u,m=divmod(f,H*l)
    a=c.red(u*c.h**2)
    vals=[]
    for sig in (1,-1):
        q,r=divmod(c.sub(a,e=c.one*sig),S+sig)
        vals.append((1+sig*e)*(q+c.red(r*n*n*B))/2)
    return c.red(m+t*t*sum(vals,c.z))
