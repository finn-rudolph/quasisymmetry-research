"""Spectral comparison in the unsigned coordinates, d=0."""
exec(open("swarm/X293/linear.py").read().split("t,Y,Z,")[0])
u,v,a,b,s,y,h,w,U,V,t,e=sp.symbols('u v a b s y h w U V t e')
g=dict(u=u,v=v,a=a,b=b,s=s,y=y,h=h,w=0,d=0)
X=[u,v,U,V,a,b,s]
def slots(p):
    p=sp.Poly(p,*[u,v,a,b,s,y])
    z=0
    for (i,j,k,l,m,n),c in p.terms():
        r=min(i,n)
        assert j>=n-r
        z+=c*u**(i-r)*U**r*v**(j-(n-r))*V**(n-r)*a**k*b**l*s**m
    return sp.expand(z)
F=[2*u-2*a*u+2*b*v,2*v-2*a*v-2*b*u,6*U+(2*a-4*u)*U+2*b*V,
    6*V+(2*a-4*u)*V-2*b*U, slots(-form('radial')/4), 2*b-2*s,slots(-form('spin')/16)]
R=slots(form('pressure'))
def part(p,n):
    return sp.expand(p.subs({x:e*x for x in X})).coeff(e,n)
def Delta(p):return sp.expand(sum(p.diff(x)*f for x,f in zip(X,F)))
M=sp.Matrix(F).jacobian(X).subs(dict.fromkeys(X,0))
for x,f in zip(X,F):
    print(x,f)
A=a+u+sp.Rational(3,10)*U
L=sp.expand(Delta(A)-A)
print('L',L)
print('R2',part(R,2))
print('R3',part(R,3))
print('R4',part(R,4))
J,N=sp.symbols('J N')
modes={2:[u,v,0,0,-u,-v,0],4:[0,0,0,0,0,J,-J],6:[0,0,u,v,-3*u/10,0,0],7:[0,0,0,0,0,N,-sp.Rational(5,2)*N]}
for i in [2,6]:
    sol=sp.solve((M-i*sp.eye(7))*sp.Matrix(modes[i][:5]+[b,s]),[b,s])
    modes[i][5:]=[sol[b],sol[s]]
for i,m in modes.items():
    print('mode',i,m)
    assert (M-i*sp.eye(7))*sp.Matrix(m)==sp.zeros(7,1)
vec=sum((sp.Matrix(m)*t**i for i,m in modes.items()),sp.zeros(7,1))
def eval_vec(p,x):
    return sp.expand(p.subs(dict(zip(X,x)),simultaneous=True))
x=eval_vec(part(R,2),vec)
l=eval_vec(L,vec)
for i in range(4,15):
    val=sp.factor((i-1)*x.coeff(t,i)-360*l.coeff(t,i))
    if val: print('R',i,val)
x1=sp.Matrix(modes[6])
rhs=sp.Matrix([eval_vec(part(f,2),x1) for f in F])
x2=(12*sp.eye(7)-M).inv()*rhs
print('top2',x2)
for k,p in [('L',L),('R',part(R,2)+part(R,3))]:
    print(k,'top3',sp.factor(eval_vec(p,x1*t+x2*t**2).coeff(t,3)))
print('obs3',sp.factor(eval_vec(17*(part(R,2)+part(R,3))-360*L,x1*t+x2*t**2).coeff(t,3)))
for n in range(4,15):
 print('both',n,sp.factor(x.coeff(t,n)),sp.factor(10*l.coeff(t,n)))
