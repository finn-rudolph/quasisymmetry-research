"""Solve affine-pair normal rows for the first centre correction."""
from affine_chart import model
from itertools import combinations

def first():
    K,red,E,rr=model()
    c,ic,d,id_,U,V,L,n,z,A,T=K.gens()[:11]
    f=rr(('H30','W30','W31','H41','H42'))
    cols={k:[f0.derivative(i) for i in (7,8,9)] for k,f0 in f.items()}
    d2=lambda a,b,i,j:red(a[i]*b[j]-b[i]*a[j])
    dets={}
    def polynomial(h):
        if not h:return h
        return red(h*c**int(h.degrees()[1])*d**int(h.degrees()[3]))
    def quotient(a,b):
        # Laurent monomials in c,d may cancel.
        i=max(a.degrees()[1],b.degrees()[1]);j=max(a.degrees()[3],b.degrees()[3])
        a,b=red(a*c**i*d**j),red(b*c**i*d**j)
        g=a.gcd(b)
        return a//g,b//g
    for k,j in combinations(f,2):
        a,b=cols[k],cols[j]
        det=d2(a,b,0,1)
        if not det:continue
        pol=polynomial(det)
        dets[k,j]=pol//pol.term_content()
        if (k,j) in [('H30','W30'),('W30','W31')]:
            nn,nd=quotient(d2(a,b,1,2),det)
            zn,zd=quotient(-d2(a,b,0,2),det)
            print(k,j,'minor',dets[k,j].factor(),'n/A',nn.factor(),nd.factor(),'z/A',zn.factor(),zd.factor(),flush=True)
    vals=list(dets.values());g=vals[0]
    for t in vals:g=g.gcd(t)
    print('determinant gcd (not a generic-field exclusion by itself)',g.factor(),flush=True)
    return
if __name__=='__main__':
    first()
    print('complete')
