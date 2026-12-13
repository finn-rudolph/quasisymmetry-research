"""Second derivation of D §2. Change free jets, cancel V derivatives
by direct subtraction of multiples of D^j Q, and check Newton polygons."""
from curl import export, fmpq_mpoly_ctx, profiles
from sympy import Matrix
names,rows=export(0)
N='J ki ni k nu s'.split()+[f'{z}{i}' for z in 'LV' for i in range(9)]+profiles
ctx=fmpq_mpoly_ctx.get(N)
e=dict(zip(N,ctx.gens()))
J,h,l,k,n,s,L,V,U,I,B=(e[z] for z in 'J ki ni k nu s L0 V0 V1 I2 b11'.split())
def red(f):
    for q in (J**2+1,h*k-1,l*n-1):f=divmod(f,q)[1]
    return f
rates=dict(ki=-L*h,k=L*k,s=s*s+n*n+V)
for z in 'LV':
    for i in range(8):rates[z+str(i)]=e[z+str(i+1)]
def D(f):
    return red(sum((f.derivative(N.index(t))*y for t,y in rates.items()),ctx.constant(0)))
x=J*n*h*h+s
p=x+L
T=n*h*h-J*(L+s)+k*k*l*V/2
assert not red(D(x)-x*x-n*n*(1-h**4)-2*n*h*h*T)
a=dict(e,x=x)
for i in range(6):
    a['P'+str(i)]=p
    a['T'+str(i)]=T
    p,T=D(p),D(T)
def move(label):
    f=rows[label]
    assert all(j<=0 or t in a for j,t in zip(f.degrees(),names))
    return red(f.compose(*[a.get(t,ctx.constant(0)) for t in names],ctx=ctx))
Q=move('Q2')
rels=[red(J*k*k*l*Q/4)]
for i in range(4):rels.append(D(rels[-1]))
def power(m):return m[1]-m[3]
for i,f in enumerate(rels,1):
    z=f-e[f'V{i}']
    assert all(power(m)<0 or (power(m)==0 and not any(m[N.index('V0')+i:N.index('V0')+9])) for m in z.to_dict())
def rem(f,cut,kill):
    if kill:f=f.subs(kill)
    for j in range(f.degrees()[1],cut-1,-2):
        for i in range(5,0,-1):
            u=e[f'V{i}']
            d=N.index(f'V{i}')
            while True:
                top=ctx.from_dict({m:c for m,c in f.to_dict().items() if power(m)==j and m[d]})
                if not top:break
                g=rels[i-1].subs(kill) if kill else rels[i-1]
                f=red(f-(top/u)*g)
    return f
def lead(f,b,g,w):
    weights=[(1 if z=='s' else int(z[1:])+1 if z.startswith('L') else int(z[1:]) if z.startswith('V') else 0)*b+g*z.startswith('V') for z in N]
    def value(m):return power(m)+sum(i*j for i,j in zip(m,weights))
    y=f.to_dict()
    assert max(map(value,y))<=w
    return ctx.from_dict({m:c for m,c in y.items() if value(m)==w})
C=rem(move('C32'),0,None)
K=I*I-3*J*B
for b,g in ((0,0),(2,0),(2,4),(1,0),(1,1),(1,2)):
    q=lead(Q,b,g,2+b+g)
    c=lead(C,b,g,3*b+g)
    if b==1:
        assert not red(3*q-4*J*n*h*h*(s*(V+(K if not g else 0))-3*U))
        assert not red(6*c-2*J*s**3*(46*V+(4*K if not g else 0))-(93*J*s*V**2 if g==2 else 0))
print('upper triangle and all open edges used in D verified')
kill=dict(I2=0,b11=0)
H=rem(move('Q3'),2,kill)
Q,C=Q.subs(kill),C.subs(kill)
A=2*e['b02']-4*e['b20']-e['pp']
for b,g in ((0,0),(2,0),(2,-2),(1,-1)):
    q=lead(Q,b,g,2+b+g)
    if b+g:continue
    c=lead(C,b,g,2*b)
    r=lead(H,b,g,2+3*b)
    if b==1:
        assert not red(3*q-4*J*n*h**2*(s*V-3*U)+n*n*h**2*(4*A+6))
        assert not red(12*c-s*s*(184*J*s*V-16*n*A-45*n))
        assert not red(9*r-h**2*s**3*(-62*J*n*A-129*J*n-572*s*V))
print('lower edge verified, determinant',Matrix([[8,-2,-3],[184,-16,-45],[572,-62,-129]]).det())
