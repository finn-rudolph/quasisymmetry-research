from isoft import *
if __name__=='__main__':
    r=Reduced()
    m=syms(r)
    J,E,J2=[s.Matrix([expiso(r,p,k,j) for p,k in m.values()]) for j in range(3)]
    v,h=s.symbols('v0 h')
    W=J.jacobian([u,b]).subs({u:0,b:0,z:0})
    V=s.Matrix([1+24/L,2])
    U=s.Matrix([-96*(L+8)/L**3,-48*(L-4)/L**2])
    R=N(-W[:2,:].inv()*E.subs({u:0,b:0,z:0})[:2,:])
    print('basis',N(W),R)
    import itertools
    def part(c,d,h0):
        ans=s.zeros(4,1)
        for src,ds in [(J,0),(E,1),(J2,2)]:
            if ds>d:continue
            if c+d-ds==0:ans+=src.subs({u:0,b:0,z:0});continue
            vars_u={u:V[0]*v+U[0]*v*v+R[0]*h,b:V[1]*v+U[1]*v*v+R[1]*h,z:v}
            for i,l in enumerate(src):
                p=s.Poly(l,u,b,z)
                for (a0,a1,a2),coef in p.terms():
                    if a0+a1+a2>c+d-ds:continue
                    term=vars_u[u]**a0*vars_u[b]**a1*v**a2
                    ans[i]+=coef*s.expand(term).coeff(h,d-ds).coeff(v,c)
        return proj(W,ans)
    for c,d in [(3,0),(1,1),(0,2)]:
        print(c,d,part(c,d,None))
