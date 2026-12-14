"""Exact stress coefficient checks for cubic.md. The variables h,g here are H1,H3."""
import sympy as s
h,g,W,V,X,Y,L,t=s.symbols("h g W V X Y la t")
d=W-4*h
e=V-18*g
v=W-2*h
w=V/3-4*g
A,B,C=d,-d,-d-L*W
a,b,c=V-16*g,8*g-V/3,8*g-(1+L)*V/3
T=(1-L)*W*d+d*d
U=L*W*W+5*W*d+5*d*d
S=-4*v*d
def prime(f):
    vals=(W-3*h,V-15*g,(3-L)*W-8*h,(15-L)*V-216*g,Y-3*X+t*T,(3-L)*Y-5*X+t*U,-2*t)
    return s.expand(sum(a*f.diff(z) for a,z in zip(vals,(h,g,W,V,X,Y,t))))
def test(label,diff):
    if s.expand(diff)!=0:raise ValueError((label,s.expand(diff)))
    print(label,'OK')
H0=-2*t*v*w
L0=(t*(2*A*a+B*c+C*b)-prime(H0))/2
test('mean geometry at V=0',(H0-L0).subs(V,0)-8*t*g*(W+4*d))
L11=(Y-3*X-S*t/2)/2
test('positive geometry at W=0',(X-L11).subs({W:0,Y:0})-(5*X-16*t*h*h)/2)
Z=-Y-t*d*W
G=-X+s.Rational(7,5)*t*d*d
test('pressure shifted X',prime(G)-Z+3*G-t*(s.Rational(9,10)*prime(d*d)-s.Rational(3,5)*d*d))
test('pressure shifted Z',prime(Z)-(3-L)*Z+5*G)
signal=V*(X-L11)/3-W*(H0-L0)-2*Y*w
test('stress at D1',signal.subs(V,0)+8*g*(Z+t*W*(W+5*d)))
test('derivative at merging',prime(signal).subs({W:0,V:0,Y:0})-g*(-220*X+192*t*h*h))
print("all stress algebra checks passed")
