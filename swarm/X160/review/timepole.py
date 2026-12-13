"""Independent ordinary-pole test. Use a local time s with Ds=-1."""
from disk import equations,det
from math import factorial

def verify(r,rows):
    o,Z=r.one,r.zero
    # All these are labels for indeterminates freed by the disk elimination.
    s,R,x,k1,Y,k2,y2,n,J=r.get('z w X f df P8 T8 n j')
    assert all(a.degrees()[r.names.index(s)]<=0 for a in rows.values()
               for s in ['z','w','j','df','f','P8','T8'])
    def jetweight(name):
        if name=='k' or name=='X': return 1
        if name=='L': return -1
        if name[0] in 'PT': return int(name[1:])+1
        return 0

    wt=[jetweight(a) for a in r.names]
    groups={}
    for tag,d in zip('QCN',[4,5,7]):
        co=[{} for _ in range(3)]
        for mon,val in rows[tag].to_dict().items():
            deg=d-sum(x*y for x,y in zip(wt,mon))
            assert deg>=0
            if deg>2: continue
            if any(mon[r.names.index(name)] for name in 'a b c d a3 b3 c3 d3'.split()):
                assert sum(i for name,i in zip(r.names,mon)
                           if name=='X' or name[0]=='T')+deg>=2
            co[deg][mon]=val
        groups[tag]=[r.ring.from_dict(v) for v in co]
    def truncate(a,d):
        return r.clean(a%s**(d+1))
    def apply(env,indicial=False):
        vals={}
        for tag,polys in groups.items():
            val=Z
            for i,b in enumerate(polys):
                if indicial and i: continue
                val+=s**i*b.compose(*(env.get(name,r.g[name]) for name in r.names))
            vals[tag]=truncate(val,1 if indicial else 2)
        return vals
    def coefficient(p,i):
        for _ in range(i): p=r.dif(p,'z')
        return p.subs({'z':0})/factorial(i)

    # k=2j/s (1+k1*s^R), s*x=x*s^R and s*Y=Y*s^R.
    # s marks s^R in this linear test. s*p=1+(x-R*k1)*s^R.
    env=dict(k=2*J*(1+s*k1),L=-J*(1-s*k1)/2,X=s*x)
    mult=o
    for i in range(8):
        env[f'P{i}']=factorial(i)+mult*(x-R*k1)*s
        env[f'T{i}']=mult*Y*s
        mult*=1+i-R
    vs=apply(env,True)
    assert not any(coefficient(a,0) for a in vs.values())
    sym=[(1-R)*x,coefficient(vs['Q'],1),coefficient(vs['C'],1)]
    m=[[r.dif(b,s) for s in ['X','f','df']] for b in sym]
    determinant=det(*m)
    print('Time indicial determinant',determinant.factor())
    assert determinant==8*(R+1)*(R-1)**3*(R-2)*(R-3)*(R-4)/3

    # Ordinary coefficients. k=2j/s (1+k1*s+k2*s^2+...).
    # Dx=x^2+n^2+o(1), p=x+Dlog(k).
    slope=-x*x-n*n
    env=dict(k=2*J*(1+k1*s+k2*s*s),L=-J*(1-k1*s+(k1**2-k2)*s*s)/2,
             X=x*s+slope*s*s)
    for i in range(8):
        env[f'P{i}']=factorial(i)*o
        env[f'T{i}']=Z
    env['P0']+=(x-k1)*s+(k1*k1-2*k2+slope)*s*s
    env['P1']-=(k1*k1-2*k2+slope)*s*s
    env['T0']=Y*s+y2*s*s
    env['T1']=-y2*s*s
    vs=apply(env)
    lin={tag:coefficient(b,1) for tag,b in vs.items()}
    print('First-order coefficients',lin)
    assert lin==dict(Q=Z,C=Z,N=64*k1)
    qq,cc,nn=[coefficient(vs[tag],2).subs({'f':0}) for tag in 'QCN']
    print('C after first correction',cc)
    assert cc==2*y2
    nn=nn.subs({'T8':0})
    a,rem=divmod(nn+32*(2*x*x+n*n)/5,qq)
    assert not rem
    print('N minus (',a,') Q =',nn-a*qq)
    print('Time-coordinate check passed.')

if __name__=='__main__':
    try: verify(*equations())
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
