from disk import Disk
from flint import fmpq
def setup():
    r=Disk('L',4,'H c E C m')
    w,n,m,h,x,y,H,c,I,P,e,E,f,a=r.get('K r m h p0 t0 H c I P e E f2 a')
    r.der.update(m=h+2*n*y,p0=c*n*y-w/4,t0=-c*n*x)
    y0=(H+c*n)/2
    # x^2=E-w/4-y^2 reduced after imposing jet equations
    env=dict(d=0,s=-m,e=0,H04=0,H13=0,H22=0,H31=0,t0=y0)
    for j in ['p','t']:
        F=r.g[f'{j}0']
        for i in range(1,8):
            F=r.D(F)
            env[f'{j}{i}']=r.sub(F,t0=y0)
    def red(v):
        v=r.red(v)
        while v.degrees()[r.idx['p0']]>=2:
            t,b=divmod(v,x*x)
            v=r.red(t*(E-w/4-y0*y0)+b)
        return v
    def pull(v):
        return red(r.sub(v,**env))
    # calculate first, then switch to restricted jets
    r.der.update(p0=r.g['p1'],t0=r.g['t1'])
    r.run()
    for k,v in r.rows.items():
        z=pull(v)
        pass
    pass
    return r,pull
if __name__=='__main__':setup()
