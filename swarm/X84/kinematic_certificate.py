"""Verify scalar moment identities at the two types of polar speed."""
from fast_chart import chart
from irregular_jets import R,G,NAMES
from jet_combinations import parts
from flint import fmpq as Q
zero=R.constant(0)
def d(f):
    out=zero
    for k in 'sy':
        for i in range(7):
            key=k if i==0 else k+str(i)
            out+=f.derivative(NAMES.index(key))*G[k+str(i+1)]
    return out
def dj(f,n):
    for _ in range(n):f=d(f)
    return f
def main():
    s,y=G['s'],G['y'];c=(s+y)/2;dd=(s-y)/2
    q=c*dd;J=dd*d(c)-c*d(dd);M=d(c)*d(dd);K=dj(c,2)*d(dd)-d(c)*dj(dd,2)
    for ell in (0,1):
        def face(key):
            return sum((ell**l*f for (h,l,a),f in chart(key).items() if h==0 and a==0),zero)
        assert face('C3')==8*dj(q,2)-ell*d(s)
        assert face('L4_W11')==16*dj(J,2)-2*ell*dj(y,2)
        assert face('W31')==8*dj(q,5)-32*dj(M,3)-ell*dj(s,4)
        assert face('H30')==-Q(16,3)*(dj(q,4)-2*dj(M,2))+Q(2,3)*ell*dj(s,3)
        if not ell:
            assert face('W30')==-8*d(dd*dj(c,4)-c*dj(dd,4))
            assert dj(J,4)==d(dd*dj(c,4)-c*dj(dd,4))+2*dj(K,2)
        print('moment identities checked for L =',ell)
    f=parts('euler',False)[1,1,5]
    assert f==-16*G['x']*G['s5']
    print('intermediate critical Euler coefficient',f)
    print('complete')
if __name__=='__main__':main()
