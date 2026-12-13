from lproject import *
K=s.symbols('K')
C=K*L/(L+4)**2
a=64+673*I*K/3
M=-I*(a*L+328)/(8*L*(8*L+41))+C*(-11*L**2+24*L+128)/(8*L*(8*L+41))
D=lambda f:s.factor(f.diff(L)*L*(2+L/2))
B=s.factor(I*e*(L+16)/4+2*e*(I*L*M-1)/C)
print('M',s.factor(M),'B',B)
print('delta m',s.factor(D(M)+L*M/2-C-2*I/L))
print('delta B',s.factor(D(B)-L*B/2-I*e*L/2))
