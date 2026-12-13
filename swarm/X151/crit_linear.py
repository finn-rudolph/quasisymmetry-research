from crit_conic import *
def ration(h):
    f=sy.cancel(h)
    A,B=sy.fraction(f)
    def reduceT(A):
        z=sy.Poly(A,T)
        return sy.expand(sum(t*T**(i%2)*(-p*p-R(1,4))**(i//2) for (i,),t in z.terms()))
    return sy.factor(reduceT(A)/reduceT(B))
def check():
    C=-(-48*T*p**2 + 30*T*p*x + 12*T*w**2 - 60*p**2*w + 26*p*w*x - 20*p*w1 + 2*w*x**2 - 3*w + 6*w1*x - 4*w2)/16
    for Y,H in [(D/p,(2*D-p**2)/T),(x,9*T)]:
        def du(h):
            return -H*T*h.diff(p)+H*p*h.diff(T)+Y*(2*Y-p)*h.diff(x)
        e=du(H)+(p-Y)*H
        z=du(e)+2*(p-Y)*e
        q=ration(C.subs({w:H,x:Y,w1:e,w2:z},simultaneous=True))
        print("q",q,flush=True)
        if Y==x:
            q1=ration(du(q))
            print('q1',q1)
            print('res',sy.factor(sy.resultant(sy.fraction(q)[0],sy.fraction(q1)[0],x)))
if __name__=='__main__':check()
