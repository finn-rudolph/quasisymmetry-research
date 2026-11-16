"""80-digit direct P2 E1-E5 assembly in a local Frenet frame.
Uses only the coordinate-map OUTPUT of M23, no engine derivatives/residuals.
All theta/s derivatives are mpmath numerical derivatives of explicit functions.
"""
import sys,json,time
sys.path.insert(0,'swarm/M23')
import mpmath as mp
from engine_g0 import EngineG0
from pathlib import Path
mp.mp.dps=80
OUT=Path('swarm/X31/runs')

def constants(A,n,i):
    b02=-(2*A*A*i*i*n*n+2*A*i*i-A*n*n-2*i*i*n*n+4*i*n-1)/4
    c12=(8*A**3*i**4*n+6*A**3*i**2*n**3-8*A**2*i**3*n**2-8*A**2*i**2*n-3*A**2*n**3-8*A*i**4*n-6*A*i**2*n**3+12*A*i*n**2+2*A*n+8*i**3*n**2-8*i**2*n+8*i+2*n**3)/(16*A*n)
    pp=n*n*(A*A-1)*i*i+2*n*i-A*n*n/2
    I4=(4*A**3*i**4*n-2*A**2*i**3*n**2-4*A**2*i**2*n-4*A*i**4*n-4*A*i**3+A*i*n*n+A*n+2*i**3*n*n-4*i*i*n+6*i)/8
    return dict(A=A,nu=n,nui=1/n,I2=i,I4=I4,pp=pp,pp2=mp.mpf(0),b20=b02+mp.mpf('1/2'),b11=mp.mpf(0),b02=b02,c30=c12+mp.mpf('1/6'),c21=mp.mpf(0),c12=c12,c03=mp.mpf(0),j2=-n*(2*A*i*i-1)/4,j4=mp.mpf(0),e40=mp.mpf(0),e31=mp.mpf(0),e22=mp.mpf(0),e13=mp.mpf(0),e04=mp.mpf(0))

def reduce_parameters(E,p,vals):
    # Collect numerically at high precision before evaluating at spatial points.
    d={}
    for mon,c in p.to_dict().items():
        coef=mp.mpf(int(c.p))/int(c.q)
        for name,e in zip(E.names,mon):
            if e and name not in ('k0','L','k1','u','v'):coef*=vals[name]**int(e)
        key=(mon[E.idx['k0']]-mon[E.idx['L']],mon[E.idx['k1']],mon[E.idx['u']],mon[E.idx['v']])
        key=tuple(int(z) for z in key)
        d[key]=d.get(key,mp.mpf(0))+coef
    return {k:v for k,v in d.items() if v}

def evalpoly(p,theta,s,A,omega):
    k=mp.sqrt(A+mp.sqrt(A*A-1)*mp.cos(2*omega*s))
    w=-mp.sqrt(A*A-1)*omega*mp.sin(2*omega*s)/k
    u,v=mp.cos(theta),mp.sin(theta)
    return mp.fsum(c*k**e*w**j*u**a*v**b for (e,j,a,b),c in p.items())

def dot(x,y):return mp.fsum(a*b for a,b in zip(x,y))
def cross(x,y):return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]
def vadd(*xs):return [mp.fsum(z) for z in zip(*xs)]
def vscale(a,x):return [a*z for z in x]
def cm(a,b,k):return mp.fsum(a[i]*b[k-i] for i in range(k+1) if i<len(a) and k-i<len(b))

