"""Referee's independent exporter. Solve for the Cartesian components in
the orthonormal core frame using the physical field and fixed disk coordinates.
No X157 imports before the last comparison.
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/review/derive.py
"""
from flint import fmpq_mpoly_ctx
from math import factorial


def derive(mode):
    rod = mode == 'rod'
    n = 2 if mode == 'slice' else 5 if rod else 4
    V = mode == 'V'
    names = 'x y k i s h I P P1 A1 a d e j f2 f3 f4'.split()
    names += [f'H{r-j}{j}' for r in (4,5) for j in range(r+1)]
    names += [a+str(r) for a in 'pt' for r in range(10)]
    if rod: names += 'E c ic v f5 H60 P2 A2'.split()
    C = fmpq_mpoly_ctx.get(names)
    g = dict(zip(names,C.gens()))
    x,y,k,i,s,h,I,P,P1,A1,a,d,e,j = C.gens()[:14]
    o = C.constant(0)
    one = C.constant(1)
    h = o if V else h
    b = int(V)
    if V: a = o
    if mode == 'L': j = o
    p,t = g['p0'],g['t0']
    tau = t+I-b*i**2
    unit = k*i-1
    def red(f):
        if not f: return o
        if rod:
            while f.degrees()[names.index('p0')]>=2:
                q,r=divmod(f,p*p)
                f=q*p2+r
            f=divmod(f,c*ic-1)[1]
        return divmod(f,unit)[1]
    def diff(f,r): return f.derivative(r)
    # At fixed x,y the frame is T,N,L. The equation for s' will
    # be solved below using the antisymmetric transverse derivative.
    vel = {2:k*(p+b*s),3:-i*(p+b*s),4:o}
    vel.update({names.index(a+str(l)):g[a+str(l+1)] for a in 'pt' for l in range(9)})
    if rod:
        c,ic,v,E=[g[n] for n in ('c','ic','v','E')]
        h,d,e,j=one,o,o,o
        t=(v+c*i**2)/2
        tau=t+I
        p2=E-k**2/4-t*t
        vel[names.index('p0')]=c*i**2*t-k*k/4
    def D(f):
        degs = f.degrees()
        assert max(degs[names.index(u)] for u in ('p9','t9')) <= 0
        return red(sum((diff(f,r)*c for r,c in vel.items() if degs[r]>0),o))
    def dot(v,w): return sum((a*b for a,b in zip(v,w)),o)
    def det(u,v,w):
        return sum(u[l]*(v[l-2]*w[l-1]-v[l-1]*w[l-2]) for l in range(3))
    def col(r,a): return [diff(f,a) for f in X[r+1]]
    def dl(r):
        if r == 0: return [one,o,o]
        T,N,L = X[r]
        return [D(T)-k*N,D(N)+k*T-tau*L,D(L)+tau*N]
    # B = A_long X_l + A_x X_x + A_y X_y. Determine A_long=Fq and
    # c=curl beta directly by a A_long + Lambda F Euler(H)=F,
    # F c + p_H + a_H A_long=0. Only c through n-1 is needed.
    H = [o,o,(h*x*x+b*y*y)/2,(a*x**3+3*d*x*x*y+3*e*x*y*y+j*y**3)/6]
    for r in range(4,n+2):
        H.append(g[f'H{r}0']*x**r if rod else sum(
            g[f'H{r-l}{l}']*x**(r-l)*y**l for l in range(r+1)))
    F = [one,2*x,x*x]+[o]*n
    pair = [one,o]+[(-2*I-P)*H[r] for r in range(2,n+1)]
    if n >= 4: pair[4] += A1*H[2]**2/2
    if n == 5: pair[5] += A1*H[2]*H[3]
    R = [r*f for r,f in enumerate(H)]
    conv = lambda a,b,r: sum((u*b[r-l] for l,u in enumerate(a) if 0<=r-l<len(b)),o)
    FR = [conv(F,R,r) for r in range(n+1)]
    ax = [-sum(F[l]*diff(H[r-l],1) for l in range(r+1)) for r in range(n+2)]
    ay = [sum(F[l]*diff(H[r-l],0) for l in range(r+1)) for r in range(n+2)]
    al, lam = [],[]
    for r in range(n+1):
        al.append(F[r]-conv(al,pair,r)-conv(FR,lam,r))
        if r<n:
            lam.append(((2*I+P)*al[r]-P*int(r==0)-P1*H[r]-A1*conv(al,H,r)
                        -sum(F[l]*(r-l+2)*lam[r-l] for l in range(1,r+1)))/(r+2))
            if r==4: lam[-1]-=(g['P2']+g['A2'])*H[2]**2/6
    X = {1:[o,i*x,k*(y+s*x)]}
    B = [[one,o,o]]
    def field(r):
        return [red(sum(al[l]*dl(r-l)[a]+ax[l+2]*col(r-l-1,0)[a]+ay[l+2]*col(r-l-1,1)[a]
                        for l in range(r))+al[r]*dl(0)[a]) for a in range(3)]
    def pairerr(r,a):
        return red(sum(dot(B[l],col(r-l,a)) for l in range(1,r+1))
                   + (col(r,a)[0] if r+1 in X else o)
                   - lam[r-1]*(x if a else -y))
    def curl(r):
        # Curl of the covector *error divided by F*, to compare free
        # polynomials even if all preceding curl constraints are dropped.
        return red(sum((-1)**(r-l)*(r-l+1)*(diff(x**(r-l)*pairerr(l,1),0)
            -diff(x**(r-l)*pairerr(l,0),1)) for l in range(1,r+1)))
    B.append(field(1))
    vel[4] = red(-i*i*curl(1))
    B[1] = field(1)
    assert not curl(1) and not red(vel[4]+h+b*(s*s+i**4)+2*(tau-I)*i**2)
    rows,fs = {},{}
    for r in range(2,n+1):
        T = -red(x*pairerr(r-1,0)+y*pairerr(r-1,1))/r
        X[r] = [T,o,o]
        B.append(field(r))
        N = red(i*(sum(dot(B[l],B[r-l]) for l in range(r+1))-F[r])/2)
        X[r][1] = N
        # det(X_l,X_x,X_y) = 1/F
        jac = red(sum(det(dl(l),col(u,0),col(r-1-u-l,1))
                  for l in range(r) for u in range(r-l))-(-1)**(r-1)*r*x**(r-1))
        L = -red(k*jac).integral(1)
        L -= L.compose(x,-s*x,*C.gens()[2:])
        X[r][2] = red(L)
        B[r] = field(r)
        # Arrays at fixed x,y. Convert only the scalar constraints to
        # the lane convention by their Taylor coefficients on y=-sx.
        def coeffs(f):
            out = []
            for l in range(r):
                out.append(red(f.compose(one,-s,*C.gens()[2:]))/factorial(l))
                f = diff(f,1)
            return out
        q = coeffs(curl(r))
        if V:
            fs[r] = f = red(i*i*q[1]/(r*(r-1)))
        else:
            f = g[f'f{r}']
            fs[r] = vel[names.index(f'f{r}')] = red(-i*i*q[0]/r)
        X[r][2] += k*x**r*f
        B[r] = field(r)
        rows[r] = coeffs(curl(r))
        assert not rows[r][b]
        assert not red(sum(dot(B[l],B[r-l]) for l in range(r+1))-F[r])
    if not V:
        assert not red(rows[2][1]-4*D(p*p+t*t+k*k/4)-k*k*(d-2*s*e+s*s*j)-i*i*j)
    if rod:
        assert not any(rows[2])
        sub=g.copy()
        for l,key,mult in [(3,'P',8),(4,'A1',-2),(5,'P1',4)]:
            res=[red(f.compose(*sub.values())) for f in rows[l]]
            assert not any(res[2:])
            f=res[1]
            assert f.derivative(key)==mult*c*p*i**2
            q,rem=divmod(f.subs({key:0}),p*i**2)
            assert not rem
            value=red(-ic*q/mult)
            assert all(value.degrees()[names.index(u)]<=0 for u in
                'x y k i s p0 f2 f3 f4 f5'.split())
            sub[key]=value
            assert not red(f.compose(*sub.values()))
            print('pure strength degree',l,'pivot after removing p/k^2',mult*c,
                  'terms in',key,len(value))
        print('R2 to R5 zero with prescribed derivatives, c invertible. Means untested.')
        return
    # Only here use lane outputs.
    from disk import Disk
    class Source(Disk):
        def make_H(self):
            super().make_H()
            if mode=='slice': self.H[3]+=self.g['j']*(self.z-self.s*self.x)**3/6
    src = Source('V' if V else 'L',n,bc=1)
    src.run()
    sub = dict(g,K=k*k,r=i*i,X=-b*s,b=C.constant(b),ib=C.constant(b),z=y+s*x,h=h)
    def ev(v): return red(v.compose(*[sub.get(a,o) for a in src.names]))
    for r in range(2,n+1):
        N,L,T = src.vec[r]
        assert all(not red(f-t) for f,t in zip(X[r],[ev(T),i*ev(N),k*ev(L)]))
        if not V: assert fs[r] == ev(src.der[f'f{r}'])
        assert all(q==ev(src.rows.get((r,l),src.zero)) for l,q in enumerate(rows[r]))
        print(mode,r,'all components and free residuals agree',list(map(len,rows[r])),flush=True)

if __name__ == '__main__':
    for mode in ('slice','L','V','rod'):
        derive(mode)
