from lproject import *
p=s.Symbol("p")
a0=3*L**2+16*L-32
Q=L*(L-8)*p+e*(4*L**2-8*L+96)+(24*L**2+424*L+640)*x**2+(36*L**2+176*L)*x*z+(21*L**2-80*L)*z**2
U2=(8*L**2*p+e*(56*L**2+128*L)+(3*L**3+88*L**2+1440*L+1280)*x*x+(6*L**3+128*L**2+448*L)*x*z+(6*L**3+104*L**2)*z*z)/(8*a0)
LF=L*(2*x+L*(x+z)/2)
XF=s.factor(-U2-(1+L/8)*x*x-L*x*z/4)
M=s.factor((16+L)*XF+(8+L)*e+((16+L)*x+L*z)*(2*x-L*(x+z)/4)+LF*(x+z))
N=s.factor(M.subs(p,s.solve(Q,p)[0]))
if __name__=='__main__':
    print('Q',Q)
    print('XF',XF)
    print('M',M)
    print('N',N)
    H=s.factor(XF.subs(p,s.solve(Q,p)[0]))
    print('XQ',H)
    F=s.factor(XF.subs(p,s.solve(M,p)[0]))
    print('XM',F)
    print('DNM',s.factor(s.diff(N,x)*F+s.diff(N,z)*e+s.diff(N,L)*LF))
