"""Exact checks for translation/scaling reductions. Run only through swarm/sw."""
import sympy as s

x,y=s.symbols('x y',real=True)
b=s.symbols('b',real=True)
f=y*s.cos(x)+b*s.sin(x)

def jac(a,b):
    return s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x)
def simp(t):
    return s.trigsimp(s.expand(t))
h=simp(s.diff(f,x)**2+s.diff(f,y)**2+f*f)
g=simp(s.diff(f,x)*s.diff(h,x)+s.diff(f,y)*s.diff(h,y)+2*f*h)
j=simp(s.diff(f,x)*s.diff(g,x)+s.diff(f,y)*s.diff(g,y)+3*f*g)
w=simp(f*jac(h,g)-3*g*jac(h,f)+2*h*jac(g,f))
T=simp(4*j*jac(h,g)+2*h*jac(g,j)+3*g*jac(j,h))
Q=simp(6*w*jac(h,g)+2*h*jac(g,w)+3*g*jac(w,h))
print('Helmholtz',simp(s.diff(f,x,2)+s.diff(f,y,2)+f))
print('h=',h)
print('w_at_x0=',s.factor(w.subs(x,0)))
print('T_at_x0=',s.factor(T.subs(x,0)))
print('Q_at_x0=',s.factor(Q.subs(x,0)))
print('T_at_xpi2=',s.factor(T.subs(x,s.pi/2)))
print('Q_at_xpi2=',s.factor(Q.subs(x,s.pi/2)))
