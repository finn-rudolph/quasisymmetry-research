"""Referee null branch. Use y=1/K and v=al/(jn), no inversion of v.
Solve for I4 instead of b02. Keep only the two highest powers in P5."""
import disk
from flint import fmpq_mpoly_ctx
names='K y j n h v ga al3 ga3'.split()+disk.profiles
R=fmpq_mpoly_ctx.get(names)
g=dict(zip(names,R.gens()))
K,y,j,n,h,v,ga,al3,ga3=R.gens()[:9]
def red(f):return f%(K*y-1)%(j*j+1)%(n*h-1)
def D(f):return red(f.derivative('y')*j*n*(y*y-y))
def equations():
    xi=K-1
    x=j*n*(1-y)
    p=3*x/2
    assert red(D(x)-x*x-n*n*(1-y*y)-2*n*j*p*y)==0
    img={**g,'nu':n,'ni':h,'x':x}
    for l,a in [('a',j*n*v*xi),('c',ga*xi**2),('a3',al3*xi),('c3',ga3*xi**3)]:
        img[l],img[chr(ord(l[0])+1)+l[1:]]=a,-j*a
    for i in range(10):
        img['P'+str(i)],img['T'+str(i)]=p,red(j*p)
        p=D(p)
    for row,F in disk.export().items():
        parts={}
        for m,c in F.to_dict().items():
            u,vv,k,h0=m[:4]
            assert u==vv==0 and (k-h0)%2==0
            parts.setdefault((k-h0)//2,{})[m[4:]]=c
        small=fmpq_mpoly_ctx.get(disk.names[4:])
        vec=[img[t] for t in disk.names[4:]]
        total=red(sum((K if d>=0 else y)**abs(d)*small.from_dict(f).compose(*vec) for d,f in parts.items()))
        collected={}
        for m,c in total.to_dict().items():
            collected.setdefault(m[0]-m[1],{})[(0,0)+m[2:]]=c
        print(row,len(total),sorted(collected))
        for d,f in collected.items():
            if row not in ('Q4','C42','C43') or d>=2:
                yield (row,d),R.from_dict(f)
eq=dict(equations())
def pivot(tag,d,t):
    f=eq[tag,d]
    c=f.derivative(t)
    (m,co),=c.to_dict().items()
    assert sum(m)==sum(m[2:5])
    print('pivot',tag,d,t,c)
    inv=(-j)**m[2]*h**m[3]*n**m[4]/co
    assert red(inv*c)==1
    sol=red(-inv*f.subs({t:0}))
    vec=[sol if name==t else g[name] for name in names]
    for lab in eq:eq[lab]=red(eq[lab].compose(*vec))
    assert not eq[tag,d]
    if t in ('ga','ga3'):assert not sol
for p in [('Q2',1,'b20'),('Q2',-1,'b11'),('Q2',0,'I2'),('C32',2,'ga'),
          ('C32',1,'c30'),('Q3',-1,'c21'),('Q3',0,'I4')]:pivot(*p)
q=g['pp']
N=n**2
E=1087*N**2/16+61*N*q/4+7*q**2/4-14*N
L=v*(37*N**2/16+q**2/4+q*N/4+5*N/8)+7*N/8+q
assert red(n*eq['C32',0]+L)==eq['Q3',1]+E==0
for row,d in eq:
    if row not in ('Q4','C42','C43') and eq[row,d]:
        assert (row,d) in [('C32',0),('Q3',1)]
for row in ('C43','C42','Q4'):
    print(row,'K^3:',eq[row,3])
    assert red(eq[row,3]-{'C43':3*ga3/5,'C42':9*j*ga3/5,'Q4':-9*j*n*ga3/5}[row])==0
pivot('C43',3,'ga3')
A,B,C=[eq[t,2] for t in ('C43','C42','Q4')]
assert not red(A+j*n**3*(36-37*v)/30-4*j*n*E/15)
assert not red(B+n**3*(36-7*v)/10-4*n*E/5)
assert not red(C-n**4*(36+38*v)/5+8*N*E/5)
assert not red(3*j*A+B+3*n**3*v)
assert not red(C+2*n*B-9*n**4*v)
print('Both P4 equations and all residues verified, also v=0.')
