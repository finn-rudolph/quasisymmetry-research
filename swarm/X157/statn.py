from statcalc import *
F=s.factor(XF.subs(p,s.solve(M,p)[0]))
def deriv(H):return s.cancel(s.diff(H,x)*F+s.diff(H,L)*LF+s.diff(H,z)*e)
h=h0=s.cancel(N).as_numer_denom()[0]
def comp(H):
    H=s.Poly(s.expand(H.subs(L,1)),x,z,e)
    return s.factor(H.as_expr().subs(e,s.solve(s.cancel(h0.subs(L,1)),e)[0]))
vals=[]
for i in range(3):
    c=comp(h)
    vals.append(c)
    if i==0:subse=s.solve(s.cancel(h0.subs(L,1)),e)[0]
    print(i,c)
    h=s.cancel((4*(L+16))*deriv(h))
    assert s.denom(h).is_constant()
print('gcd',s.gcd(vals[1],vals[2]))
