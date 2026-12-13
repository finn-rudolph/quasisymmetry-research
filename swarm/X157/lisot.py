from llead import *
u,z,b=s.symbols('u z b')
def topiso(r,p):
    return s.factor(convert(r,head(r,p,m=1,H=1,A=2,p0=1,t0=1),dict(env,m=z/e,H=s.I*u,A=s.I*b,p0=1,t0=s.I)))
def show():
    r=Reduced()
    for j,p in [('Y',r.der['t0']),('H',r.der['H']),('A',r.der['A']),('f',r.f0),('fd',r.fd),('B',r.B),*r.rel.items()]:
        q=topiso(r,p)
        print(j,'z=0',s.factor(q.subs(z,0)))
        print('all',s.factor(q))
if __name__=='__main__':show()
