"""A finite-order check of the proposed disk construction, not an existence certificate.

All series coefficients are rational in z=x+iy and w=x-iy.  The code uses
pullback by Hamiltonian flows and the flat disk Dirichlet inverse at e=0.
Only the last two diagnostics use floating point.  Run through swarm/sw run.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from qslib.acceptance import killing_defect

N = int(sys.argv[1]) if len(sys.argv)>1 else 12
one, z, w = {(0, 0): Q(1)}, {(1, 0): Q(1)}, {(0, 1): Q(1)}


def add(*args):
    out = {}
    for p in args:
        for a, c in p.items():
            out[a] = out.get(a, 0) + c
    return {a: c for a, c in out.items() if c}


def mult(p, q):
    out = {}
    for (i, j), c in p.items():
        for (r, s), d in q.items():
            key = (i+r, j+s)
            out[key] = out.get(key, 0) + c*d
    return {a: c for a, c in out.items() if c}


def scale(p, c):
    return {a: c*d for a, d in p.items()} if c else {}


def conj(p):
    return {(j, i): v for (i, j), v in p.items()}


def dz(p):
    return {(i-1, j): c*i for (i, j), c in p.items() if i}


def dw(p):
    return conj(dz(conj(p)))


def dx(p):
    return add(dz(p), dw(p))


# A series is a list of polynomials indexed by powers of the thickness.
def coeff(f, g, n):
    return add(*(mult(f[j], g[n-j]) for j in range(n+1)))


def pull(f, generator, n):
    """Truncate exp(e^n D) through order N for D=-{beta,.}, generator=i beta."""
    p, q = dz(generator), dw(generator)
    result = f.copy()
    for j, term in enumerate(f):
        for k in range(1, (N-j)//n+1):
            term = scale(add(mult(p, dw(term)), scale(mult(q, dz(term)), -1)), Q(2, k))
            if not term:
                break
            result[j+n*k] = add(result[j+n*k], term)
    return result


def jet(A, H, n):
    """[e^n] (div(a grad A) - H(A)*(1+e^2 grad A.a.grad A))."""
    weight = [one]
    for k in range(1, n+1):
        weight.append(scale(mult(weight[-1], add(z,w)), Q(-1,k)))
    x = [dx(v) for v in A]
    iy = [add(dw(v), scale(dz(v), -1)) for v in A]
    wx = [coeff(weight, x, j) for j in range(n+1)]
    LA = add(dx(wx[n]), scale(dz(dw(A[n])), 4), scale(dx(x[n]), -1))
    D = [one, {}]
    for j in range(n-1):
        D.append(add(coeff(wx, x, j), scale(coeff(iy, iy, j), -1)))
    # H[j][k] is the coefficient of e^j A^k.
    HA = [{} for _ in range(n+1)]
    power = [one] + [{} for _ in range(n)]
    for k in range(1+max(max(h, default=0) for h in H[:n+1])):
        last = n-min(i for i,h in enumerate(H[:n+1])
                     if any(t>=k for t in h))
        if k:
            power = [coeff(A,power,j) for j in range(last+1)]
        for j, h in enumerate(H[:n+1]):
            if k in h:
                for i in range(n+1-j):
                    HA[i+j] = add(HA[i+j], scale(power[i], h[k]))
    return add(LA, scale(coeff(HA, D, n), -1))


def solve_disk():
    A = [{(1,1): Q(1,2)}] + [{} for _ in range(N)]
    X = [z] + [{} for _ in range(N)]  # inverse disk map Q1+i Q2
    H = [{0:Q(2)}] + [{} for _ in range(N)]
    for n in range(1,N+1):
        residual = jet(A,H,n)
        generator = {}
        for (i,j),c in residual.items():
            if i == j:
                H[n][i] = c*2**i
                continue
            # Solve Delta u = -Q residual, u=0 on zw=1.  Divide by
            # i*(i-j) for the angular primitive, storing i times beta.
            coef = -c/(4*(i+1)*(j+1)*(i-j))
            mode = {(i+1,j+1):coef,(max(i-j,0),max(j-i,0)):-coef}
            generator = add(generator, mode)
        if add(generator,conj(generator)):
            raise ArithmeticError("non-real Hamiltonian")
        A, X = pull(A,generator,n), pull(X,generator,n)
        if any(i+j>n+2 or (i+j-n)%2 for i,j in A[n]):
            raise ArithmeticError(f"invalid action polynomial degree or parity at order {n}")
        print("constructed degree",n,"action terms",len(A[n]),flush=True)
    xbar = list(map(conj,X))
    Xz, Xw = list(map(dz,X)), list(map(dw,X))
    bz, bw = list(map(dz,xbar)), list(map(dw,xbar))
    for n in range(N+1):
        det = add(coeff(Xz,bw,n),scale(coeff(Xw,bz,n),-1))
        action = scale(coeff(X,xbar,n), Q(1,2))
        # Evaluate the full boundary Laurent polynomial, not a sample.
        boundary = {}
        for (i,j),v in A[n].items():
            boundary[i-j] = boundary.get(i-j,0)+v
        if (det != (one if n==0 else {}) or action != A[n] or jet(A,H,n) or
            any(v != (Q(1,2) if n==0 and k==0 else 0) for k,v in boundary.items())):
            raise ArithmeticError(f"coefficient test failed at degree {n}")
    print(f"PASS exact orders 0..{N}: determinant, action, boundary and projected equation")
    print("A[1] in (z,w):", A[1])
    print("H[0:5] in powers of A:", H[:5])
    return X,H


def collapse(X,e,order,cast):
    data = {}
    for j, p in enumerate(X[:order+1]):
        for a,v in p.items():
            data[a] = data.get(a,0)+e**j*cast(v.numerator)/v.denominator
    return data


def derivatives(X):
    def dy(p):
        return scale(add(dz(p),scale(dw(p),-1)),1j)
    return X,dx(X),dy(X),dx(dx(X)),dy(dx(X)),dy(dy(X))


def evaluate(polys, zz):
    ww = zz.conjugate()
    return tuple(sum(c*zz**i*ww**j for (i,j),c in p.items()) for p in polys)


def invariants(data, e, R):
    z0, qx, qy, qxx, qxy, qyy = data
    dot = lambda p,q: (p.conjugate()*q).real
    A = dot(z0,z0)/2
    Ax,Ay = dot(z0,qx),dot(z0,qy)
    Axx,Axy,Ayy = dot(qx,qx)+dot(z0,qxx), dot(qx,qy)+dot(z0,qxy), dot(qy,qy)+dot(z0,qyy)
    det = (qx.conjugate()*qy).imag
    D = 1+e**2*((Ax/R)**2+Ay**2)
    L = (Axx-2*e*Ax)/R**2 + Ayy
    return A,Ax,Ay,Axx,Axy,Ayy,det,D,L


def mp_test(X,H):
    mp.mp.dps=60
    cast=mp.mpf
    e=cast(1)/25
    print("60-digit arithmetic, thickness 1/25. Maximum sampled residuals over 60 disk points.")
    print("order    |det-1|      |L A - H(A) D|")
    for n in sorted({min(i,N) for i in (4,8,N)}):
        poly=derivatives(collapse(X,e,n,cast))
        p=collapse(H,e,n,cast)
        dmax=lmax=0
        for r in [1,3,5,7,9]:
            for i in range(12):
                zz=mp.mpc(r)/10*mp.expjpi(mp.mpf(i)/6)
                A,_,_,_,_,_,det,D,L=invariants(evaluate(poly,zz),e,mp.exp(e*zz.real))
                dmax=max(dmax,abs(det-1))
                lmax=max(lmax,abs(L-sum(v*A**k for k,v in p.items())*D))
        print(n, mp.nstr(dmax,9),mp.nstr(lmax,9))
    if N>=12 and (dmax>mp.mpf('1e-13') or lmax>mp.mpf('1e-13')):
        raise ArithmeticError("finite-order disk check failed")


def surface(poly, H, e, s):
    theta,phi = [v.ravel() for v in np.meshgrid(np.arange(24)*np.pi/12,
                                                np.arange(12)*np.pi/6)]
    # Smooth flat tilt with two double zeros.  s ranges up to 0.4.
    w = lambda a: 25*a*np.exp(-0.01/a)*(a-0.08)**2*(a-0.24)**2
    dw = w(s+1e-24j).imag/1e-24
    c,si = np.cos(theta-phi),np.sin(theta-phi)
    target = np.sqrt(2*(s+w(s)*c))*np.exp(1j*theta)
    zz = target.copy()
    for _ in range(6):
        q,qx,qy = evaluate(poly[:3],zz)
        diff = q-target
        zz -= ((diff.conjugate()*qy).imag+1j*(qx.conjugate()*diff).imag)/(qx.conjugate()*qy).imag
    result = evaluate(poly,zz)
    q,qx,qy = result[:3]
    x,y = zz.real,zz.imag
    R = np.exp(e*x)
    A,Ax,Ay,Axx,Axy,Ayy,det,D,L = invariants(result,e,R)
    H0 = sum(v*A**k for k,v in H.items())
    I = np.exp(-e**2*sum(v*A**(k+1)/(k+1) for k,v in H.items()))
    Ix,Iy = -e**2*H0*I*Ax, -e**2*H0*I*Ay
    # Components and derivatives wrt x,y in the cylindrical frame.
    br,bt,bz = -e*I*Ay/R,I/R,e*I*Ax/R**2
    bx = np.array([-e*(Ix*Ay+I*Axy)/R-e*br,Ix/R-e*bt,e*(Ix*Ax+I*Axx)/R**2-2*e*bz]).T
    by = np.array([-e*(Iy*Ay+I*Ayy)/R,Iy/R,e*(Iy*Ax+I*Axy)/R**2]).T
    B = np.array([br,bt,bz]).T
    bp = np.array([-bt,br,0*br]).T
    sino,coso = np.sin(phi),np.cos(phi)
    zero = 0*phi
    rot = np.array([[coso,-sino,zero],[sino,coso,zero],[zero,zero,1+zero]]).transpose(2,0,1)
    xyz = np.array([R*coso,R*sino,e*y]).T
    dB = np.array([bx/(e*R[:,None]), bp/R[:,None], by/e]).transpose(1,2,0)
    theta_x,theta_y=(qx/q).imag,(qy/q).imag
    gs = (np.array([(Ax+w(s)*si*theta_x)/(e*R),-w(s)*si/R,
                    (Ay+w(s)*si*theta_y)/e])/(1+dw*c)).T
    apply = lambda u: np.einsum('nij,nj->ni',rot,u)
    data = dict(x=xyz,B=apply(B),gpsi=apply(gs),dB=rot@dB@rot.transpose(0,2,1))
    mag = np.linalg.norm(B,axis=1)
    gradF = 2*np.einsum('ni,nij->nj',B,dB)
    dot = lambda r,v: np.sum(r*v,axis=1)
    a,b = dot(np.cross(B,gs),gradF), dot(B,gradF)
    defect = np.linalg.norm(a-b*float(a@b)/float(b@b))/np.linalg.norm(a)
    curl = np.stack([dB[:,2,1]-dB[:,1,2],dB[:,0,2]-dB[:,2,0],dB[:,1,0]-dB[:,0,1]],axis=1)
    vals = [np.max(abs(q-target)),np.max(abs(np.trace(dB,axis1=1,axis2=2))),
            np.max(np.linalg.norm(np.cross(curl,B),axis=1)),np.max(abs(dot(B,gs)))]
    if min(1+dw*c)<=0 or max(vals)>1e-12 or not np.all(np.isfinite(vals)):
        raise ArithmeticError("sample check failed "+str(vals))
    print(f"{s:.2f}  {mag.min():.7f}  {(mag.max()-mag.min())/mag.mean():.4e}  {defect:.4e}",
          "  ".join(f"{v:.2e}" for v in vals))
    return data


def screen(X,H):
    e=1/25
    poly=derivatives(collapse(X,e,N,float))
    p=collapse(H,e,N,float)
    print("Float64, 24 by 12 samples per leaf. Target levels 0.08, 0.24.")
    print("s     min|B|    Bvar        two-term   map error  max|divB| max|JxB| max|B.grad s|")
    leaves = [surface(poly,p,e,s) for s in [0.08,0.24,0.04,0.16,0.31,0.38]]
    for count in [2,6]:
        d={k:np.concatenate([leaf[k] for leaf in leaves[:count]]) for k in leaves[0]}
        print(f"killing_defect(B,s) over first {count} levels: {killing_defect(d)['defect']:.5e}")
    k=np.column_stack((-d["x"][:,1],d["x"][:,0],np.zeros(len(d["x"]))))
    lie=np.einsum('nij,nj->ni',d["dB"],k)-np.cross([0,0,1],d["B"])
    print(f"max |Lie_rotation B| over volume samples: {np.linalg.norm(lie,axis=1).max():.4e}")


if __name__ == "__main__":
    try:
        X,H = solve_disk()
        mp_test(X,H)
        if N>=12:
            screen(X,H)
        print("Finished. Finite jet and samples only. No certification at positive thickness.")
    except Exception as err:
        print(f"INCOMPLETE: {err}", file=sys.stderr)
        sys.exit(3)

