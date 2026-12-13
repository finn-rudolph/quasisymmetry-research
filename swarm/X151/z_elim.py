from zjets import *
import time
def normalize(r,h):
    # J=imaginary unit, rotate all odd constants.  All jet variables real symbols.
    g=r.g
    env=dict(g)
    for name in 'nu b11 c21 c03 e31 e13 g41 g23 g05 j2 j4 I2 I4 I6'.split():
        env[name]=-g['J']*g[name]
    env['ni']=g['J']*g['ni']
    s=r.red(h.compose(*[env[j] for j in r.names]))
    if s.degrees()[r.idx['J']]>0:
        s,z=divmod(s,g['J'])
        assert not z,[(j,k) for j,k in zip(r.names,z.degrees()) if k]
    return r.red(s*r.nu**max(0,s.degrees()[r.idx['ni']]))
def clean(r,h):
    if not h:return h
    v=r.g['V0']
    u=r.g['R0']
    n=r.nu
    for t in [v,n,u,u+n,2*u+3*n,2*u+n,2*u-3*n,4*u-3*n,2*u-n,8*u-3*n,10*u-3*n,4*u-n]:
        while True:
            q,z=divmod(h,t)
            if z:break
            h=q
    return h/h.leading_coefficient()
def elimone(r,h,q,name):
    if not h or h.degrees()[r.idx[name]]<=0:return h
    j=r.idx[name]
    a=q.derivative(j)
    assert q.degrees()[j]==1
    v=q.subs({name:0})
    gp=group(r,h,**{name:1})
    top=max(gp)
    return clean(r,sum(((w//(r.g[name]**i))*(-v)**i*a**(top-i) for i,w in gp.items()),r.zero))
def eliminate(r,F,j):
    pv=['V'+str(j+1)]
    if j>=2:pv+=['R'+str(j+1)]
    gg=dict(F)
    for name in pv:
        k=next(iter(gg))
        q=gg.pop(k)
        c=q.derivative(r.idx[name])
        print('pivot',j,k,name,c,flush=True)
        assert clean(r,c)==r.one
        # skip cleaner? 
        gg={i:elimone(r,h,q,name) for i,h in gg.items()}
    return gg
def lower(rows,r,h,j):
    for i in range(j-1,1,-1):
        q,c=rows[i]["Q"],rows[i]["C"]
        y,u="V"+str(i+1),"R"+str(i+1)
        a=elimone(r,c,q,y)
        h=elimone(r,elimone(r,h,q,y),a,u)
    for i in range(min(j-1,1),-1,-1):
        t=rows[i]['Q']
        h=elimone(r,h,t,'V'+str(i+1))
    return clean(r,h)
def make(r,h,N):
    rows=jets(r,h,N)
    return [{k:clean(r,normalize(r,f)) for k,f in a.items()} for a in rows]
def go(num=3,N=2):
    r,h=data(num)
    rows=make(r,h,N)
    print('Q0',rows[0]['Q'],flush=True)
    for j,F in enumerate(rows):
        rem=eliminate(r,F,j)
        for key,h0 in rem.items():
            f=lower(rows,r,h0,j)
            print(j,key,len(h0),len(f),[(t,d) for t,d in zip(r.names,f.degrees()) if d>0],flush=True)
            if not f:continue
            print(str(f)[:390],flush=True)
if __name__=='__main__':
    import sys
    go(*map(int,sys.argv[1:]))
