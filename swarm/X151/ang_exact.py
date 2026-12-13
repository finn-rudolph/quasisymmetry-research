from ang_rank import *
def trial(q):
    g=q.g
    c,m,y,n,ni,I,d,b20,b02,v,b,s,a=[g[k] for k in 'c m y n ni I2 d b20 b02 v b s a'.split()]
    pp=2-4*b20+2*b02-d
    shift=(2*b+4*v)*I-y*((b-v/2)*I-ni*pp*b/2)+v*y*y*(I-ni*pp/2)/4
    for j,h in {**q.field,'P':q.D(q.P+c*shift),'R':q.R}.items():
        if j not in ('x','a','s','P','R'):continue
        h=h.subs(dict(x=0,a=0,s=0,K=0,m=0))
        f=h.subs(dict(c=0))
        vv=q.zero
        while f.degrees()[q.idx['b']]>=2:
            t,z=divmod(f,b*b)
            vv+=t
            f=z+t*(b*b-q.P)
        assert not f
        co=h.derivative(q.idx["c"]).subs(dict(c=0))
        z=rem(q,co-vv*shift)
        print(j,'trial',len(z),flush=True)
        for name in ('I2','d'):
            w=z.derivative(q.idx[name])
            if w:print('err',name,sy.factor(expr(q,w)),flush=True)
            print('der',name,sy.factor(expr(q,rem(q,co.derivative(q.idx[name])))),flush=True)
        print('mult',sy.factor(expr(q,rem(q,vv))),flush=True)
def start():
    q=load()
    setup(q)
    return q
if __name__=='__main__':trial(start())
