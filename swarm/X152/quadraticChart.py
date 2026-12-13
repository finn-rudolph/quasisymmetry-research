"""Degree-two forcing in the signed p chart. See quadratic.md."""
from rates import build
from transfer import raw,delta,reduced,lower

def run():
    r,q=build()
    y,p,k,L,I,x,n,h,W,gi,c,d=r.get('Y p k L I2 X n h W Gi c d')
    def diff(f):
        return delta(r,r.sub(f,a=r.z,b=r.z),'c d')
    assert not diff(r.d['A'])
    assert diff(r.d['W1'])==-d*gi/2
    assert diff(r.red(k*k*gi*q))==r.red(gi*(
        2*c*k*k*(p-x)+d*(-8*y+2*p*x*h*k*k-2*W+7*L*L*n+2*k*k*n-2*I)))
    print('polar source equations PASS')
    r,rows=raw()
    F=reduced(r,rows)
    N=lower(r,F,rows['C43'])
    plus=delta(r,r.sub(N,**{i:r.z for i in 'a b a3 b3 c3 d3'.split()}),'c d')
    c,d,p,t,x,k,L,h,n,I,pp,b02,p1,t1=r.get('c d P0 T0 X k L h n I2 pp b02 P1 T1')
    predicted=(4*k*k*(c+d*x*h)*(p1-2*p*p)/15+4*c*x*p*k*k/5+
            c*(-4*t*n+19*L**2*n**2/5+4*k*k*n*n/15-4*n*I/15+4*b02/5+2*pp/5)
            +d*(-64*x*t/15+112*x*L**2*n/15+4*x*k*k*n/15-16*x*I/15+
                  112*p*t/15-148*p*L**2*n/15-4*p*k*k*n/5+8*p*I/5-32*t1/15))
    assert not r.red(plus-predicted)
    # Relative weights in p, k. Each term with coefficient c,d gains
    # -2 at p and k by factoring K/(G p^3) from 1/(G p^5).
    remainder=r.red(plus-4*k*k*(c+d*x*h)*(p1-2*p*p)/15-4*c*x*p*k*k/5)
    for mon in remainder.to_dict():
        assert mon[r.idx['c']]+mon[r.idx['d']]==1
        levels=[mon[r.idx['k']]-mon[r.idx['L']],
                sum(mon[r.idx[i]] for i in ['X','P0','T0'])+2*mon[r.idx['T1']]]
        assert max(levels)<=2 and min(levels)<2
    print('N change and strict remainder PASS')
if __name__=='__main__':
    try:run()
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)
