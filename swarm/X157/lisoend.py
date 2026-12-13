from lproject import *
a,d,K=s.symbols("a d K")
A=-I*(a*L+328)/(8*L*(8*L+41))
B=(d*L**2+24*L+128)/(8*L*(8*L+41))
def DL(x):return s.cancel(s.diff(x,L)*L*(2+L/2))
Fa=s.factor(DL(A)+L*A/2-2*I/L)
Fb=s.factor(DL(B)+2*B-1)
print('Fa',Fa,'Fb',Fb)
fc=s.factor(Fa+K*L/(L+4)**2*Fb)
print('fc',fc)
for f in [Fa,Fb,fc]:
    n0=s.Poly(s.cancel(f).as_numer_denom()[0],L)
    print(s.solve(n0.all_coeffs(),[a,d,K],dict=True))
