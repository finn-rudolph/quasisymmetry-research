"""Exact no-shear pilot on M23's noncircular P=T=0 family.
Run from root with swarm/sw run X152 swarm/X152/brief/pilot.py.
Uses Q5's Cartesian disk engine and M23 Thm. 6. No new referee check.
"""
from rounds.R22.strategy.review.rows import Disk

r=Disk("S Z A U V")
S,Z,A,U,V=r.get("S Z A U V")
k,L,n,h,x,y=r.k,r.L,r.n,r.h,r.x,r.y
r.sigma=S
r.tau=r.g["I2"]-n*L**2
r.d.update(k=n*k*S, L=-n*L*S, S=-n*(1+S**2-L**4))
r.rules[:0]=[S**2+1+L**4-2*A*L**2,Z*A-1]
K=k**2-A
Y=k**2*S
assert not r.red(r.D(K)-2*n*Y)
assert not r.red(r.D(Y)+2*n*K)
c=U*K+V*Y
d=-U*Y+V*K
i4,j,I=r.get("I4 j2 I2")

# Compare the two choices, with all lower constants free.
free=r.compute(4)
r.p.update(j2=0,j4=0,I4=i4-A*j)
r.osc[2]=j*(Y*(x**2-y**2)+2*K*x*y)
compensated=r.compute(4)
for lab in ("Q2","Q3","C32"):
    assert not r.red(free[lab]-compensated[lab])
print("Exact compensation at Q2, Q3, C32 for arbitrary lower profiles.")

# Verify the actual M23 profiles under that change.  c03 is left free.
pp=(A**2-1)*n**2*I**2+2*n*I-A*n**2/2
z=(r.one-2*A*I**2)/4
b=z-pp/2
j0=n*z
a=(8*A**3*I**4*n+6*A**3*I**2*n**3-8*A**2*I**3*n**2-8*A**2*I**2*n
   -3*A**2*n**3-8*A*I**4*n-6*A*I**2*n**3+12*A*I*n**2+2*A*n+8*I**3*n**2
   -8*I**2*n+8*I+2*n**3)*Z*h/16
current=(4*A**3*I**4*n-2*A**2*I**3*n**2-4*A**2*I**2*n-4*A*I**4*n-4*A*I**3
         +A*I*n**2+A*n+2*I**3*n**2-4*I**2*n+6*I)/8
p=dict(j2=j0,j4=r.z,I4=current,c12=a,c30=a+r.one/6,c21=r.g["c03"],
       b11=r.z,b20=b+r.one/2,b02=b,pp=pp)
for lab in ("Q2","Q3","C32"):
    assert not r.sub(compensated[lab],**p)
print("All three rows vanish with the transformed M23 profiles.")

# Necessity on the zero-shear branch with both real second-harmonic components.
r.p.update(I4=i4)
r.osc[2]=c*(x**2-y**2)+2*d*x*y
rows=r.compute(3)
for lab,q in rows.items():
    print(lab)
    if lab!="Q2":
        q=r.sub(q,b11=r.z,b20=r.g['b02']+r.one/2)
    rest=q
    for t in [0,1]:
        for i in range(-4,3,2):
            b0=r.coeff(q,k=max(i,0),L=max(-i,0),S=t)
            if b0:
                print('  k^%d S^%d:'%(i,t),b0)
                rest-=b0*k**max(i,0)*L**max(-i,0)*S**t
    assert not rest
# On L5 compare the two potentially obstructing inverse powers of k.
F=(A**2-1)*(12*A*I**4*n+4*A*I**2*n**3-8*I**3*n**2+8*I**2*n-2*n**3)-3*A*n+8*I
def projection(branch):
    q,m,t=[r.sub(branch[name],**p) for name in ("Q4","C42","C43")]
    def cf(f,i=0,s=0):
        return r.coeff(f,k=max(i,0),L=max(-i,0),S=s)
    assert not r.red(cf(q,-4)-2*n*Z*I**2*F/5)
    assert not r.red(cf(q,-2)-n*Z*(2*A*I**2-5)*F/10)
    # These rows share the same four even columns in each branch.
    # Project against a left null vector of those columns.
    out=r.red(-Z*h*cf(q)/12+Z*cf(m)/4-cf(m,2)/6+cf(t,2,1))
    assert not any(r.diff(out,key) for key in 'e40 e31 e22 e13 e04 pp2 c03'.split())
    return out

delta=r.red(projection(compensated)-projection(free))
assert not r.red(delta-n*(2*A*I**2-1)*(3*A*I**2-1)/5)
print("Both Q4 inverse powers unchanged and proportional to F4.")
print("Shift in projected L5 condition:",delta)
