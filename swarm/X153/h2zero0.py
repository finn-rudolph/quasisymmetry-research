from hnormal import *
def zero(Y=1,N=9):
 q=Normal();q.prepare(2,2)
 q.field={j:f.subs({'d':0}) for j,f in q.field.items()}
 q.R=q.R.subs({'d':0})
 F=list(q.iterate(N))
 M=q.matrix(F,Y)
 piv=(0,)
 Z=M[:,piv];T=Z[:1,:].inv()
 a,b,s,u,v,K,H=sp.symbols("a b s u v K H")
 h=-T*M[:1,:]*sp.Matrix([0,b,s,u,v,0])
 assert len(h)==1
 E=dict(a=h[0],K=0,y=Y)
 rhs=sp.Matrix([sp.expand(expr(q,q.parts(f)[2],E)) for f in F])
 rem=(rhs-Z*T*rhs[:1,:]).applyfunc(sp.expand)
 syms=(b,s,u,v,H)
 for z in [u,v,b,s]:
    ex=[f.subs(z,1) for f in rem if f]
    print(z,sp.groebner(ex,*[j for j in syms if j!=z],order="lex"),flush=True)
 for f in rem[2:3]:print(f)
if __name__=='__main__':zero(*map(int,sys.argv[1:]))
