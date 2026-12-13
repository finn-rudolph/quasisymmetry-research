"""Evaluate full residuals on the H2 auxiliary graph d=-3/4."""
from hminus import *
def graph(q):
    g=q.g
    j,u,v,a,b,s,c,m,y,K,z,I,B=[g[k] for k in 'J u v a b s c m y K z I2 b11'.split()]
    # q.fn in normal coordinates, d=-3/4
    mp=dict(c=q.zero,u=v,b=a+2*v)
    h=q.map(q.D(b-a-2*v,q.fn),**mp)
    assert h.derivative(q.idx['s'])==1
    mp['s']=s-h
    D=1+4*v
    num=-v*y*D/4+v*((I*I-3*j*B)*m*y-1)
    def sub(f):
        f=q.map(f,**mp)
        d0=max(0,int(f.degrees()[q.idx['a']]))
        val=q.red(sum(((g0//a**i)*num**i*D**(d0-i) for i,g0 in q.parts(f,dict(a=1)).items()),q.zero))
        while val and d0>0 and not divmod(val,D)[1]:
            val=val//D;d0-=1
        return val,d0
    for f in [(1+4*v)*a-num,b-a-2*v,s-mp['s'],u-v,c]:
        assert not sub(q.D(f,q.fn))[0]
    print('graph invariant for arbitrary w and both oscillator components')
    W=K+16*v**3*y-8*v*z/3
    P=v**2*(z-12*v**2*y)
    for k,h,target in zip(('R','N'),q.rows0,[-3*W/4,-16*P/15]):
        num0,deg=sub(h)
        assert not deg and num0==target
        print(k,deg,num0 if len(num0)<40 else len(num0),flush=True)
        if len(num0)>40:print('ell=0',num0.subs(dict(m=0)))
    assert sub(q.fn['v'])==(-2*v*v-v,0)
    print('V',sub(q.fn['v']))
    print('a slope',num)
    assert not sub(q.D(W,q.fn)-(-5+4*v-2*a+y/8)*W-32*P/3)[0]
    assert not sub(q.D(P,q.fn)-(-6-2*v-2*a+y/8)*P-48*v**5*y)[0]
    print('shifted W defect',sub(q.map(q.D(W,q.fn),K=K-W)))
def main():
    q=fullnormal(setup(),20,val=fmpq(-3,4))
    graph(q)
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