def point(E,ex,theta,s):
    A,n,i=[mp.mpf(ex[k]) for k in ('A','nu','I2')]
    vals=constants(A,n,i);omega=n;geomI=i
    if 'profiles' in ex:
        omega=mp.mpf(ex['omega']);geomI=mp.mpf(ex['J'])
        vals.update({k:mp.mpf(v) for k,v in ex['profiles'].items()})
        # Recompute profiles at working precision from exact rational definitions.
        import sympy as sp
        source=json.load(open('swarm/X31/runs/pressure_frequency_solutions.json'))
        names=sp.symbols('A J om nu')
        for block in ('Q2','Q3'):
            for key,formula in source[block].items():
                vals[key]=sp.lambdify(names,sp.sympify(formula),'mpmath')(A,geomI,omega,n)
        vals.update(om=omega,omi=1/omega,D=mp.mpf(1))
    V={j:[reduce_parameters(E,c,vals) for c in E.V[j]] for j in range(1,5)}
    beta={j:reduce_parameters(E,c,vals) for j,c in E.beta.items()}
    B={j:reduce_parameters(E,c,vals) for j,c in E.B.items()}
    fun=lambda p,th,ss:evalpoly(p,th,ss,A,omega)
    kap=mp.sqrt(A+mp.sqrt(A*A-1)*mp.cos(2*omega*s));tau=geomI-omega/kap**2
    zero=mp.mpf(0);zvec=[zero]*3
    X=[zvec];Xt=[zvec];Xp=[[zero,zero,mp.mpf(1)]]
    for j in range(1,5):
        xx=[fun(c,theta,s) for c in V[j]]
        xt=[mp.diff(lambda th:fun(c,th,s),theta) for c in V[j]]
        xp=[mp.diff(lambda ss:fun(c,theta,ss),s) for c in V[j]]
        xp=vadd(xp,[-tau*xx[1]+kap*xx[2],tau*xx[0],-kap*xx[0]])
        X.append(xx);Xt.append(xt);Xp.append(xp)
    Bs=[fun(B[j],theta,s) for j in range(5)]
    be=[fun(beta[j],theta,s) if j in beta else zero for j in range(4)]
    bet=[mp.diff(lambda th:fun(beta[j],th,s),theta) if j in beta else zero for j in range(4)]
    G2=-vals['pp']/2-n*i
    GI4=vals['j2']*i/2-vals['pp']/4*(mp.mpf('1.5')-vals['b20']-vals['b02']-vals['pp']/2)
    G4=GI4-n*vals['I4']-vals['j2']*i
    G=[mp.mpf(1),zero,G2,zero,G4,zero,zero];I=[zero,zero,i,zero,vals['I4'],zero,zero]
    io=[n,zero,vals['j2'],zero,zero];pp=[vals['pp'],zero,zero,zero,zero]
    Dx=[vadd(Xp[k],*[vscale(io[j],Xt[k-j]) for j in range(k+1)]) for k in range(5)]
    b2=[cm(Bs,Bs,k) for k in range(5)];ib=[mp.mpf(1)]
    for k in range(1,5):ib.append(-mp.fsum(b2[j]*ib[k-j] for j in range(1,k+1)))
    GI=[G[k]+cm(io,I,k) for k in range(5)];S=[cm(GI,ib,k) for k in range(5)]
    R={}
    R['E3']=[mp.fsum(dot(Dx[j],Xp[k-j]) for j in range(k+1))-cm(G,S,k) for k in range(5)]
    R['E2']=[mp.fsum(dot(Dx[j],Xt[k-j]) for j in range(k+1))-cm(I,S,k) for k in range(1,5)]
    R['E1']=[mp.fsum(b*dot(Dx[k+1-b],X[b]) for b in range(1,k+2))-(cm(be,S,k-1) if k>=1 else 0) for k in range(4)]
    R['E4']=[]
    for k in range(1,5):
        acc=zero
        for a in range(1,k+1):
            for b in range(1,k+2-a):
                c=k+1-a-b
                if c<=4 and b<=4:acc+=a*dot(X[a],cross(Xt[b],Xp[c]))
        R['E4'].append(acc-S[k-1])
    R['E5']=[]
    for k in range(4):
        Db=cm(io,bet,k);Gp=(k+2)*G[k+2]
        Ip=[(j+2)*I[j+2] for j in range(k+1)]
        R['E5'].append(Db-Gp-cm(io,Ip,k)-cm(pp,S,k))
    return dict(rho=ex['rho'],nu=ex['nu'],theta=str(theta),s=str(s),maxima={q:mp.nstr(max(abs(z) for z in v),10) for q,v in R.items()})

def main():
    new='--new' in sys.argv
    if new:
        from pressure_ellipse_class import EngineEllipse
        E=EngineEllipse(frequency=True,D_one=True)
        exs=json.load(open(OUT/'pressure_closed_branches.json'));exs=[exs[0],exs[3],exs[6]]
    else:
        E=EngineG0();exs=json.load(open(OUT/'closure_mp.json'))
    E.setB();E.first_order();E.level(2);E.level(3);E.V[4]=E.reconstruct(4)
    out=[]
    for ex in exs:
        for theta,s in [('0.37','0.19'),('1.11','0.73')]:
            row=point(E,ex,mp.mpf(theta),mp.mpf(s));out.append(row);print(json.dumps(row),flush=True)
            filename='p2_pointwise_new.json' if new else 'p2_pointwise.json'
            (OUT/filename).write_text(json.dumps(out,indent=2)+'\n')
    bound=mp.mpf('1e-45') if new else mp.mpf('1e-65')
    assert all(mp.mpf(z)<bound for row in out for z in row['maxima'].values())
    print('DIRECT_80_DIGIT_P2_E1_E5_PASS',flush=True)
if __name__=='__main__':main()
