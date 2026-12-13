from crit_face import *
def red(h):
    z=sy.Poly(h,p)
    return sy.expand(sum(t*p**(i%2)*(-T*T-R(1,4))**(i//2) for (i,),t in z.terms()))
def conic():
    C=(48*T*p**2 - 12*T*w**2 + 60*p**2*w + 20*p*w1 + 3*w + 4*w2)/16
    M=-(-108*T*p**2*w - 40*T*p*w1 - 8*T*w**3 - 3*T*w + 120*p**4 + 20*p**2*w**2 + 30*p**2 + 20*p*w*w1 - w**2 + 4*w*w2 + 4*w1**2)/4
    Z=red(-4*C+w2)
    def D0(h):
        return red(-w*T*h.diff(p)+w*p*h.diff(T)+(w1-p*w)*h.diff(w)+(Z-2*p*w1)*h.diff(w1))
    h=red(M.subs(w2,Z))
    a=sy.Symbol("a")
    # w1=p*a
    F=[h]
    for j in range(4):
        f=red(F[-1].subs(w1,p*a))
        print(j,sy.factor(f))
        F.append(D0(F[-1]))
    H=[sy.factor(red(f.subs(w1,p*a))).subs(p,1) for f in F]
    basis=sy.groebner(H,a,w,order='lex',domain=sy.QQ.frac_field(T))
    print([sy.factor(t) for t in basis])
    for v in [-3,-1,9]:
        print(v,[sy.factor(D0(hh).subs({w:v*T,w1:p*T*v*(v+1)})) for hh in (w-v*T,w1-p*T*v*(v+1))])
if __name__=='__main__':conic()
