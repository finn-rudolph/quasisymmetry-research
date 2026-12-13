"""Full X-horizon field and residuals with both signs of the transported pair."""
from hfront import *
from hfnormal import normal,jets
def setup(withN=True):
    q=build(withN=False)
    g=q.g
    j,u,v,a,b,s,y,m,c,K,z,n,ni,C,I=[g[k] for k in 'J u v a b s y m c K z n ni x I2'.split()]
    # z=d y c^2/n, x=c2 y c^2/(j n). K=w, m=ell.
    q.lam=lam=1+2*n*c*m*v+n*n*c*c*(1-m*m)
    F=q.F
    F['z']=(2*u-2-2*a-2*lam)*z+2*j*n*c*C
    F['x']=(2*u-2-2*a-2*lam)*C+2*j*n*c*z
    F['s']-=n*c*m*z/2
    q.FF=F
    q.R0=q.Q+2*u*z+2*j*n*c*(u-1)*C+n*c*m*(-8*v-2*b+(7*n*m-2*I)*c)*z+2*n*n*c*c*z
    if withN:
        out=Nlift(q,False)
        # direct N additions, two angular pairs at degree three still external
        p1=a*u-b*v;t1=a*v+b*u
        pp=2-4*g['b20']+2*g['b02']-g['d']
        direct=j*n*c*C*(12*u-8*u*u+4*p1-60*v*n*m*c+57*m*m*n*n*c*c+4*n*n*c*c
            -4*n*I*m*c*c+12*g['b02']*m*c*c+6*pp*m*c*c)/15
        direct+=z*(-8*u*u+4*p1+n*c*m*(-64*v+112*m*c*n-16*c*I+112*u*v-148*u*m*c*n
            +24*u*I*c-32*t1)+4*n*n*c*c*(1-3*u))/15
        q.N0=q.red(out+direct)
    return q
def fullnormal(q,depth,val=None,positive=True):
    g=q.g
    a,b,s,u,v,c,y,m,d,j=[g[k] for k in 'a b s u v c y m d J'.split()]
    if val is not None:d=q.one*val
    if not positive:j=-j
    a0=d*y/12
    s0=-a0*(1+2*a0)
    mp=dict(a=a+a0,b=j*(b+a0),v=-j*v,s=j*(s+s0),d=d)
    changes=dict(a=a-a0,b=-j*b-a0,s=-j*s-s0,v=j*v)
    q.cols='a b s u v K c'.split()
    q.wt={k:1 for k in q.cols}
    def tr(h):return q.cut(q.map(h,**mp),depth)
    q.fn={k:tr(q.D(changes[k],q.FF) if k in changes else v) for k,v in q.FF.items()}
    q.rows0=[tr(q.R0),tr(q.N0)]
    for k,h in {**q.fn,'R':q.rows0[0],'N':q.rows0[1]}.items():
        if k in q.cols+['R','N']:assert not q.cut(h,0),(k,q.cut(h,0))
    return q
def main():
    q=setup()
    print('sizes',len(q.R0),len(q.N0))
    p=build()
    for old,new in [(p.R0,q.R0),(p.N0,q.N0)]:
        assert not q.red(new.subs(dict(c=0,m=0))-q.map(old,H=q.combo))
    print('boundary identity passes')
    q=fullnormal(q,2,val=0)
    for k,f in zip(['R','N'],q.rows0):
        print(k,'linear',q.parts(f)[1])
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

