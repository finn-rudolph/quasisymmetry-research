"""First normal equations at P=1, Q=0, z=1, v transcendental."""
from shift_scale import getdata


def system():
    jets=' '.join(x+str(i) for x in 'pq' for i in range(18))
    c,table=getdata(jets+' d')
    j,e,v,u,z,d,p,q=c.get('J e v u z d p0 q0')
    c.d={x+str(i):c.g[x+str(i+1)] for x in 'pq' for i in range(17)}
    c.d.update(d=2*d+2*v*q,v=6*v,u=2*u)
    c.block=['p17','q17']
    env=dict(z=c.one,m=c.z,u=c.z,D=c.z,w=c.z,E=c.z)
    val=c.one
    pp=p
    qq=q
    perturb=dict(u=u,z=d)
    for i in range(10):
        env['P'+str(i)],env['Q'+str(i)]=val,c.z
        perturb['P'+str(i)],perturb['Q'+str(i)]=pp,qq
        pp=c.D(pp)-2*(i+1)*pp-(i+1)*(2*p+j*e*c.n*u)*val
        qq=c.D(qq)+(4-2*i)*qq
        val=-2*(i+1)*val
    out={}
    for k,f in table.items():
        at=c.sub(f,**env)
        f1=sum((c.sub(c.diff(f,n),**env)*h for n,h in perturb.items()),c.z)
        prof=dict(b11=c.z,b02=c.g['b20']-3*c.one/2)
        print('leading',k,at,flush=True)
        assert not c.sub(at,**prof)
        f1=c.sub(f1,**prof)
        if k=='C':f1=c.red(-j*f1)
        out[k]=f1
        print('norm',k,len(f1),f1,flush=True)
    Q=3*out['Q']/2
    assert Q==c.D(p)-2*p+4*(c.D(c.D(q))-4*q)
    y=8*(c.D(q)+2*q)+v*q
    assert c.D(Q)-10*Q-4*out['C']==c.D(c.D(y)-2*y)
    print('Euler factorization passed')
    chart={'p'+str(i):2**i*p for i in range(9)}
    chart.update({'q'+str(i):c.z for i in range(9)})
    M,N=[c.sub(out[k],**chart) for k in ['M','N']]
    print('q=0, Ep=2p, Ed=2d')
    print('M',M)
    print('N',N)
    assert c.diff(M,'v')==p-j*e*c.n*u
    assert c.diff(N,'v')==-4*p/5+2*j*e*c.n*u/3
    assert c.sub(M,p0=c.z,u=c.z)==-24*d
    print('incompatible v multipliers checked')
    return c,out


if __name__=='__main__':system()
