"""Independent NumPy audit of the explicit C5 mode formulas."""
import json
import numpy as np
rng=np.random.default_rng(815)
th=2*np.pi*np.arange(37)/37
X={};D={}
for a in range(1,5):
    for m in range(a%2,a+1,2):
        for field in (X,D):
            field[a,m]=rng.normal(size=3)+(1j*rng.normal(size=3) if m else 0)
            if m:field[a,-m]=field[a,m].conj()
def evalpoly(field,a,derivative=False):
    return sum((1j*m if derivative else 1)*v[None,:]*np.exp(1j*m*th[:,None])
               for (aa,m),v in field.items() if aa==a)
C=sum(a*np.sum(evalpoly(D,a)*evalpoly(X,5-a,True),axis=1)
      -(5-a)*np.sum(evalpoly(D,a,True)*evalpoly(X,5-a),axis=1)
      for a in range(1,5))/5
terms={1:[(-4,1,1,4,0),(6,1,-1,4,2),(12,2,-2,3,3),(2,2,0,3,1),
          (-8,2,2,3,-1),(8,3,-1,2,2),(-2,3,1,2,0),(-12,3,3,2,-2),
          (4,4,0,1,1),(-6,4,2,1,-1)],
       3:[(-2,1,1,4,2),(8,1,-1,4,4),(6,2,0,3,3),(-4,2,2,3,1),
          (4,3,1,2,2),(-6,3,3,2,0),(2,4,2,1,1),(-8,4,4,1,-1)]}
errors={}
for ell,ts in terms.items():
    formula=1j*sum(c*np.dot(D[a,m],X[b,n]) for c,a,m,b,n in ts)/5
    direct=np.mean(C*np.exp(-1j*ell*th))
    errors[str(ell)]=float(abs(formula-direct))
errors['highest']=float(abs(np.mean(C*np.exp(-5j*th))))
errors['imaginary']=float(np.max(np.abs(C.imag)))
assert max(errors.values())<1e-12
print(json.dumps(errors))
