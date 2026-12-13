from spin_inf import *
from itertools import combinations
R,P,Z=sy.symbols("R P Z")
def jet(ring):
    env=spin_env(ring)
    jv=dict(x=J*n*X)
    h=t
    dT=t*Z
    for i in range(9):
        jv[f'P{i}']=J*n*P*(-R*J*n*r)**i
        jv[f'T{i}']=dT
        dT=J*n*((1-R)*r*dT+h*(P-X))
        h=J*n*r*h
    return env,jv
def val(rng,f,env,jv):
    out=0
    jac=[(j,coeff(rng,f.derivative(rng.idx[j]),env)) for j in jv if f.degrees()[rng.idx[j]]>0]
    for s in (P,Z,X):
        out+=s*simplify(sum(v*jv[term].diff(s) for term,v in jac))
    return out
def base(Fs,rows=('Q','C','M','C43','C42','Q4'),inh=False):
    rng,F=Fs
    env,jv=jet(rng)
    lin=dict(Ric=n**2*(2+r*R)*X)
    inhomo=dict(Ric=-2*n*t)
    for name in rows:
        p=group(rng,F[name],**weight())
        w=max(p)
        lin[name]=val(rng,p[w],env,jv)
        if inh:inhomo[name]=simplify(coeff(rng,p[w-1],env))
    return lin,inhomo
special=[(-1,g),(-sy.Rational(2,3),-sy.S.One),(-sy.Rational(7,16),sy.Rational(1,32))]
def top_piv(u,f):
    r0,g0=special[u]
    return fac(sy.expand(f.subs({r:r0,g:g0})))
def main(num=3):
    lin,inh=base(load(num),('Q','C','M','C43','C42','Q4') if num>2 else ('Q','C','M','C43'))
    for h,w in lin.items():
        print(h,'x0=',fac(w.subs(X,0)),flush=True)
    for j in range(3):
        print('case',j,flush=True)
        A,_=sy.linear_eq_to_matrix([top_piv(j,f.subs({X:0,n:1,t:1})) for f in list(lin.values())[1:]],(P,Z))
        for i,y in enumerate(A.tolist()):print(i,[fac(q) for q in y],flush=True)
        dets=[]
        for a,b in combinations(range(len(A.tolist())),2):
            h=fac(A[[a,b],:].det())
            dets.append(h)
            if a==0:print(a,b,h,flush=True)
        print("gcd",fac(sy.gcd_list(dets)),flush=True)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
