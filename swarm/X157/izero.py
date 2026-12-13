from ipro import *
if __name__=='__main__':
    A,V=equations()
    q=s.Symbol('q')
    run([p.subs(z,0) for p in A.values()],[u,b,L,q],'zero',[L*q-1])
    for base in [-L/4]:
        T=s.Matrix(list(A.values()))
        p=T.subs({u:base,z:0,b:-L**2/16})
        print('base',base,list(map(s.factor,p)))
        J=T.jacobian([u,b,z]).subs({u:base,z:0,b:-L**2/16})
        print(J.applyfunc(s.factor))
        print('null',J.nullspace())
