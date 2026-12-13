"""End-to-end test against both S6 cylindrical controls through degree four.
Construct physical jets first, including the angle translation and area
change. Then specialize the free immersion polynomials from disk.py.
"""
from flint import fmpq, fmpq_mpoly_ctx
from disk import Disk

C = fmpq_mpoly_ctx.get(['x','y'])
x, y = C.gens()
zero, one = C.constant(0), C.constant(1)


def trunc(f, n, low=0):
    return C.from_dict({m:a for m,a in f.to_dict().items() if low <= sum(m) <= n})


def euler(f):
    return x*f.derivative(0)+y*f.derivative(1)


def control(mode):
    # In the inputs x,y temporarily stand for R-1,Z in a unit-radius tube.
    t = (1+x)**2
    if mode == 'V':
        H = (t-1)**4+(t/2-24*t*(t-1)**2)*y**2+(48*t*t-32*t)*y**4-64*t*y**6/5
    else:
        logt = 2*sum(((-1)**(i-1)*x**i/i for i in range(1,7)),zero)
        H = (t-1)**2/8+3*((t*t/2+t)*logt-5*t*t/4+t+one/4)/2-3*(t*logt-t+1)*y**2+y**4
    H = trunc(H,6)
    U,V = H.derivative(0),H.derivative(1)
    # Cylindrical Grad-Shafranov through degree 4, with the factor R cleared.
    assert not trunc((1+x)*(U.derivative(0)+V.derivative(1))-U-(1+x)**3,4)
    H = trunc(H,5)
    # Need strength to degree 4. Taking gradients before truncation is essential.
    Q = trunc(1+U*U+V*V,4)
    # Now x denotes strength minus one, y still the physical height.
    u = zero
    for m in range(1,5):
        error = trunc((1+x)**2*(1+u)**2-Q.compose(u,y),m)
        assert not trunc(error,m-1)
        u -= error/2
    assert not trunc((1+x)**2*(1+u)**2-Q.compose(u,y),4)
    area = -trunc((1+x)**2*(1+u)*u.derivative(0),3).integral(1)
    assert trunc(area,1)==y
    # Invert area(x,height) -> y, with y now the unit disk area coordinate.
    height = y
    for m in range(2,5):
        error = trunc(area.compose(x,height)-y,m)
        assert not trunc(error,m-1)
        height -= error
    assert not trunc(area.compose(x,height)-y,4)
    u = trunc(u.compose(x,height),4)
    R = 1+u
    det = u.derivative(0)*height.derivative(1)-u.derivative(1)*height.derivative(0)
    assert not trunc(1+(1+x)**2*R*det,3)
    flux = trunc(H.compose(u,height),5)
    # Radial gauge l=phi+f, so E f=(Psi_Z E R-Psi_R E Z)/R.
    radial = trunc(trunc(V,4).compose(u,height)*euler(u)-trunc(U,4).compose(u,height)*euler(height),4)
    f = zero
    for m in range(2,5):
        f += trunc(radial-R*euler(f),m,m)/m
    assert not trunc(R*euler(f)-radial,4)
    assert trunc(f,1)==zero
    # Unit-circle normal, vertical and tangent displacements in the frame at l.
    return flux, trunc(1-R*(1-f*f/2),4), height, trunc(-R*f,4)


def compare(mode, physical, sign, radius):
    H,n,v,w = physical
    scale = fmpq(radius)
    move = lambda g:g.compose(x,y/(scale**2))
    # Reflection in physical height reverses Psi and the gauge displacement.
    H,n,v,w = sign*scale*move(H),move(n),scale**2*move(v),sign*scale*move(w)
    h,b = (sign*scale,0) if mode=='L' else (0,sign/scale**3)
    k = 1/scale
    I = sign*k/2
    assert trunc(H,2)==(h*x**2+b*y**2)/2
    coeff = lambda i,j:H.to_dict().get((i,j),0)
    # Use free b and its reciprocal here to check both signs and a nonunit scale.
    r = Disk(mode,4)
    r.run()
    values = dict(K=k*k,r=scale**2,x=x,z=y,b=b,ib=1/b if b else 0,h=h,I=I,P=-2*I,
                  t0=b*scale**2-I,a=6*coeff(3,0),d=2*coeff(2,1),e=2*coeff(1,2),j=6*coeff(0,3))
    values.update({f'H{m-j}{j}':coeff(m-j,j) for m in (4,5) for j in range(m+1)})
    # The tilt, all other jets and f_m on the binormal chart vanish by
    # stationarity and height(x,0)=0. The two profiles are affine in H.
    images = [values.get(a,0) for a in r.names]
    images = [g if type(g)==type(x) else C.constant(g) for g in images]
    ev = lambda g:g.compose(*images)
    assert not ev(r.D(r.s))
    assert not ev(r.tau)
    assert H==sum((ev(z) for z in r.H.values()),zero)
    for m in range(1,5):
        out = tuple(ev(g) for g in r.vec[m])
        assert out==tuple(trunc(g,m,m) for g in (n,v,w)),(mode,m,out)
        if r.L and m>1:
            assert not ev(r.der[f'f{m}'])
    for key,row in r.rows.items():
        assert not ev(row),(key,ev(row))
    print(mode,'radius',radius,'sign',sign,'H =',H)
    print('  All displacements, terminal conditions and curl rows through R4 match.')


if __name__=='__main__':
    for mode in ('L','V'):
        physical = control(mode)
        for sign,radius in [(1,1),(-1,2)]:
            compare(mode,physical,sign,radius)
    print('S6 CONTROLS PASS')
