"""Check the full-speed logarithmic interfaces of X152 I and J at P5.
Start from X162's free Cartesian reconstruction. H=1/k.
"""
from flint import fmpq_mpoly_ctx
import traceback
from swarm.X162 import cartesian as disk

names='H J n i t p1 u y A B C F'.split()+disk.profiles
ctx=fmpq_mpoly_ctx.get(names)
g=dict(zip(names,ctx.gens()))
H,J,n,i,t,p1,u,y,A,B,C,F=ctx.gens()[:12]
zero=ctx.constant(0)
one=ctx.constant(1)
def clean(f):
    return ((f%(J*J+1))%(n*i-1))%(H**3)
def specialize(f,exponent,weights,inputs):
    # Factored by each monomial's weight before replacing any leading data.
    d={}
    for m,c in f.to_dict().items():
        e=exponent-sum(j*weights.get(key,0) for j,key in zip(m,disk.names))
        assert e>=0
        if e>2: continue
        v=list(m)
        v[0]=e # Cartesian u is absent. Reuse its slot for H.
        assert not m[0]
        d[tuple(v)]=c
    env=dict(inputs,u=H,k=one,ki=one,nu=n,ni=i)
    assert all(power<=0 or key in env or key in g for key,power in zip(disk.names,f.degrees()))
    return clean(disk.ring.from_dict(d).compose(*[env.get(key,g.get(key,zero)) for key in disk.names],ctx=ctx))

def calc(rows,bounded):
    wt=dict(k=1,ki=-1)
    env={key:zero for key in disk.osc}
    z=t*t
    if bounded:
        # No first pair. Q2,C32,Q3 do not see cubic terms. Keep all first corrections.
        P=J*n*(1+p1*H**2)
        x=-J*n*(1+u*H**2)
        T=y*H**2
        wt.update(c=2,d=2)
        env.update(c=J*B,d=B,b20=g['b02']+one/2,b11=zero)
    else:
        P=J*n*(1+p1*H)
        x=-J*n-2*J*t*H
        T=t+H*(2*z*i-t*p1) # H times shifted spin
        env.update(b20=g['b02']+one/2+3*z+J*g['b11'],
                   c30=g['c12']+J*g['c21']+(58*z**2+8*z+1)/6)
        for c,d,m,v in [('a','b',1,A),('c','d',2,B),('a3','b3',1,C),('c3','d3',3,F)]:
            wt[c]=wt[d]=m
            env[d]=n**m*v*(1+m*p1*H)
            env[c]=J*env[d]
    env.update(x=x)
    p=P+x
    for j in range(13):
        env['P'+str(j)]=p
        env['T'+str(j)]=T
        wt['T'+str(j)]=int(not bounded)
        p=clean(-P*H*p.derivative('H'))
        T=clean(P*((0 if bounded else T)-H*T.derivative('H')))
    def get(tag,d):
        return specialize(rows[tag],d,wt,env)
    if bounded:
        q=get('Q2',2)
        assert not q.subs({'H':0}) and not q.derivative('H').subs({'H':0})
        b=clean(get('Q3',4)+6*n*get('C32',4))
        print('bounded full speed, H^4(Q3+6n C32) through H^2',b)
        assert b==12*n*n*H*H*(g['c30']-g['c12']-J*g['c21']-one/6)
        return
    # X152 J(1) from the first coefficients, with no pressure specialization.
    D0=J*g['b11']+2*g['b02']+g['pp']
    W=n*g['I2']
    a=2*(2*z+1)*p1-2*t*(2*D0+9*z+1)*i
    b=(-(2*z-1)*D0-6*z**2+4*z)*i/2
    rem=6*(2*z-1)*(z+1)*n*p1+t*((45*z+9)*D0+106*z**2-34*z+4-36*(z+1)*W+18*g['pp'])
    def sub(f,**kw):
        return clean(f.compose(*[kw.get(k,g[k]) for k in names],ctx=ctx))
    vals={}
    for tag,d in zip('QCMN',[2,3,2,4]):
        pol=get(tag,d)
        assert not pol.subs({'H':0})
        vals[tag]=pol.derivative('H').subs({'H':0})
    print('divergent QCMN first coefficients',*[len(v) for v in vals.values()])
    assert not sub(vals['Q'],A=a)
    assert not sub(vals['C'],A=a,B=b)
    for tag,variable in zip('QCN','ABF'):
        v=vals[tag].derivative(variable)
        print('pivot',tag,v)
        assert len(v)==1 and all(not d or k in ('n','i','J') for k,d in zip(names,v.degrees()))
    assert not clean(sub(vals['M'],A=a,B=b)-n*rem/2)
    assert not clean(sub(vals["N"],A=a,B=b,F=2*t*b/3)-2*J*n*n*rem/15)
    print("PASS both logarithmic tests")

if __name__=='__main__':
    try:
        f=disk.raw(4,plateau=True)
        calc(f,True)
        calc(disk.reduced(f,width=4),False)
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
