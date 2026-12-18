"""Endpoint normal system in eigen-coordinates, D'=2δ."""
s=open('swarm/X293/frame.py').read()
s=s.split('for s,f in')[0].replace('from horizon import Horizon','import sympy as sp').replace('q=Horizon().extend()','').replace("g={**q.g,'w':q.g['K'],'h':q.g['H']}","")
exec(s)
t,Y,Z,H,S,P,M,W,h=sp.symbols('t Y Z H S P M W h')
A=H-3*Z
r=H-4*Z
u=(P+M)/2
v=(P-M)/2
j=sp.I
g=dict(u=u,v=-j*v,a=A-1,b=j*(-1-2*t),s=j*(-1+t+S),y=(1-r)*Y,w=W-32*t**2,d=-12/Y,h=h)
f=[form(n) for n in ('radial','spin','pressure')]
a,b,w=g['a'],g['b'],g['w']
da=f[0]/4
ds=-j*f[1]/16
dt=-3*t-S
dr=-4*(u-A)*(1-r)
du=2*((a-1)*u-b*g['v'])
dv=2*((a-1)*v+j*b*u)
dw=2*(4*u-5-2*a)*w+64*t*dt
X=[Z,H,S,P,M,W]
F=[da-dr,4*da-3*dr,ds-dt,du+dv,du-dv,dw,f[2]]
zero=dict.fromkeys(X,0)
assert all(sp.expand(x.subs(zero))==0 for x in F)
J=sp.Matrix(F).jacobian(X).subs(zero).applyfunc(sp.expand)
R=J[-1:,:]
L=J[:-1,:]
for var,expr in zip(X+['R'],J.tolist()):print(var,sp.expand(sum(x*y for x,y in zip(X,expr))))
def step(R,n):
 return (-3*t*R.diff(t)+R*L-n*R).applyfunc(sp.expand)
for i in [-6,0,3,1,0]:
 R=step(R,i)
 print('kill',i,list(map(sp.factor,[*R[:3],R[-1]])),[sp.LT(sp.expand(a),t) for a in R[3:5]])
 print("PM", *R[3:5])
