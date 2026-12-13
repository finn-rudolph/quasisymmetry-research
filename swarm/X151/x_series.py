"""Eliminate radial a and use diagonal tilted variables at divergent x."""
from vel import Vel,group
from zero_norm import coeff,sy,J
def series(N=4,M=5):
    q=Vel()
    w=dict(e=1,l=2,a=2,b=2,s=2)
    g=q.g
    rows=q.expansion(0,N,M+1,w,verbose=False)
    E,L,H,K,W,T,U,V,k,n,B,I=sy.symbols("E L H K W T U V k n B I")
    env=dict(e=E,l=L,b=H+K-L*T,s=-H-sy.Rational(5,2)*K,t=T,w=W,k=k,ki=1/k,nu=n,ni=1/n,b11=B,I2=I,b20=0,b02=0,pp=2-U, c21=(V-(2-U)*B)/4,c03=0)
    for key,y in zip(['a']+list(range(M)),[q.solution]+rows):
        for j,h in sorted(group(q,y,**w).items()):
            if j>N or j>4 and key not in (0,1):continue
            p=sy.factor(coeff(q,h,env))
            print(key,"power",j,len(h),p if len(str(p))<900 else str(p)[:300]+" ...",flush=True)
    return q,rows
if __name__=='__main__':
    import sys
    series(*map(int,sys.argv[1:]))
