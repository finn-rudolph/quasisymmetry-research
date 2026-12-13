import sys,traceback
sys.path.insert(0,'swarm/X161')
from slow import *
from slopes import face
def high_face(r,f):
    # alpha>0, p order <=alpha, Y order alpha+2. x bounded.
    # compare C-3Y/2 Q
    y=r.g['T0']
    for key,F,j in [('Q',f['Q'],2),('C',f['C'],3),("diff",r.red(f['C']-3*y*f['Q']/2),3),('M',f['M'],4),('N',f['N'],5)]:
        # expect 4,6,8? 
        def limits(k,q):
            return max(sum(((a=='k')*k-(a=='L')*k+((q*(1+int(a[1:]))+(2*k if a[0]=='T' else 0)) if a[0] in 'PT' else 0))*e for a,e in zip(r.names,m) if e) for m,c0 in F.to_dict().items())
        k0,q0=limits(1,0),limits(0,1)
        top0=face(r,F,[(1,0,0,2,k0),(0,0,1,1,q0)])
        print(key,'Wts',k0,q0,top0)
def coeffs(src):
    f=head(*src,2)
    R,S,A,Z,eps=s.symbols('R S A Z e')
    for gg in [-1,s.S.Half,0]:
        print('g=',gg)
        if gg==0:
            print({key:s.factor(val.subs(g,0)) for key,val in f.items() if key!='C'})
            continue
        # X=1+e, U=0+e A, T=T*(1+e Z)
        at={x:1+eps,p:eps*A,h:-1+eps*(A-1+S*Z),g:gg*(1+2*eps*Z),E:-s.S.Half-3*gg,B:0,F:0,C:(58*gg**2+8*gg+1)*s.S.One/6}
        for j in range(1,3):
            at[P[j]]=eps*A*S**j
            at[H[j]]=eps*S**j*(A-1+S*Z)
        eq={}
        for name,poly in f.items():
            pol=s.expand(poly.subs(at))
            assert pol.coeff(eps,0)==0
            eq[name]=s.factor(pol.coeff(eps,1).subs(S,2))
        print('res',eq)
        print('sol',s.solve(list(eq.values()),(A,Z,d)))
if __name__=='__main__':
    try:
        a=build()
        high_face(*a)
        coeffs(a)
        print('done')
    except Exception: traceback.print_exc();raise SystemExit(3)
