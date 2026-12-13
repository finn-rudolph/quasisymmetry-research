from lisojets import Chart,Reduced
from lproject import *
I0,P1,A3,p22=s.symbols('I P a H22')
Q1=s.Symbol('Q')
N0=s.Symbol('Z0')
def pull(r,ff,**kv):
    f=r.coeff(ff,**kv)
    ee=convert(r,f,L=L,il=1/L,G=G,g=1/G,i=I,j=1/(5*L-2) if r.root==0 else 1/(L-12))
    return s.factor(ee)
def parts(idx,src):
    r=Chart(src,idx)
    seq={n:R for n,uu,bb,R in r.apply(4 if idx==0 else 3 if idx==1 else 1)}
    pv=lambda n,k,k0={}:s.Matrix([pull(r,f,**{**k0,'G':max(k,0),'g':max(0,-k)}) for f in seq[n]])
    if idx==0:
        q=pv(3,1)
        a=pv(3,0,{'m':0})
        w0=pv(4,1,{'m':0})
        u0=pv(3,0,{'m':3})
        print('h³ G',q,'h³ cubic',u0)
        print('h³ 0',a,'h4 G',w0)
        A,B,C=[s.factor(k) for k in (q[0]/q[1],a[0]/a[1],w0[0]/w0[1])]
        print('ratio q,A,w',A,B,C)
        print('deth',s.factor(a[0]-A*a[1]),'detw',s.factor(w0[0]-A*w0[1]))
        print('sola,solw',s.factor(-a[1]*m/q[1]),s.factor(-w0[1]*m/q[1]))
    if idx==1:
        q=pv(3,1)
        f=pv(2,0)
        print('h²',f,'h³ G',q)
        print('ratio',s.factor(q[0]/q[1]))
        print('diff',s.factor(f[0]-f[1]*q[0]/q[1]))
        print('ratio quad',s.factor(f[0].diff(m,2)/f[1].diff(m,2)))
    if idx==2:
        print('h',pv(1,0))
if __name__=='__main__':
    src=Reduced()
    for j in range(3):
        print('ROOT',j)
        parts(j,src)
