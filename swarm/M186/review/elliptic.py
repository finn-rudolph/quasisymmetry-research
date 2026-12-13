"""Numerical cross-check via complete elliptic integrals.
Run via swarm/sw run M186. No sign conclusion depends on a numerical root.
"""
import mpmath as mp

def check():
    def closure(e,v):
        u = 1+e+v
        k = 2*e/u
        return u*mp.ellipe(k)/mp.ellipk(k)-1-v/2
    def L(e,v):
        return 1/mp.sqrt(e*e+v+v*v/4)
    def K(e,v):
        return L(e,v)*(1-v/2)
    def angle(e,v):
        u = 1+e+v
        return 2*mp.sqrt(v*(1-e*e)/u)*mp.ellippi(2*e/(1+e),2*e/u)/(1+e)
    e,v = mp.findroot([closure,lambda e,v: K(e,v)-mp.mpf('1.9')],(.41,.082))
    m = 1/(L(e,v)**2*v*(1-e*e))
    print('dps',mp.mp.dps,'K=1.9, a=1')
    for name,x in zip(('e','m','P','xmin','xmax'),(e,m,2*L(e,v)/m,m*(1-e),m*(1+e))):
        print(name,mp.nstr(x,20))
    e = mp.mpf('0.5')
    v = mp.findroot(lambda v: closure(e,v),.12)
    vec = (e,v)
    dv = -mp.diff(closure,vec,(1,0))/mp.diff(closure,vec,(0,1))
    tangent = lambda func: mp.diff(func,vec,(1,0))+dv*mp.diff(func,vec,(0,1))
    p = 2*L(e,v)
    k = K(e,v)
    a = L(e,v)**2*v*(1-e*e)
    dk = p*(-6*k*k+3*k*p*a-2)/(2*(p*a-2*k))
    de = dk/tangent(K)
    print('e=1/2, m=1')
    for name,x in zip(('Theta','dTheta/de','de/dpsi','dTheta/dpsi'),(angle(e,v),tangent(angle),de,de*tangent(angle))):
        print(name,mp.nstr(x,20))
for digits in (35,55):
    with mp.workdps(digits):
        check()
