"""Unspecialized fast changes, including the derivative gain in N."""
from first import delta
from full import build
from transfer import weights,group


def check():
    r,F=build()
    p,p1,t1,t2,t3,X,h,a,b,k=r.get('P0 P1 T1 T2 T3 X h a b k')
    for nm,f in F.items():
        changes=delta(r,f)
        terms=group(r,changes,weights(1,0,1,x=0))
        top=max(terms)
        print(nm,'degree',top,len(terms[top]),terms[top],flush=True)
        assert top==dict(Q=1,C=1,M=2,N=5)[nm]
        if nm=='N':
            assert terms[top]==2*(a*X*h-b)*k*k*((-4*p*p+2*p1)*t1+4*p*t2-t3)/15
        if nm=='Q':assert terms[top]==2*a*p/3
    print('Fast weight checks pass')


if __name__=='__main__':check()
