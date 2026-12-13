from lproject import *
from lisojets import Chart,Reduced
r=Chart(Reduced())
F=list(r.apply(3))[-1][-1]
A,B=[convert(r,f,L=L,il=1/L,G=G,g=1/G,i=I,j=1/(5*L-2)) for f in F]
print('A-B',s.factor(A-9*L*B/2))
C=-I/(L*G)
print('A0',s.factor(A.subs(m,C)))
print('B0',s.factor(B.subs(m,C)))
print('deg',s.factor(B.diff(m).subs(m,C)))
