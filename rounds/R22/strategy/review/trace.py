"""Q5. Direct strain equation at each Taylor degree, solving only in z.
From root: SW_MEM_GB=1 SW_THREADS=1 swarm/sw run Q5 rounds/R22/strategy/review/trace.py
"""
from flint import fmpq_mpoly_ctx, Ordering

names="j x y z a b c d k u v r s h t A B C D E F".split()
R=fmpq_mpoly_ctx.get(names,Ordering.lex)
j,x,y,z,a,b,c,d,k,u,v,r,s,h,t,A,B,C,D,E,F=R.gens()
zero=R.constant(0)
reduce_i=lambda p: divmod(p,j*j+1)[1]
def derivative(p,i): return p.derivative(i+1)
def dz_inv(p): return p.integral(3)
def strain(v,B):
    return [reduce_i(sum(((derivative(v[i],m)+derivative(v[m],i))*B[m]
                          for m in range(3)),zero)) for i in range(3)]
def div(v): return reduce_i(sum((derivative(v[i],i) for i in range(3)),zero))
def lap(p): return sum((derivative(derivative(p,i),i) for i in (0,1)),zero)
def at(p,n):
    parts={}
    for m,w in p.to_dict().items():
        if m[3]==n:
            parts[m[:3]+(0,)+m[4:]]=w
    return R.from_dict(parts)
def advance(v,H,U):
    # B has been divided by B_z. Source is the full strain times the nonconstant part.
    rhs=[zero]*3
    for old,field in zip(reversed(v),fields[1:]):
        rhs=[r-e for r,e in zip(rhs,strain(old,field))]
    third=H+dz_inv(rhs[2])/2
    out=[p+dz_inv(rhs[i]-derivative(third,i)) for i,p in enumerate(U)]+[third]
    assert strain(out,fields[0])==rhs
    v.append(out)
    return div(out)

fields=[(zero,zero,R.constant(1)),
        (a*x+b*y+k*z,c*x+d*y,zero),
        (A*x*x+B*x*y+C*y*y+z*(u*x+v*y)+h*z*z,
         D*x*x+E*x*y+F*y*y+z*(r*x+s*y)+t*z*z, zero)]
w=x+j*y
lam=a-d+j*(b+c)
gamma=k*(b+c)+2*t
# Scale the last test column by k to avoid a Laurent denominator.
stream=reduce_i(-j*lam*(x-j*y)*w**4/2)
cases=[("real",zero,[zero,x**4],zero,-12*gamma),
       ("harmonic",zero,[w**4,j*w**4],zero,zero),
       ("normal",k*w**4,[derivative(stream,1),-derivative(stream,0)],
        -16*k*k*lam*w,96*k*lam**2)]
for name,H,U,r3,tr in cases:
    jet=[]
    assert advance(jet,H,U)==0
    first=advance(jet,zero,[zero,zero])
    need=at(first,1)
    assert first==z*need
    # invert laplacian using y antiderivatives
    part=zero
    while need:
        term=need.integral(2).integral(2)
        part+=term
        need-=lap(term)
    jet.pop()
    assert advance(jet,part,[zero,zero])==0
    obstruction=advance(jet,zero,[zero,zero])
    a3=at(obstruction,4)*4
    trace2=lap(at(obstruction,3))*3
    assert reduce_i(a3-r3)==0 and reduce_i(trace2-tr)==0
    print(name,"R3",a3,"trace R2",trace2)
    if name=="normal":
        # At M conformal or shear flat the degree-four trace vanishes.
        for p in jet[0]:
            total=lap(p)+derivative(derivative(p,2),2)
            assert not reduce_i(total.compose(*(dict(c=-b,d=a).get(s,g) for s,g in zip(names,R.gens()))))
# Test a basis of all free fifth-order data.
for m in range(7):
    p=x**m*y**(6-m)
    jet=[[zero]*3]
    assert advance(jet,zero,[derivative(p,1),-derivative(p,0)])==0
    obs=advance(jet,zero,[zero,zero])
    assert at(obs,3)==at(obs,4)==0
jet=[[zero]*3]
assert advance(jet,w**5,[zero,zero])==0
obs=advance(jet,zero,[zero,zero])
assert at(obs,3)==at(obs,4)==0
print("All free degree-five columns drop out. PASS")
