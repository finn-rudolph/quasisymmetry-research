"""Linear test on the large-tilt H2 family with a quadratic term."""
from hfront import *
def normal(q,depth=1,sign=1,extra=()):
    g=q.g
    J,u,v,a,b,s,y,m,c,K,z,d=[g[k] for k in 'J u v a b s y m c K z d'.split()]
    j=sign*J
    a0=d*y/12
    s0=-a0*(1+2*a0)
    mp=dict(a=a+a0,b=j*(b+a0),v=-j*v,s=j*(s+s0))
    changes=dict(a=a-a0,b=-j*b-a0,s=-j*s-s0,v=j*v)
    q.cols='a b s u v K'.split()+list(extra)
    q.wt={k:1 for k in q.cols}
    def tr(h):return q.cut(q.map(h,**mp),depth)
    F={k:tr(q.D(changes[k],q.FF) if k in changes else v) for k,v in q.FF.items()}
    R=tr(q.R0)
    N=tr(q.N0)
    for k,h in {**F,'R':R,'N':N}.items():
        if k not in ['z','y']:assert not q.cut(h,0),(k,q.cut(h,0))
    q.fn=F
    q.rows0=[R,N]
    return q
def jets(q,n,depth=1):
    f=q.rows0
    out=[]
    for i in range(n):
        out+=f
        if i<n-1:f=[q.cut(q.D(t,q.fn),depth) for t in f]
    return out
def matrix(q,rows,**env):
    return sp.Matrix([[sp.expand(expr(q,f.derivative(q.idx[k]),env)) for k in q.cols] for f in rows])
def main():
    q=normal(build())
    rows=jets(q,5)
    M=matrix(q,rows)
    print('first 2 rows',M[:2,:])
    for k,m in enumerate([M[:6,:],M[::2,:].col_join(M[1:2,:]),M[1::2,:].col_join(M[:1,:])]):
        print('minor',k,sp.factor(m.det(method='domain-ge')),flush=True)
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

