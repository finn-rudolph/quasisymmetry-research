from ipro import *
if __name__=='__main__':
    A,V=equations()
    D=lambda p:s.expand(sum(s.diff(p,k)*v for k,v in V.items()))
    f=[A[k] for k in ['B','C','b']]
    q=s.Symbol('q')
    for n in range(2): f+=[D(p) for p in f[-3:]]
    run(f,[u,b,z,L,q],'z nonzero',[z*q-1])
    run([p.subs(z,0) for p in f],[u,b,L,q],'zero',[L*q-1])
