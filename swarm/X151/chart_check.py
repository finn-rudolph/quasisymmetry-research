"""Audit every important coordinate change from the other pressure recurrence.

Build all six rows as M23/M141 arclength-jet polynomials over Q. Compare to
X87 in free arclength jets, then independently substitute for the signed,
vanishing-speed, exceptional and polar charts. Derivatives in the polar flow
are computed *before* substituting its three equations. No specialization
of the profiles except as intrinsic to each chart. Internal cross-check.
"""
import gc,hashlib
from functools import lru_cache
from m23_local import HomogeneousEngine
from speed import raw
import signed,slow,b0_special,polar
from flint import fmpq
def pull(src,f,r,subs):
    assert all(e<=0 or k in subs for k,e in zip(src.names,f.degrees())),set(src.names)-set(subs)
    return r.red(f.compose(*[subs.get(k,r.zero) for k in src.names],ctx=r.ctx))
def match(name,g,h):
    assert g==h,(name,len(g),len(h),len(g-h))
    print(name,len(h),'sha256',hashlib.sha256(str(h).encode()).hexdigest(),flush=True)
def m23():
    r,rows=raw(4)
    eng=HomogeneousEngine({},pmax=10)
    eng.setB()
    eng.first_order()
    g=r.g
    env={**g,'L':r.ki,'nui':r.ni,'k0':r.k,'k1':r.k*(g['P0']-g['x'])}
    assert pull(eng,eng.sig,r,env)==r.sigma
    assert pull(eng,eng.tau,r,env)==r.tau
    for k,f in eng.dtab.items():
        assert r.D(env[k])==pull(eng,f,r,env),k
    full={}
    for level in (2,3,4):
        cs,q=eng.level(level)
        fresh={f'Q{level}':q,**{f'C{level}{j}':cs[j] for j in range(2,level)}}
        for k,f in fresh.items():
            h=pull(eng,f,r,env)
            match('arclength '+k,h,rows[k])
            full[k]=h
    full['H']=r.red(full['Q3']+2*r.ni*g['x']*(r.D(full['C32'])-2*g['P0']*full['C32']))
    assert full==rows
    return r,full
def envPT(r,p,t,N=10):
    e={**r.g,'P0':p,'T0':t}
    for k in ('P','T'):
        for i in range(N):e[k+str(i+1)]=r.D(e[k+str(i)])
    return e
def checksigned(a,F,kind):
    if kind==0:r,rows=signed.raw()
    elif kind==1:r,rows=slow.raw()
    elif kind==2:r,rows=b0_special.special()
    g=r.g
    j,n,h,s=g['J'],r.nu,r.ki**2,g['s']
    x=s+j*n*h*(1 if kind!=2 else -1)
    if kind==0:
        p=g['P0']
        t=j*(g['q0']-p)
    elif kind==1:
        p=g['L0']+x
        t=n*h-j*(g['L0']+s)+g['V0']*r.k**2*r.ni/2
    else:
        p=(g['R0']+g['q0'])/2
        t=j*(g['q0']-g['R0'])/2
    env=envPT(r,p,t)
    env['x']=x
    if kind==2:env.update(I2=r.zero,b11=r.zero,b02=2*g['b20']+g['pp']/2)
    test(a,r,env)
    for key,f in rows.items():
        assert all(i<=0 for k,i in zip(a.names,F[key].degrees()) if k in ('pi','F','Fp'))
        match('signed'+str(kind)+' '+key,pull(a,F[key],r,env),f)
def test(a,r,env):
    for key in ['k','ki','x','P0','T0']:
        assert r.D(env[key])==pull(a,a.derivatives[key],r,env),key
    assert pull(a,a.sigma,r,env)==r.sigma
    assert pull(a,a.tau,r,env)==r.tau
def checkpolar(a,F):
    r,R=polar.derive()
    # Unspecialized derivation. Solve in sequence, using M23 raw jets.
    b=polar.polar()
    g=b.g
    def mk(N):return envPT(b,g['p'],g['T'],N)
    env=mk(2)
    test(a,b,env)
    q=pull(a,F['Q2'],b,env)
    assert q.derivative(b.idx['u1'])==8*g['G']/3
    A=b.red(g['u1']-3*g['gi']*q/8)
    match('polar A',A,R['A'])
    b.last_jets.remove('u1')
    b.derivatives['a']=A
    need=max(j for j in range(13) for k in ['Q3','H','C32'] for h in 'PT'
             if F[k].degrees()[a.idx[h+str(j)]]>0)
    env=mk(need)
    assert pull(a,F['Q2'],b,env)==0
    c=pull(a,F['C32'],b,env)
    assert c.derivative(b.idx['b2'])==-g['G']
    B=b.red(g['b2']+g['gi']*c)
    match('polar B',B,R['B'])
    match('polar C before B pivot',c,R['C'])
    h=pull(a,F['H'],b,env)
    match('polar H before B pivot',h,R['H'])
    b.derivatives['b1']=B
    env=mk(need)
    for key,target in [('Q2',b.zero),('C32',b.zero),('Q3',R['R'])]:
        val=pull(a,F[key],b,env)
        match('polar '+key,val,target)
def main():
    a,F=m23()
    gc.collect()
    for k in range(3):
        checksigned(a,F,k)
        gc.collect()
    checkpolar(a,F)
    print('M23_M141_CHART_CHECK_PASS',flush=True)
if __name__=='__main__':main()
