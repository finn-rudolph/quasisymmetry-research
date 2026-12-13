from probe import *
def veryhigh():
    D={p:4*p**2-6*p*h+8*h**2,h:2*p*h-2*h**2}
    hh=s.expand(h*h+D[h])
    hhh=s.expand(h*hh+dot(hh,D))
    w=s.expand(-768*p**3+9600*p**2*h+576*p*D[p]-5584*p*hh-11472*p*h*h-1936*D[p]*h-48*dot(D[p],D)+728*hhh+4840*h*hh+2656*h**3)
    print('very high N',s.factor(w),s.factor(dot(w,D)))
def zero(src):
    raw=head(*src,2)
    eps,Z,A=s.symbols('e Z A')
    # g term eps*Z with h=0 from T=S=1
    at={x:1+eps,p:eps*A,h:0,g:eps*Z,E:-s.S.Half,B:0,F:0,C:s.S.One/6}
    for j in range(1,3):
        at[P[j]]=eps*A*2**j
        at[H[j]]=0
    eq={}
    for name,poly in raw.items():
        if name=='C':continue
        pol=s.expand(poly.subs(at))
        assert pol.coeff(eps,0)==0
        eq[name]=s.factor(pol.coeff(eps,1))
    print('res',eq)
    print('sol',s.solve(list(eq.values()),(A,Z,d)))
if __name__=='__main__':
    try:
        veryhigh()
        zero(build())
        print('done')
    except Exception:traceback.print_exc();raise SystemExit(3)
