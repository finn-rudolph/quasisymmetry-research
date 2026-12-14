"""Exact backward Lyapunov matrices for the high-slope reverse pair.

Read the archived decimal coefficients as rationals. No SDP solver needed.
"""
import sympy as s
from itertools import product
from pathlib import Path
import rev_bounds
import rev23
import mixed

R=s.Rational
bounds='.63'
g=R('.618')
def H4(row):
    vals=list(map(R,row.split()))
    assert len(vals)==10
    M=s.zeros(4)
    for i in range(4):
        for j in range(i,4):
            M[i,j]=M[j,i]=vals.pop(0)
    return M

def positive(M):
    assert M==M.T and all(c.is_rational for c in M)
    W=M-s.eye(M.rows)/1000000
    for i in range(1,M.rows+1):
        if W[:i,:i].det()<=0:raise ValueError(M)

def verify(p):
    C=R(8) if p==1 else R(45,4)
    B=C*C-(p+3)**2
    zmin=1/(C+p+3)
    zmax=R('.091' if p==1 else '.066')
    amax=R('4.4' if p==1 else '6.7')
    assert 1-(2*C-R('.63'))*zmax+B*zmax**2<0
    assert B-(2*C-R('.63'))*amax+amax**2<0
    P,Q=(rev_bounds if p==1 else rev23).solve(g)
    # Rebuild the bilinear forcing from the original two gradient matrices.
    d,W,e,V,l=s.symbols("d W e V la")
    T,U=mixed.forms(s.Integer(p),s.Integer(3))
    sub={mixed.h:(W-d)/((p+3)*p),mixed.g:(V-e)/18}
    S=(rev_bounds if p==1 else rev23).src(l)
    assert (s.Matrix([T,U]).subs(sub)-S*s.Matrix([d*e,d*V,W*e,W*V])).expand()==s.zeros(2,1)
    M=s.Matrix([[-C,1],[-B,C-l]])
    K=s.kronecker_product(rev_bounds.D(p,l),s.eye(2))+s.kronecker_product(s.eye(2),rev_bounds.D(3,l))-2*s.eye(4)
    assert (S+M*P-P*K-(l-g)*Q).expand()==s.zeros(2,4)
    assert P[1,0]-abs(P[1,1])/100>(R('3.05') if p==1 else R('.83'))
    assert max(map(abs,P[1,:]))<(4 if p==1 else 2)
    for alpha in (R(0),amax):
        assert max(map(abs,Q[1,:]-alpha*Q[0,:]))<(R('3.1') if p==1 else 2)
    data=Path(__file__).with_name('rev_sdp.txt' if p==1 else 'rev_sdp23.txt').read_text().splitlines()
    rows=list(map(H4,data[1:-1]))
    assert len(rows)==10
    mults=list(map(R,data[-1].split()[1:]))
    assert min(mults)>0
    count=0
    def check(H,Hd,l0,l1,r,v):
        nonlocal count
        if v is not None:
            assert 9-v*v-l1*(v+15)>=0
        for l,z in product([l0,l1],[zmin,zmax]):
            A=s.diag(-rev_bounds.D(p,l)-r*s.eye(2),
                      s.Matrix([[0,-1],[15*l-9,l]])+r*s.eye(2))
            F=s.zeros(4)
            F[:2,2:]=-(l-g)*(Q[0,:]-z*Q[1,:]).reshape(2,2)*s.Matrix([[-3,1],[15,1]])/2
            F=F+F.T
            K=F+Hd+H*A+A.T*H-(C-2-B*z)*H
            if v is not None:
                K[2:,2:]+=mults.pop(0)*s.Matrix([[-3*v,(v+3)/2],[(v+3)/2,-1]])
            if p==2 and l1<=R('.50'):
                K[:2,:2]+=mults.pop(0)*s.Matrix([[-8,-1],[-1,0]])/10
            positive(-K)
            count+=1
    for j,(h,l0) in enumerate([('1.2','.606'),('1.2','.606'),('1.5','.57')]):
        for i in range(4):
            n=3*j+i
            H=rows[n]
            Hd=((3-i)*(rows[min(9,n+1)]-H)+i*(H-rows[max(0,n-1)]))/R(h)
            check(H,Hd,R(l0),R('.63'),R(0),None)
    bins=[('0','.3','1.95'),('.3','.45','1.28')]
    bins+=([('.45','.57','.4')] if p==1 else [('.45','.50','1'),('.50','.57','.4')])
    bins+=[('.57','.60','0'),('.60','.606','-.3'),('.606','.63',None)]
    for a,b,v in bins:
        check(rows[-1],s.zeros(4),R(a),R(b),R('.21' if p==1 else 0),None if v is None else R(v))
    assert not mults
    positive(rows[0][2:,2:])
    for t in (R('-.01'),R('.01')):
        f=(t-1)/18
        X=s.Matrix([1,0,f,1+3*f])
        value=(X.T*rows[0]*X)[0]
        assert value<(R('.15') if p==1 else R('.015'))
    print('p',p,'checks',count,'matrix margin 1e-6, initial bound and slopes OK')
for p in (1,2):
    verify(p)

