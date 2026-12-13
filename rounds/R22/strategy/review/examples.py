"""Q5 independent conic and stationary example through level 5, characteristic zero."""
from itertools import permutations
from rows import Disk

def determinant(R,mat):
    total=R.z
    for perm in permutations(range(len(mat))):
        parity=sum(a>b for i,a in enumerate(perm) for b in perm[i+1:])
        term=R.one*(-1)**parity
        for i,j in enumerate(perm):
            term=R.red(term*mat[i][j])
        total+=term
    return R.red(total)

def conic():
    r=Disk("P d")
    P,d,I,k,L,n,h=r.get("P d I2 k L n h")
    r.rules.insert(0,P*P+h*h/16+k*k/4)
    r.sigma=-4*n*P*L**2
    r.tau=I+h/4-n*L**2
    r.d.update(P=n**2-k**2/4,k=P*(k-4*n*n*L),L=-P*(L-4*n*n*L**3))
    b=-(6*n**4+r.one/2)*d-3*n**4/2+3*n**2*I**2/2-3*n*I/2+r.one/2
    r.p.update(b11=0,c21=0,c03=0,b02=b,pp=2*d-2*b+r.one/2,b20=b+d)
    out=r.compute(3)
    c=out["C32"]
    assert out["Q2"]==0
    sol=(-n**4+n*n*I**2-n*I+r.one/2)/3
    assert r.coeff(c,L=2,k=0)==-3*n*(d-sol)
    print("conic Q2=0, C32 inverse square coefficient = -3*n*(d-d0)")
    r.rules.insert(0,d-sol)
    # Form equations afresh in the stated row order and check the entire support.
    targets=[]
    for name in ("C32","Q3"):
        f=r.red(out[name])
        t=[r.coeff(f,k=i,L=0) for i in (0,2)]
        assert f==t[0]+t[1]*k**2
        targets+=t
    names="c30 c12 j2 I4".split()
    zero={name:0 for name in names}
    rhs=[-f.subs(zero) for f in targets]
    matrix=[[r.diff(f,s) for s in names] for f in targets]
    assert all(all(f.degrees()[r.idx[s]]<=0 for s in names) for row in matrix for f in row)
    det=determinant(r,matrix)
    print("determinant =",det)
    assert det==48*n**6
    for j,name in enumerate(names):
        mat=[row[:j]+[v]+row[j+1:] for row,v in zip(matrix,rhs)]
        r.p[name]=r.red(determinant(r,mat)*h**6/48)
    out=r.compute(4)
    assert all(not out[c] for c in ("Q2","C32","Q3"))
    print("Cramer solution satisfies all lower rows")
    for nm,deg,c in [("C42",4,-6*n**3/5),("C43",5,-2*n*n/5),("Q4",4,-6*n**4/5)]:
        f=out[nm]
        if nm=="C42":
            assert all((m[r.idx["k"]]-m[r.idx["L"]],m[0]) in {(-2,0),(0,0),(2,0),(4,0),(0,1)} for m in f.to_dict())
            print("C42 support contained in k^-2, 1, k^2, k^4, P")
        assert all(m[r.idx["k"]]+m[0]-m[r.idx["L"]]<=deg for m in f.to_dict())
        f0=r.coeff(f,k=deg,L=0,P=0)
        f1=r.coeff(f,k=deg-1,L=0,P=1)
        assert (f0,f1)==((r.z,c) if nm=="C43" else (c,r.z))
        print(nm,"maximum degree",deg,"coefficients (1,P/k)",f0,f1)
    print("level 5 fails with arbitrary new constants. PASS")

def iso():
    r=Disk("J")
    J,k,L,n=r.get("J k L n")
    r.rules.insert(0,J**2+1)
    r.sigma=J*(L**2-1)
    r.d.update(k=n*J*(L-k),L=n*J*(L-L**3))
    r.tau=3*n/8-n*L**2
    t=n**2
    r.p.update(I2=3*n/8,b11=0,c21=0,c03=0,b02=r.one/4-25*t/128,b20=3*r.one/4-25*t/128,
               pp=t/4,j2=n/4-9*n**3/128,c12=5*r.one/16+5*t/64,c30=23*r.one/48+5*t/64,
               I4=13*n/32-123*n**3/1024,e31=0,e13=0,
               e40=(1836*t**3+45*t**2+23424*t+11264)/98304,
               e22=(612*t**3+15*t**2+8256*t+2048)/16384,
               e04=(1836*t**3+45*t**2+26112*t+5120)/98304,
               pp2=-t*(153*t**2+52*t+1664)/2048)
    f=r.compute(4)
    assert f.pop("Q4")==t*(459*t**2-792*t+8192)/2560
    assert all(not a for a in f.values())
    print("complex stationary example: exactly the stated Q4, five other equations zero. PASS")
    # Direct test of level 6 for these assignments, without X87's general obstruction.
    r.rules+=[n**4-792*t/459+8192*r.one/459]
    f=r.compute(5)
    for nm in ("C52","C53","C54","Q5"):
        top=max(m[r.idx["k"]]-m[r.idx["L"]] for m in f[nm].to_dict())
        print(nm,"power range",top,-f[nm].degrees()[r.idx["L"]])
        for j in range(top,max(-f[nm].degrees()[r.idx["L"]]-1,-5),-2):
            a=r.coeff(f[nm],k=max(0,j),L=max(0,-j))
            if a and all(a.degrees()[r.idx[s]]<=0 for s in ("j4 I6 pp4 g50 g41 g32 g23 g14 g05").split()):
                print("constant-only coefficient",j,a)
    assert r.coeff(f["Q5"],k=0,L=2)==133*t/408+896*r.one/1377
    assert r.coeff(f["Q5"],k=0,L=4)==-77*t/1224+896*r.one/1377
    assert 792**2-4*459*8192<0
    print("level 6 fails for the displayed profiles for all four nu. PASS")
if __name__=="__main__":
    conic()
    iso()
