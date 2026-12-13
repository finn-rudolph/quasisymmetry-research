"""Check the final exceptional direction in lsurface.md from the reduced
rows. Work in the quotient by rho^5, solve by simultaneous iteration with
the initial inverse Jacobian. No diagonal or chart expansion imports."""
from lcomb import Reduced
from flint import fmpq_mpoly_ctx, fmpq

r=Reduced()
rows=[r.B, r.rel['C'], r.rel['D'], r.rel['b']]
used={name for j,name in enumerate(r.names) if any(p.degrees()[j]>0 for p in rows)}
keys='K r p0 t0 m G iG H A H22'.split()
names='rho C Y i L l j k'.split()+sorted(used-set(keys))
F=fmpq_mpoly_ctx.get(names)
g=dict(zip(names,F.gens()))
rho,C,Y,i,L,l,j,k=F.gens()[:8]
I,P,e,ie,a=[g[key] for key in ['I','P','e','ie','a']]
zero,one=F.constant(0),F.constant(1)

def red(p):
    for rel in (rho**5, i**2+1,e*ie-1,L*l-1,L*j-(2*j+1)/5,l*j-(5*j-l)/2):
        p=divmod(p,rel)[1]
    return p

def sub(p,**vals):
    return red(p.compose(*[vals.get(name,f) for name,f in g.items()]))

def make(p,amplitude,degree,boost):
    d={}
    root=one-C**2*rho/2-C**4*rho**2/8-C**6*rho**3/16-5*C**8*rho**4/128
    for mon,c in p.to_dict().items():
        b={name:int(n) for name,n in zip(r.names,mon)}
        # w=L/rho, x=1/h, y=i sqrt(1-rho C^2)/h,
        # T=i U/h, A=i b/(rho h^2), h=C rho, m=Y rho.
        hdegree=degree-b['p0']-b['t0']-b['H']-2*b['A']
        order=hdegree+b['r']+b['iG']+b['m']-b['K']-b['G']-b['A']-boost
        assert min(order,hdegree)>=0
        if order>4:continue
        f=amplitude*c*rho**order*C**hdegree*Y**b['m']*L**b['K']*l**b['r']
        f*=(i*root)**b['t0'] * i**(b['H']+b['A']) * (e*(2*P-a)/4)**b['H22']
        for name in used-set(keys):
            if b[name]:f*=g[name]**b[name]
        pos=(b['H'],b['A'])
        d[pos]=d.get(pos,zero)+f
    return {pos:red(f) for pos,f in d.items()}

sys=[make(p,*rule) for p,rule in zip(rows,[(e,4,1),(one,5,-1),(-i,5,0),(e,5,1)])]
def split(v):
    parts=[{} for i in range(5)]
    for mon,c in v.to_dict().items():parts[mon[0]][mon]=c
    return [F.from_dict(p) for p in parts]

def apply(p):
    us,bs=split(U),split(B)
    assert not us[0] and not bs[0]
    ans=zero
    for (n,m),v in p.items():
        if n+m>4: continue
        parts=split(v)
        for term in [us]*n+[bs]*m:
            parts=[red(sum((a*b for a,b in zip(parts,reversed(term[:d+1])) if a and b),zero))
                   for d in range(5)]
        ans+=sum(parts,zero)
    return red(ans)

(A,D),(M,N)=[[p.get(key,zero).subs({'rho':0}) for key in [(1,0),(0,1)]] for p in sys[:2]]
inv=3*l*j/4
assert red(inv*(A*N-D*M))==one
U=B=zero
for n in range(1,5):
    s,t=map(apply,sys[:2])
    U,B=red(U+inv*(D*t-N*s)),red(B+inv*(M*s-A*t))
    for p in sys[:2]:
        assert not divmod(apply(p),rho**(n+1))[1]
p,q=map(apply,sys[2:])
top,err=divmod(red(p-9*L*q/2),rho**4)
assert not err
print('First two rows solved mod rho^5, combined residual mod rho^4 zero for free C,Y,L.')
answer=zero
for value,c in enumerate([fmpq(-35888671875,19078),fmpq(6944162400,9539),fmpq(-346032180025,1545318)],1):
    v=one*value
    t=sub(top,L=v,l=one/value,j=one/(5*value-2),
          C=i*k*value/(value+4)**2, Y=i*(k*(10*value+34)/(3*(value+4)**2)-one/value),
          a=(-673*k/3-133-392*I+226*P)/22)
    answer+=c*t
    print('L',value,'terms',len(t))
assert red(answer)==e*k**6
print('Combined obstruction',red(answer))
