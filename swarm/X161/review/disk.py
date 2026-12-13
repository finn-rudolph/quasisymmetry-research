"""Referee derivation on the real Cartesian disk. No imports from a disk engine.

Run from the project root. Use shifted p,Y jets throughout. The last function
alone imports the submitting code, after generation, to compare polynomials.
"""
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq_mpoly

names = ('x y k L n h X I2 I4 pp pp2 b20 b11 b02 c30 c21 c12 '
         'e40 e31 e22 e13 e04 a b c d a3 b3 c3 d3').split()
names += [f'{var}{i}' for var in 'PT' for i in range(10)]
ring = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ring.gens()))
zero, one = ring.constant(0), ring.constant(1)
x,y,k,L,n,h,X,I2,I4,pi,pi2 = ring.gens()[:11]
p,Y = g['P0'],g['T0']
q = x*x+y*y
tau = I2+Y-n*L**2
dx,dy = (lambda f:f.derivative(0)),(lambda f:f.derivative(1))
def rot(f):
    return x*dy(f)-y*dx(f)
def normal(f):
    return (f % (k*L-1)) % (n*h-1)
derived = dict(k=k*(p-X),L=L*(X-p),X=X**2+n*n*(1-L**4)+2*n*L**2*Y)
for name in 'PT':
    for i in range(9):
        derived[name+str(i)] = g[name+str(i+1)]
for co,si,index in [('a','b',1),('c','d',2),('a3','b3',1),('c3','d3',3)]:
    derived[co] = -index*n*g[si]
    derived[si] = index*n*g[co]
def D(f):
    degrees = dict(zip(names,f.degrees()))
    assert max(degrees['P9'],degrees['T9']) <= 0
    return normal(sum((f.derivative(names.index(a))*v for a,v in derived.items()
                       if degrees[a]>0),zero))

def conv(a,b,m):
    return sum((v*b[m-i] for i,v in a.items() if m-i in b),zero)

def source():
    # Homogeneous terms of strength and its inverse square
    u = g['b20']*x*x+g['b11']*x*y+g['b02']*y*y
    v = g['c30']*x**3+g['c21']*x*x*y+g['c12']*x*y*y
    r = sum(g[f'e{4-i}{i}']*x**(4-i)*y**i for i in range(5))
    sq = {0:one,1:-2*x,2:3*x*x-2*u,3:6*x*u-4*x**3-2*v,
          4:5*x**4-12*x*x*u+6*x*v+3*u*u-2*r}
    mean2 = (3-pi-2*(g['b20']+g['b02']))*q/2
    H = {0:one,2:-pi*q/2,4:-q*(pi2*q+pi*mean2)/4}
    S = {i:conv(H,sq,i) for i in range(5)}
    moving = {1:g['a']*x+g['b']*y,2:g['c']*(x*x-y*y)+2*g['d']*x*y,
              3:q*(g['a3']*x+g['b3']*y)+g['c3']*x*(x*x-3*y*y)+g['d3']*y*(3*x*x-y*y)}
    rhs = {1:pi*S[1], 2:pi*(S[2]-mean2), 3:pi*S[3]+pi2*q*S[1]}
    # R^{-1} interpolated on the actual angular frequencies
    b = {1:-rot(rhs[1]),2:-rot(rhs[2])/4,3:-(10*rot(rhs[3])+rot(rot(rot(rhs[3]))))/9}
    for j in b:
        b[j] = h*b[j]+moving[j]
        assert not normal(D(b[j])+n*rot(b[j])-rhs[j])
    return S,H,b,{0:I2,2:q*I4}

def dot(a,b):
    return sum(u*v for u,v in zip(a,b))
def bracket(a,b):
    return dx(a)*dy(b)-dy(a)*dx(b)
