"""Referee exporter for 19 on a plateau, through P5.
Direct exterior derivative, using F as longitudinal and volume slot.
Only the final compare() imports another implementation.
"""
from flint import fmpq_mpoly_ctx
from itertools import permutations

profiles="b20 b11 b02 c30 c21 c12 e40 e31 e22 e13 e04 I2 I4 pp pp2".split()
osc="a b c d a3 b3 c3 d3".split()
names="u v k ki x nu ni".split()+profiles+osc+[f"{s}{i}" for i in range(10) for s in "PT"]
ring=fmpq_mpoly_ctx.get(names)
g=dict(zip(names,ring.gens()))
u,v,k,h,x,n,r=ring.gens()[:7]
zero,one=ring.constant(0),ring.constant(1)
p,Y=g['P0'],g['T0']
tau=g['I2']+Y-n*h*h
q=u*u+v*v
def norm(f):
    return f%(h*k-1)%(r*n-1)
def du(f): return f.derivative("u")
def dv(f): return f.derivative("v")
def rot(f): return u*dv(f)-v*du(f)
def D(f):
    assert not (f.derivative("T9") or f.derivative("P9"))
    z=(p-x)*(k*f.derivative("k")-h*f.derivative("ki"))
    z+=(x*x+n*n*(1-h**4)+2*n*Y*h*h)*f.derivative("x")
    for s in "PT":
        for i in range(9):
            z+=f.derivative(s+str(i))*g[s+str(i+1)]
    for a,b,w in zip(osc[::2],osc[1::2],[1,2,1,3]):
        z+=n*w*(g[a]*f.derivative(b)-g[b]*f.derivative(a))
    return norm(z)

def mul(A,B,d):
    return sum((A[i]*B[d-i] for i in A if d-i in B),zero)

def source():
    B={0:one,1:u}
    for i,letter in enumerate("bce",2):
        B[i]=sum(g.get(f"{letter}{i-j}{j}",zero)*u**(i-j)*v**j for j in range(i+1))
    square={d:mul(B,B,d) for d in range(5)}
    pp,slope=g['pp'],g['pp2']
    J={0:g['I2'],2:g['I4']*q}
    H={0:one,2:-pp*q/2}
    S={}
    # solve b^2 S = H coefficient by coefficient
    for d in range(5):
        if d==4:
            mean=(S[2].subs({'u':1,'v':0})+S[2].subs({'u':0,'v':1}))/2
            H[4]=-(pp*mean+slope)*q*q/4
        S[d]=H.get(d,zero)-mul(square,S,d)
    G={d:z-n*q*J.get(d-2,zero) for d,z in H.items()}
    # Invert n R directly by matching monomials in degrees 1,2,3.
    a,b,c,d,e,f,t,y=map(g.get,osc)
    B1=pp*S[1]
    B2=pp*(S[2]-mean*q)
    B3=pp*S[3]+slope*q*S[1]
    def anti(z):
        return r*(v*du(z)-u*dv(z))
    z0=du(du(du(B3)))/6
    z1=du(du(dv(B3)))/2
    z2=du(dv(dv(B3)))/2
    z3=dv(dv(dv(B3)))/6
    A3=r*(-(z1+2*z3)*u**3/3+z0*u*u*v-z3*u*v*v+(z2+2*z0)*v**3/3)
    particular={1:anti(B1),2:anti(B2)/4,3:A3}
    for i,z in enumerate([B1,B2,B3],1):
        assert norm(n*rot(particular[i])-z)==0
    beta={1:particular[1]+u*a+v*b,2:particular[2]+c*(u*u-v*v)+2*d*u*v,
          3:particular[3]+q*(u*e+v*f)+t*u*(u*u-3*v*v)+y*v*(3*u*u-v*v)}
    return S,G,{i:mul(S,beta,i) for i in range(1,4)},{i:mul(S,J,i) for i in range(4)}

def export():
    S,G,rad,ang=source()
    X={1:(h*u,k*(v-x*r*u),zero)}
    F={0:(zero,zero,one)}
    W=dict(F)
    rows={}
    def update(d):
        a,b,c=X[d]
        F[d]=tuple(norm(z) for z in [D(a)+k*c-tau*b,D(b)+tau*a,D(c)-k*a])
        W[d]=tuple(norm(z+n*rot(t)) for z,t in zip(F[d],X[d]))
    def cov(d,partial):
        target=(u*rad.get(d-1,zero)-v*ang.get(d-1,zero) if partial==du else
                v*rad.get(d-1,zero)+u*ang.get(d-1,zero))
        return norm(sum((a*partial(b) for i in W if d+1-i in X
                         for a,b in zip(W[i],X[d+1-i])),zero)-target)
    def curl(m):
        return norm((du(cov(m,dv))-dv(cov(m,du)))/(m+1))
    def jac(d):
        total=-S[d]
        for i in X:
            for j in X:
                t=d+2-i-j
                if t not in F: continue
                for a,b,c in permutations(range(3)):
                    sign=1 if (b-a)%3==1 else -1
                    total+=sign*du(X[i][a])*dv(X[j][b])*F[t][c]
        return norm(total)
    update(1)
    for m in [2,3,4]:
        T=-(u*cov(m-1,du)+v*cov(m-1,dv))/m
        X[m]=(zero,zero,T)
        update(m)
        resid=sum(a*b for i in W for a,b in zip(W[i],F[m-i]))-mul(S,G,m)
        N=norm(h*resid/2)
        X[m]=(N,zero,T)
        update(m)
        L=norm(-k*jac(m-1)).integral('v')
        X[m]=(N,L,T)
        update(m)
        raw=curl(m)
        c1=dv(raw).subs({'u':1,'v':0})
        L+=norm(h*r*c1*(m+1)/(m*(m-1)))*u**m
        X[m]=(N,L,T)
        update(m)
        z=curl(m)
        assert not dv(z).subs({'u':1,'v':0})
        assert norm((m-1)*n*(z-raw).subs({'u':1,'v':0})-D(c1)+2*p*c1)==0
        rows[f'Q{m}']=norm((m-1)*n*z.subs({'u':1,'v':0}))
        for i in range(1,m):
            z=dv(z)/i
            if i>=2: rows[f'C{m}{i}']=z.subs({'u':1,'v':0})
    return rows

def compare(rows):
    import sys
    sys.path.insert(0,"swarm/X162")
    import cartesian
    other=cartesian.raw(4,plateau=True)
    assert rows.keys()==other.keys()
    for name,f in rows.items():
        assert f.compose(*(cartesian.g[t] for t in names))==other[name]
        print(name,len(f),'exact match')
    return rows

if __name__=="__main__":
    compare(export())
