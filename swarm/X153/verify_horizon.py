"""Exact checks for the horizon lemma. Run from repository root."""
from noniso import *
def invariant(q,iso):
    g=q.g
    j,u,v,a,b,s,y,d,K=[g[t] for t in 'J u v a b s y d K'.split()]
    if iso:
        piv={ 'v':-j*u, 'b':j*(a+2*u), 's':j*(q.field['a'].subs(dict(y=0))+a-4*u*u), 'y':q.zero, 'K':q.zero}
        den=(1+4*u)*a+u
    else:
        piv={'u':q.zero,'v':q.zero,'b':j*a,'s':-j*a*(1+2*a),'a':y*d/12,'K':q.zero}
        den=q.one
    def fix(h):
        for _ in range(2):h=q.map(h,**piv)
        if iso:h=divmod(h,den)[1]
        return q.red(h)
    gens=[g[z]-h for z,h in piv.items()]+([den] if iso else [])
    for h in [q.R]+[q.D(f) for f in gens]:
        z=fix(h);assert not z,z
    print('invariant', 'isotropic' if iso else 'vertical',flush=True)
def main():
    q=Horizon().extend()
    print('remaining combo',q.combo)
    invariant(q,True);invariant(q,False)
    N=24
    Q=Noniso(N)
    Q.fill()
    A,B,W,J,Y,C,d,h=Q.ctx.gens()
    assert Q.L[9]==123*B*J/8 and Q.L[11].subs(dict(B=0))==20*W*J
    for i,f in enumerate(Q.L):
        if f:assert set(group(Q.s,f,A=2,B=2,W=4,J=7,Y=4,C=10))=={i}
    assert not Q.C0.subs(dict(A=0,B=0))
    assert not divmod(Q.C0.compose(Q.s.one,B,-6*B,Q.s.zero,Q.s.zero,C,d,h),B*B+1)[1]
    print('resonance identities + homogeneity pass',flush=True)
    targets={4:'J^2,W*J,144*W^2+d^2,J*d^2',5:'J,6*B+W,W^2+36',6:'1',7:'J^2,W*J,W^2',2:'1',3:'1'}
    for case,result in targets.items():
        r=Q.test(case,N,0,45)
        assert r['basis'].strip()==result
    assert Q.test1(4,22,0,45)['basis'].strip()=='1'
    result=Q.test1(7,22,0,150)['basis']
    assert 'B^2+2*B+1' in result.strip().split(',')
    print('HORIZON CLASSIFICATION PASS')
if __name__=='__main__':main()