def disk(norm=False):
    S,H,b,Iq = source()
    W = {0:(zero,zero,one)}
    V = {}
    def put(m,a,c,f):
        V[m] = (a,c,f)
        W[m] = tuple(normal(D(t)+n*rot(t)+frame) for t,frame in
                     zip(V[m],(k*f-tau*c,tau*a,-k*a)))
    def jac(j):
        # det(X_x,X_y,W), by brackets of frame components
        f = -S[j]
        for i,u in V.items():
            for l,v in V.items():
                z = W.get(j+2-i-l)
                if z:
                    f += sum(z[a]*bracket(u[(a+1)%3],v[(a+2)%3]) for a in range(3))
        return normal(f)
    def radius(j):
        return normal(sum(i*dot(v,W[j-i]) for i,v in V.items() if i<=j)-q*conv(S,b,j-2))
    def axial(j):
        f = sum(dot(W[l],W[j-l]) for l in range(j+1))-conv(S,H,j)
        if not norm:
            f -= n*(sum(dot(W[j-l],map(rot,V[l])) for l in V if l<=j)-q*conv(S,Iq,j-2))
        return normal(f)
    def obstruction(m):
        # d(W.dX) = sum dW_i wedge dX_i. The degree m+1 gradient drops.
        a = sum(bracket(u,v) for i,z in V.items() if m+1-i in W
                for u,v in zip(W[m+1-i],z))
        return normal((a+rot(conv(S,b,m-1)))/(m+1)-conv(S,Iq,m-1))
    def polar(f,m):
        tab = [dict() for _ in range(m)]
        for exps,coeff in f.to_dict().items():
            assert exps[0]+exps[1]==m-1
            tab[exps[1]][(0,0)+exps[2:]] = coeff
        return [ring.from_dict(a) for a in tab]
    put(1,L*x,k*(y-h*X*x),zero)
    assert not (jac(0) or axial(1) or obstruction(1))
    ans = {}
    for m in range(2,5):
        tangent = -radius(m)/m
        put(m,zero,zero,tangent)
        a = normal(axial(m)*L/2)
        put(m,a,zero,tangent)
        c = normal(-k*jac(m-1)).integral(1)
        put(m,a,c,tangent)
        before = polar(obstruction(m),m)
        f = normal(L*h*(m+1)*before[1]/(m*(m-1)))
        put(m,a,c+x**m*f,tangent)
        assert not (jac(m-1) or axial(m) or radius(m))
        after = polar(obstruction(m),m)
        assert not after[1] and after[2:]==before[2:]
        assert after[0]-before[0]==normal(k*m*(D(f)-(p+X)*f)/(m+1))
        ans[f'Q{m}'] = normal((m-1)*n*after[0])
        for i in range(2,m):
            ans[f'C{m}{i}'] = after[i]
    assert ans['Q2']-ans['Q2'].subs({'a':0,'b':0}) == 2*(p*g['a']+n*g['b'])/3
    return ans

def combinations(raw):
    # Tables are definitions. Differentiate every full row in this ring.
    base = Path('swarm/X151')
    def read(f):
        return fmpq_mpoly(f.replace('ki','L').replace('nu','n').replace('ni','h').replace('x','X'),ring)
    def deriv(v,j):
        for _ in range(j):
            v = D(v)
        return v
    Q,C,M,N = (raw[z] for z in ('Q2','C32','Q3','C43'))
    C0 = C
    C -= k*k*h*(D(D(Q))+X*D(Q)-5*(X*X+n*n)*Q)/8
    C = normal(C)
    for line in (base/'row_lifts.txt').read_text().splitlines():
        if line.startswith(('MQ','MC')):
            key,expr = line.split(' ',1)
            M += read(expr)*deriv(Q if key[1]=='Q' else C0,int(key[2]))
    cols = dict(Q=Q,C=C,M=normal(M))
    for line in (base/'drop43.txt').read_text().splitlines():
        key,expr = line.split(' ',1)
        if key=='jet':
            i,expr = expr.split(' ',1)
            key = 'Q'+'1'*int(i)
        if key[0] in cols and not key[1:].strip('1'):
            N -= read(expr)*deriv(cols[key[0]],len(key)-1)
    return dict(**cols,N=normal(N))

def compare():
    longitudinal = disk(False)
    reduced = combinations(longitudinal)
    norm = disk(True)
    import rows
    r,raw = rows.transfer.raw()
    def translate(poly):
        deg = dict(zip(r.names,poly.degrees()))
        assert all(s in g and s not in ('x','y') for s,v in deg.items() if v>0)
        return normal(poly.compose(*(g.get(z,zero) for z in r.names)))
    for tag,group in [('longitudinal',longitudinal),('combination',reduced),('norm',norm)]:
        if tag=='norm':
            r.norm = True
            raw = r.compute(4)
        if tag=='combination':
            raw = rows.combine(r,{z:raw[z] for z in rows.inputs})
        for key,f in group.items():
            delta = translate(raw[key])-f
            print(tag,key,len(f),'differences',len(delta))
            assert not delta
    for z,f in r.d.items():
        assert D(g[z])==translate(f)
    print('derivations agree')
    print('PASS')

if __name__=='__main__':
    try:
        compare()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
