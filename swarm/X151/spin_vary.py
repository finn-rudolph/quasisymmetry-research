from spin_two import *
def check():
    A,b=system()
    g,P,X,V,U,I4,n=sy.symbols('g P X V U I4 nu')
    w=sy.Matrix([(P-1)/2,P/2,1,0])
    print('adjacent',list(map(fac,A*w)),flush=True)
    z=[fac(v) for v in (A*w)[:2]]
    for h in z:
        print('p(g)',fac(h.subs(P,(g-1)/(2*g-1))),'g=-.5',fac(h.subs(g,-sy.S.Half)),flush=True)
    print('fraction lower R=.6',flush=True)
    rng,F=load(2)
    from spin_ind import base,R,t,r as rr,Z,X as x0
    lin,_=base((rng,F),('Q','C','M','C43'))
    for k,v in lin.items():print(k,fac(v.subs({x0:0,R:rat(3,5),rr:-1,g:-1,t:1,sy.Symbol('n'):1})),flush=True)
if __name__=='__main__':check()
