from llead import *
def top(r,z,**wt):
    return convert(r,head(r,z,**wt),dict(env,m=1,H=t*w*e/(4*G),A=w**2*e**2*(s.I-t)/(8*G)))
if __name__=='__main__':
    r=Reduced()
    z={k:top(r,v,m=1,H=1,A=2) for k,v in r.rel.items()}
    print('D at i',s.simplify(z['D'].subs(t,s.I)))
    F=s.cancel(z['C']*192*G**4/(w**3*e**2*(t-s.I)))
    g=s.cancel(z['b']*96*G**4/(w*e*(t-s.I)))
    print('C-5b',s.factor(s.expand(F-5*g)))
    for case in [1,-1]:
        print('case',case)
        for k,c in z.items():
            print(k,s.factor(s.expand(c.subs(y,case*s.I*x)).coeff(x,1)))
