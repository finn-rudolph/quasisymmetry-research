"""Exploratory search for rational coefficients. Only certify.py is evidence."""
import mpmath as m
m.mp.dps=90
for a in [40,60,80,100,150,200,500,1000]:
 def jets(A,B,C):
    f=[m.mpf(x) for x in [0,a,2*A,6*B/a,24*C/a**2,0,0]]
    b=[1]
    for j in range(1,7):
        b.append(sum(i*f[i]*b[j-i] for i in range(1,j+1))/j)
    return [sum(f[j]*b[j+k]+(b[j]*f[j+k] if k else 0) for j in range(1,5))/a**(k+2)-(m.mpf('1e-40') if k==0 else 0) for k in range(3)]
 try:
    P=m.findroot(jets,(-6,10,-5))
 except ValueError:
    print('no convergence',a)
    raise SystemExit(3)
 print('a',a)
 cs=[2*P[0],6*P[1]/a,24*P[2]/a**2]
 for c in cs: print(m.nstr(c,57))
 print('d2/a',m.nstr(sum(abs(c)*(2+i)*2**(1+i) for i,c in enumerate(cs))/a,8))
