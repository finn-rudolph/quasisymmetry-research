"""Rigorous Arb check of the step comparison in mixed.md."""
from flint import arb, arb_mat, ctx
ctx.prec=384

def crossing(p,i,g):
    w=(p*(p+2)*g-p*p-g*g/4).sqrt()
    return (i*arb.pi()-(w/(p-g/2)).atan())/w

def source(p,q,d,W,e,V,l):
    def row(p,d,W):
        h=(W-d)/(p*(p+3))
        X=h*(p-1)-d/p
        return (p-1)*h+d,X,X-l*W/p,2*h+d/p
    A,B,C,v1=row(p,d,W)
    a,b,c,v2=row(q,e,V)
    D=2*A*a-B*c-C*b
    R=-2*(v1*(a-c)+v2*(A-C))
    S=2*(v1*(b-a)+v2*(B-A))
    k=p+q
    return D-k*S/4,(D-(1+arb(k)/4)*S-R)*k**2/4

def matrix(p,q,g):
    def D(n):return [[-n,-g],[n*(n+1),n-g]]
    k=p+q
    C=arb(k)*(k+4)/4
    M=arb_mat(6,6)
    for i in range(4):
        for j in range(4):
            M[i,j]=(D(p)[i//2][j//2]*(i%2==j%2)
                     +D(q)[i%2][j%2]*(i//2==j//2)-2*(i==j))
        M[4,i],M[5,i]=source(p,q,*(arb(int(a==b)) for a in (i//2,i%2) for b in (0,1)),g)
    M[4,4]=-C
    M[4,5]=1
    M[5,4]=k**2-C**2
    M[5,5]=C-g
    return M,k+C

def ratio(p,q,g,n,i):
    M,b=matrix(p,q,g)
    t=crossing(n,i,g)
    E=(t*M).exp()
    den=E[5,4]+E[5,5]*b
    if not den>0: raise ValueError(('nonpositive or undecided',den))
    return E[5,3]/den

cases=((1,2,2,542,544),(1,3,3,618,619),(2,3,3,620,621))
for p,q,i,lo,hi in cases:
    print('modes',p,q,'crossings',i,1,'slope /1000',lo,hi)
    # bracket all the step roots needed for separation uniformly
    g=arb(hi+lo,hi-lo)/2000
    roots=[crossing(n,j,g) for n,j in ((p,i-1),(q,1),(p,i),(q,2))]
    print('uniform crossing enclosures',*((a.lower().str(8),a.upper().str(8)) for a in roots))
    if not all(x<y for x,y in zip(roots,roots[1:])):raise ValueError('ordered crossings')
    if not roots[0]>0:raise ValueError('nonpositive time')
    answers=[]
    for end in (lo,hi):
        z=arb(end)/1000
        diff=ratio(p,q,z,p,i)-ratio(p,q,z,q,1)
        print('outer minus inner ratio',diff.str(12))
        answers.append(diff)
    if not answers[0]*answers[1]<0:raise ValueError("no sign bracket")
print("all checks passed")
